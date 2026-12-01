"""Week 5 student work: replace the three intentionally unsafe returns."""
import html
import hmac


def render_name(value: str) -> str:
    """Return text safe to insert into an HTML text node."""
    return html.escape(value)


def render_comment(value: str) -> str:
    """Return text safe to insert into an HTML text node."""
    return html.escape(value)


def allow_post(session_cookie, submitted_token, expected_token) -> bool:
    if session_cookie != "abc123":      # เงื่อนไข 1: session ต้องตรงกับ "abc123" เป๊ะ
        return False
    if not submitted_token:             # เงื่อนไข 2: token ต้องไม่ว่างเปล่า
        return False
    return hmac.compare_digest(submitted_token, expected_token)