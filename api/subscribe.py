"""
Subscribe endpoint for No Code Required
Handles email subscriptions via Resend API
"""

import base64
import json
import os
import re
import subprocess
import urllib.parse
from http.server import BaseHTTPRequestHandler

RESEND_API_KEY = os.environ.get("RESEND_API_KEY", "")
SEGMENT_NAME = "nocoderequired"
BLOG_NAME = "nocoderequired"
STARTER_KIT_PDF = os.path.join(os.path.dirname(__file__), "assets", "the-0-dollar-ai-starter-kit.pdf")
ALLOWED_HOSTS = {"nocoderequired.net", "www.nocoderequired.net"}
_SEGMENT_ID = None


def _resend_post(url: str, payload: dict) -> dict:
    """POST JSON to Resend via curl stdin — avoids ARG_MAX on large PDF attachments."""
    if not RESEND_API_KEY:
        raise RuntimeError("RESEND_API_KEY not configured")
    body = json.dumps(payload)
    result = subprocess.run(
        [
            "curl", "-s", "-S", "-X", "POST", url,
            "-H", f"Authorization: Bearer {RESEND_API_KEY}",
            "-H", "Content-Type: application/json",
            "--data-binary", "@-",
        ],
        input=body,
        capture_output=True,
        text=True,
        timeout=60,
    )
    raw = (result.stdout or "").strip()
    if not raw:
        return {"error": result.stderr.strip() or "Empty response from Resend"}
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {"error": raw}


def _resend_request(method: str, path: str, payload: dict | None = None) -> dict:
    if not RESEND_API_KEY:
        raise RuntimeError("RESEND_API_KEY not configured")
    cmd = [
        "curl", "-s", "-S", "-X", method, "https://api.resend.com" + path,
        "-H", f"Authorization: Bearer {RESEND_API_KEY}",
        "-H", "Content-Type: application/json",
    ]
    if payload is not None:
        cmd += ["--data-binary", "@-"]
    result = subprocess.run(
        cmd,
        input=json.dumps(payload) if payload is not None else None,
        capture_output=True,
        text=True,
        timeout=30,
    )
    raw = (result.stdout or "").strip()
    if not raw:
        return {"error": result.stderr.strip() or "Empty response from Resend"}
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {"error": raw}


def _property_value(raw) -> str:
    if isinstance(raw, dict):
        raw = raw.get("value")
    if raw is None:
        return ""
    return str(raw).strip()


def _contact_ok(response: dict) -> bool:
    msg = (response.get("message") or response.get("error") or "").lower()
    return bool(response.get("id") or "already exists" in msg)


def get_segment_id() -> str:
    global _SEGMENT_ID
    if _SEGMENT_ID:
        return _SEGMENT_ID
    data = _resend_request("GET", "/segments")
    for item in data.get("data") or []:
        if (item.get("name") or "") == SEGMENT_NAME:
            _SEGMENT_ID = item.get("id") or ""
            return _SEGMENT_ID
    return ""


def clean_page(page: str) -> str:
    raw = (page or "").strip()
    if not raw:
        return ""
    try:
        u = urllib.parse.urlparse(raw.split("?")[0][:300])
    except Exception:
        return ""
    host = (u.hostname or "").lower()
    if host not in ALLOWED_HOSTS or u.scheme not in ("http", "https"):
        return ""
    path = u.path or "/"
    if not path.startswith("/") or ".." in path:
        return ""
    return "https://%s%s" % (host, path)


_SOURCE_RE = re.compile(r"^(direct|utm:[A-Za-z0-9._%+-]{1,64}|ref:[a-z0-9.-]{1,80})$")


def clean_source(raw: str) -> str:
    """Normalise a traffic source: 'direct', 'utm:<tag>' or 'ref:<host>'."""
    raw = (raw or "").strip()
    return raw if _SOURCE_RE.match(raw) else ""


def remember_signup(email: str, page: str, source: str = "") -> None:
    """Keep the first signup page + traffic source when we have one (first-touch)."""
    quoted = urllib.parse.quote(email)
    contact = _resend_request("GET", "/contacts/" + quoted)
    props = contact.get("properties") or {}
    patch = {}
    if not _property_value(props.get("signup_page")):
        patch["signup_page"] = clean_page(page) or BLOG_NAME
    src = clean_source(source)
    if src and not _property_value(props.get("signup_source")):
        patch["signup_source"] = src
    if patch:
        _resend_request("PATCH", "/contacts/" + quoted, {"properties": patch})


def add_to_segment(email: str, segment_id: str) -> dict:
    quoted = urllib.parse.quote(email)
    return _resend_request("POST", f"/contacts/{quoted}/segments/{segment_id}")


def add_contact(email: str, page: str = "", source: str = "") -> dict:
    segment_id = get_segment_id()
    if not segment_id:
        return {"error": "Signup list not found"}
    quoted = urllib.parse.quote(email)
    props = {"signup_page": clean_page(page) or BLOG_NAME}
    src = clean_source(source)
    if src:
        props["signup_source"] = src
    existing = _resend_request("GET", "/contacts/" + quoted)
    if existing.get("id"):
        created = existing
    else:
        created = _resend_post(
            "https://api.resend.com/contacts",
            {
                "email": email,
                "unsubscribed": False,
                "segments": [{"id": segment_id}],
                "properties": props,
            },
        )
        if not _contact_ok(created):
            return created
    added = add_to_segment(email, segment_id)
    added_msg = (added.get("message") or added.get("error") or "").lower()
    if added.get("id") or "already" in added_msg or not added.get("error"):
        remember_signup(email, page, source)
        return {"id": created.get("id") or email}
    return added


def send_welcome_email(email: str, source: str | None = None) -> dict:
    html = STARTER_KIT_HTML if source == "starter-kit" else WELCOME_HTML
    subject = "Your $0 AI Starter Kit is ready" if source == "starter-kit" else "Welcome to No Code Required"
    payload = {
        "from": "hello@nocoderequired.net",
        "reply_to": "hello@manal.pro",
        "to": email,
        "subject": subject,
        "html": html,
    }
    # Everyone gets the kit (Manal, 2026-12-23): the free PDF is the welcome gift from
    # EVERY signup box, not only the Starter Kit page. Only the wording varies.
    if os.path.exists(STARTER_KIT_PDF):
        with open(STARTER_KIT_PDF, "rb") as f:
            payload["attachments"] = [{
                "filename": "The-0-Dollar-AI-Starter-Kit.pdf",
                "content": base64.b64encode(f.read()).decode("ascii"),
            }]
    return _resend_post("https://api.resend.com/emails", payload)


WELCOME_HTML = """
<div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; max-width: 600px; margin: 0 auto; background: #0a0a0b;">
    <!-- Header -->
    <div style="background: linear-gradient(135deg, #131316 0%, #1a1a1d 100%); padding: 40px 20px; text-align: center; border-bottom: 3px solid #e8a87c;">
        <h1 style="color: #e8e6e1; font-size: 28px; margin: 0; letter-spacing: 2px;">NO CODE REQUIRED</h1>
        <p style="color: #e8a87c; font-size: 13px; margin: 10px 0 0 0; letter-spacing: 1px;">i test it so you don't have to</p>
    </div>
    
    <!-- Body -->
    <div style="padding: 32px 24px;">
        <p style="font-size: 18px; color: #e8e6e1; margin-bottom: 16px;">Hey,</p>
        <p style="font-size: 16px; line-height: 1.7; color: #8a8880; margin-bottom: 16px;">Thanks for subscribing to No Code Required.</p>
        <p style="font-size: 16px; line-height: 1.7; color: #e8e6e1; margin: 0 0 16px 0; padding: 14px 16px; background: #131316; border-left: 3px solid #e8a87c; border-radius: 8px;"><strong>Your $0 AI Starter Kit is attached to this email</strong> — five free tools and one working client follow-up automation you can build tonight. No code needed.</p>
        <p style="font-size: 16px; line-height: 1.7; color: #8a8880; margin-bottom: 16px;">I test AI tools so you don't waste money on the ones that don't work. Every review is based on real experience. Not product pages. Not press releases.</p>
        <p style="font-size: 16px; line-height: 1.7; color: #8a8880; margin-bottom: 16px;">You will get an email when I publish something new. No daily digests. No spam. Just honest reviews from someone who started from zero.</p>
        <p style="font-size: 16px; line-height: 1.7; color: #8a8880; margin-bottom: 24px;">Hit reply if you ever want to suggest a tool for me to test. I actually read them.</p>
        <p style="font-size: 16px; color: #e8a87c; font-weight: 600;">Manal</p>
    </div>
    
    <!-- Footer -->
    <div style="background: #131316; padding: 20px 24px; text-align: center;">
        <p style="font-size: 12px; color: #555; line-height: 1.5; margin: 0;"><a href="https://www.nocoderequired.net" style="color: #e8a87c; text-decoration: none;">nocoderequired.net</a> | Reply "unsubscribe" to stop</p>
    </div>
</div>
"""

STARTER_KIT_HTML = """
<div style="font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif; max-width: 600px; margin: 0 auto; background: #0a0a0b;">
    <div style="background: linear-gradient(135deg, #131316 0%, #1a1a1d 100%); padding: 40px 20px; text-align: center; border-bottom: 3px solid #e8a87c;">
        <h1 style="color: #e8e6e1; font-size: 26px; margin: 0; letter-spacing: 1px;">YOUR STARTER KIT IS READY</h1>
        <p style="color: #e8a87c; font-size: 13px; margin: 10px 0 0 0;">The $0 AI Starter Kit · No Code Required</p>
    </div>
    <div style="padding: 32px 24px;">
        <p style="font-size: 18px; color: #e8e6e1; margin-bottom: 16px;">Hey,</p>
        <p style="font-size: 16px; line-height: 1.7; color: #8a8880; margin-bottom: 16px;">Here's your starter kit — <strong style="color: #e8e6e1;">the PDF is attached to this email</strong>. 5 free tools and a step-by-step client follow-up automation you can build tonight.</p>
        <p style="font-size: 15px; line-height: 1.7; color: #8a8880; margin-bottom: 12px;"><strong style="color: #e8e6e1;">Start with Path A</strong> — the client follow-up sequence. Full blog walkthrough with screenshots:</p>
        <p style="margin-bottom: 20px;"><a href="https://www.nocoderequired.net/posts/automate-client-follow-ups-no-code/" style="color: #6bc4c4;">How I automated my client follow-ups in an afternoon</a></p>
        <p style="font-size: 15px; line-height: 1.7; color: #8a8880; margin-bottom: 8px;">New to AI tools? Follow the <a href="https://www.nocoderequired.net/start-here/" style="color: #6bc4c4;">Start Here</a> path after you build your first workflow.</p>
        <p style="font-size: 16px; color: #e8a87c; font-weight: 600; margin-top: 24px;">Manal</p>
    </div>
    <div style="background: #131316; padding: 20px 24px; text-align: center;">
        <p style="font-size: 12px; color: #555; line-height: 1.5; margin: 0;">You'll also get new posts when I publish. Reply "unsubscribe" anytime.</p>
    </div>
</div>
"""


class handler(BaseHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers.get("Content-Length", 0))
        body = self.rfile.read(content_length)

        try:
            data = json.loads(body)
            email = data.get("email", "").strip()
            source = data.get("source", "").strip() or None
            page = data.get("page", "")
            attribution = (data.get("attribution") or "").strip()

            if not email or "@" not in email:
                self.send_response(400)
                self.send_header("Content-Type", "application/json")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(json.dumps({"error": "Invalid email"}).encode())
                return

            if not RESEND_API_KEY:
                self.send_response(500)
                self.send_header("Content-Type", "application/json")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(json.dumps({"error": "Email service not configured"}).encode())
                return

            response = add_contact(email, page, attribution)

            if _contact_ok(response):
                email_result = send_welcome_email(email, source=source)
                if not email_result.get("id"):
                    self.send_response(502)
                    self.send_header("Content-Type", "application/json")
                    self.send_header("Access-Control-Allow-Origin", "*")
                    self.end_headers()
                    self.wfile.write(json.dumps({
                        "error": email_result.get("message") or email_result.get("error") or "Could not send the welcome email",
                    }).encode())
                    return

                self.send_response(200)
                self.send_header("Content-Type", "application/json")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(json.dumps({"status": "subscribed", "email": email}).encode())
            else:
                self.send_response(400)
                self.send_header("Content-Type", "application/json")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                self.wfile.write(json.dumps({"error": response.get("message") or response.get("error", "Unknown error")}).encode())

        except Exception as e:
            self.send_response(500)
            self.send_header("Content-Type", "application/json")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.end_headers()
            self.wfile.write(json.dumps({"error": str(e)}).encode())

    def do_OPTIONS(self):
        self.send_response(200)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.end_headers()
