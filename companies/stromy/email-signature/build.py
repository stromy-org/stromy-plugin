#!/usr/bin/env python3
"""Build and check the Stromy email signatures (ORG-416, T28).

One standard template, per-person fields in ``people.json`` (this folder). Outputs:

* ``signatures.json``  the ``signature_html`` / ``signature_text`` pair per sender, in the shape the
  persona-outreach sender profiles consume (STR-PLAN-079 C6, ``senders.py`` ``SenderConfig``), plus the
  ``signature_html_first_touch`` / ``signature_text_first_touch`` pair (D32: no LinkedIn, one website link)
  for touch 1; the full pair stays for touch 2+ and manual mail.
* ``preview/<sender_id>.html``  a browsable preview (light and dark panels) of each signature.
* ``preview/<sender_id>.txt``   the plain-text twin.
* ``install/<sender_id>[-reply].html`` clean copy-and-paste pages for Outlook.
* ``index.html`` the four-person install menu.
* ``../templates/html/`` the legacy William templates, from the same source.

Usage:
    build.py            write the outputs
    build.py --check    fail (exit 1) if outputs are stale or a signature breaks the senders.py rules
    build.py --require-ready   also fail while any sender has pending details
    build.py --check --require-ready --person william   check one sender's readiness
    build.py --senders-py PATH  additionally run the authoritative validate_signature_html from senders.py

Stdlib only. The rules below mirror ``validate_signature_html`` in
Stromy/stromy/workflows/persona_outreach_workflow/utils/senders.py; --senders-py proves they still agree.
"""
from __future__ import annotations

import argparse
import html
import importlib.util
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
PEOPLE = HERE / "people.json"
REGISTRY = HERE.parent / "people.json"
OUT = HERE / "signatures.json"
PREVIEW = HERE / "preview"
INSTALL = HERE / "install"
TEMPLATES = HERE.parent / "templates" / "html"
CI_INPUTS: tuple[str, ...] = (
    "clients/stromy/people.json",
    "clients/stromy/email-signature/**",
    "clients/stromy/templates/html/**",
)

# Brand tokens (client-data/clients/stromy/tokens.css), email-safe: no web fonts, system fallbacks only.
AMETHYST = "#31004F"   # name, primary
INDIGO = "#61009E"     # accent rule, links
SLATE = "#6E6A75"      # role, tagline
INK = "#16161A"        # body text
SERIF = "Georgia, 'Times New Roman', serif"           # stands in for Fraunces (display)
SANS = "Arial, Helvetica, sans-serif"                  # stands in for Plus Jakarta Sans (body)

# ONE hosted https image. Served from the Stromy website's own public/ folder (stromy-website PR).
LOGO_URL = "https://www.stromy.com.au/brand/stromy-signature-logo.png"
LOGO_W, LOGO_H = 72, 55  # compact enough for a narrow message pane
SENDER_DOMAINS = {"stromy.com.au", "stromy.nl", "stromy.be"}
DARK_BG, DARK_TEXT, DARK_LINK, DARK_MUTED = "#211827", "#F5EAFF", "#DAB5FF", "#C7B7D9"

# The delivered signature is ALWAYS the white card (William 2026-11-01). A
# prefers-color-scheme:dark block used to repaint it dark purple in a reader's
# dark mode, which framed the opaque white logo PNG in a white box and read as a
# broken signature on received outreach mail. The dark palette stays available
# only as an explicit preview/install variant (themed(dark=True)), never as CSS
# that ships inside the signature.
THEME_CSS = ""


def themed(markup: str, dark: bool = False) -> str:
    if dark:
        for before, after in (("#FFFFFF", DARK_BG), (AMETHYST, DARK_TEXT),
                              (INDIGO, DARK_LINK), (SLATE, DARK_MUTED), (INK, DARK_TEXT)):
            markup = markup.replace(before, after)
        return markup
    return THEME_CSS + markup

# ---- the rules senders.py enforces (kept in step; see --senders-py) --------------------------------
IMG_TAG = re.compile(r"<img\b[^>]*>", re.IGNORECASE)
SRC_ATTR = re.compile(r"""\bsrc\s*=\s*(?:"([^"]*)"|'([^']*)')""", re.IGNORECASE)
FORBIDDEN = re.compile(r"<\s*(script|iframe|object|embed|form)\b", re.IGNORECASE)
PLACEHOLDER = re.compile(r"\{\{[A-Z_]+\}\}")


def local_validate(markup: str) -> None:
    if FORBIDDEN.search(markup):
        raise ValueError("script, iframe, object, embed or form markup")
    images = IMG_TAG.findall(markup)
    if len(images) > 1:
        raise ValueError(f"{len(images)} images; one hosted https logo at most")
    for tag in images:
        m = SRC_ATTR.search(tag)
        src = ((m.group(1) or m.group(2)) if m else "").strip()
        if not src.lower().startswith("https://"):
            raise ValueError(f"image source {src[:40]!r} is not https")
        alt_problem = blocked_image_problem(tag)
        if alt_problem:
            raise ValueError(alt_problem)


# ---- blocked-image fallback (stricter than senders.py; every brand builder imports it) -------------
# Many readers block remote images (Outlook for unknown senders, Proton, Thunderbird). The client then
# draws the alt text inside the fixed logo box in its own default serif, and a long alt wraps out of
# the box (ScaleUp, 2026-11-30). So the logo must carry a short alt styled as the wordmark.
ATTR = r"""\b{}\s*=\s*(?:"([^"]*)"|'([^']*)')"""
ALT_CHAR_EM = 0.62  # average bold sans/serif glyph width, in em; deliberately generous


def _attr(tag: str, name: str) -> str | None:
    m = re.search(ATTR.format(name), tag, re.IGNORECASE)
    return (m.group(1) if m.group(1) is not None else m.group(2)) if m else None


def blocked_image_problem(tag: str) -> str | None:
    """Why this <img> would render badly with images blocked, or None when it degrades cleanly."""
    alt = html.unescape(_attr(tag, "alt") or "").strip()
    if not alt:
        return "logo has no alt text; with images blocked the reader sees an empty box"
    style = (_attr(tag, "style") or "").lower()
    missing = [p for p in ("font-family", "font-size", "color") if not re.search(rf"(?:^|;)\s*{p}\s*:", style)]
    if missing:
        return (f"logo alt text is unstyled ({', '.join(missing)} missing); blocked-image clients draw it "
                "in their default serif")
    size = re.search(r"(?:^|;)\s*font-size\s*:\s*(\d+(?:\.\d+)?)px", style)
    width = _attr(tag, "width")
    if size and width and width.isdigit():
        needed = len(alt) * float(size.group(1)) * ALT_CHAR_EM
        if needed > int(width):
            return (f"logo alt {alt!r} needs about {needed:.0f}px at {size.group(1)}px but the box is "
                    f"{width}px; it wraps out of the box with images blocked. Shorten it or lower the size")
    return None


def _link(href: str, label: str) -> str:
    return (f'<a class="stromy-link" href="{html.escape(href, quote=True)}" style="color:{INDIGO};text-decoration:none;" '
            f'target="_blank">{html.escape(label)}</a>')


WEB_HREF = re.compile(r"""href\s*=\s*["']\s*https?://""", re.IGNORECASE)
WEB_URL_TEXT = re.compile(r"https?://\S+|(?<![/.\w])www\.\S+|linkedin\.com\S*", re.IGNORECASE)


def first_touch_link_problems(markup: str, text: str) -> list[str]:
    """D32: the first-touch variant carries at most ONE http(s) link and no LinkedIn anywhere."""
    problems = []
    hrefs = len(WEB_HREF.findall(markup))
    if hrefs > 1:
        msg = f"{hrefs} http(s) links in the html; first touch allows one (the website)"
        problems.append(msg)
    if re.search(r"linkedin", markup + text, re.IGNORECASE):
        problems.append("LinkedIn appears in the first-touch variant")
    urls = len(WEB_URL_TEXT.findall(text))
    if urls > 1:
        problems.append(f"{urls} URLs in the text twin; first touch allows one")
    return problems


def render(person: dict, first_touch: bool = False) -> tuple[str, str]:
    """Return (signature_html, signature_text) for one person.

    ``first_touch`` (D32, 2026-11-28): the cold first email drops the LinkedIn link and text and links
    the website's final URL (``first_touch_website_url``, no redirect); the full signature serves touch 2+
    and manual mail.
    """
    name = person["name"]
    # Titles are deliberately omitted from the team standard.
    rows, text = [], [name, "Stromy | Intelligence, Orchestrated."]

    def row(inner: str) -> None:
        rows.append(
            f'<tr><td style="padding:0 0 2px 0;font-family:{SANS};font-size:12px;line-height:18px;color:{INK};" '
            f'valign="top">{inner}</td></tr>')

    if person.get("phone"):
        tel = re.sub(r"[^\d+]", "", person["phone"])
        row(_link(f"tel:{tel}", person["phone"]))
        text.append(person["phone"])
    if person.get("email"):
        row(_link(f"mailto:{person['email']}", person["email"]))
        text.append(person["email"])
    site_url = (person.get("first_touch_website_url") or person["website_url"]) if first_touch else person["website_url"]
    site_label = (person.get("first_touch_website_label") or person["website_label"]) if first_touch else person["website_label"]
    row(_link(site_url, site_label))
    text.append(site_url)
    if person.get("linkedin") and not first_touch:
        row(_link(person["linkedin"], "LinkedIn"))
        text.append(f"LinkedIn {person['linkedin']}")

    sig = (
        '<table class="stromy-card" role="presentation" cellpadding="0" cellspacing="0" border="0" bgcolor="#FFFFFF" '
        'style="border-collapse:collapse;mso-table-lspace:0pt;mso-table-rspace:0pt;background-color:#FFFFFF;"><tr>'
        # White card; actual client dark-mode recoloring still needs a received-mail check.
        f'<td valign="top" style="padding:8px 10px 8px 8px;width:{LOGO_W}px;">'
        f'<img src="{LOGO_URL}" width="{LOGO_W}" height="{LOGO_H}" alt="Stromy" border="0" '
        # Styled alt text: blocked-image clients draw it in their default font otherwise.
        f'style="display:block;border:0;outline:none;width:{LOGO_W}px;height:{LOGO_H}px;'
        f'font-family:{SERIF};font-size:16px;line-height:{LOGO_H}px;font-weight:bold;color:{AMETHYST};"></td>'
        # indigo rule
        f'<td class="stromy-rule" width="2" style="width:2px;background-color:{INDIGO};font-size:0;line-height:0;">&nbsp;</td>'
        '<td valign="top" style="padding:8px 8px 8px 10px;">'
        '<table role="presentation" cellpadding="0" cellspacing="0" border="0" style="border-collapse:collapse;">'
        f'<tr><td class="stromy-name" style="font-family:{SERIF};font-size:17px;line-height:22px;font-weight:bold;color:{AMETHYST};">'
        f'{html.escape(name)}</td></tr>'
        f'<tr><td class="stromy-meta" style="font-family:{SANS};font-size:11px;line-height:18px;letter-spacing:1px;'
        f'color:{SLATE};padding:0 0 6px 0;">STROMY</td></tr>'
        '<tr><td><table role="presentation" cellpadding="0" cellspacing="0" border="0" '
        f'style="border-collapse:collapse;">{"".join(rows)}</table></td></tr>'
        f'<tr><td class="stromy-tagline" style="font-family:{SERIF};font-size:12px;line-height:18px;font-style:italic;color:{AMETHYST};'
        f'padding:6px 0 0 0;">Stromy &middot; Intelligence, Orchestrated.</td></tr>'
        '</table></td></tr></table>')
    # the tagline already sits in the html footer; the text twin carries it once, on one line
    return sig, "\n".join(text)


def render_reply(person: dict) -> str:
    links = [_link(person["website_url"], person["website_label"])]
    if person.get("phone"):
        links.insert(0, _link("tel:" + re.sub(r"[^\d+]", "", person["phone"]), person["phone"]))
    return (
        f'<table class="stromy-card" role="presentation" cellpadding="0" cellspacing="0" border="0" bgcolor="#FFFFFF" '
        'style="background-color:#FFFFFF;border-collapse:collapse;'
        f'font-family:{SANS};font-size:12px;line-height:19px;">'
        f'<tr><td class="stromy-name" style="color:{AMETHYST};font-weight:bold;">{html.escape(person["name"])}'
        f' &middot; Stromy</td></tr><tr><td>{" &middot; ".join(links)}</td></tr></table>'
    )


def load_people() -> list[dict]:
    data = json.loads(PEOPLE.read_text())
    defaults = data["defaults"]
    registry = json.loads(REGISTRY.read_text())
    by_id = {person["id"]: person for person in registry}
    if len(by_id) != len(registry):
        raise ValueError("duplicate person IDs in the people register")
    selections = list(data["people"])
    selected_ids = {selection["person_id"] for selection in selections}
    # A newly registered Stromy sending identity gets its own files on the next
    # build, including CI. No second signature-only person entry is needed.
    for person in registry:
        email = person.get("email") or ""
        if person["id"] not in selected_ids and email.rpartition("@")[2].lower() in SENDER_DOMAINS:
            selections.append({"sender_id": person["id"], "person_id": person["id"], "pending_fields": []})
    resolved = []
    sender_ids = set()
    for selection in selections:
        sender_id = selection["sender_id"]
        if not re.fullmatch(r"[a-z0-9][a-z0-9_-]*", sender_id) or sender_id in sender_ids:
            raise ValueError(f"invalid or duplicate signature sender ID: {sender_id!r}")
        sender_ids.add(sender_id)
        person = by_id[selection["person_id"]]
        contact = {key: person.get(key) for key in ("name", "email", "phone", "linkedin", "emailAliases")}
        if selection.get("show_phone") is False:  # private number: kept in the registry, not on the card
            contact["phone"] = None
        resolved.append({**defaults, **contact, **selection})
    return resolved


def build() -> dict:
    out = {}
    for p in load_people():
        sig_html, sig_text = render(p)
        ft_html, ft_text = render(p, first_touch=True)
        pending = [field for field in p.get("pending_fields", [])
                   if not ((field == "sending_email" and p.get("email"))
                           or (field == "linkedin_identity" and p.get("linkedin")))]
        if not p.get("email") and "sending_email" not in pending:
            pending.append("sending_email")
        out[p["sender_id"]] = {
            "sender_id": p["sender_id"], "name": p["name"], "mailbox_role": p.get("mailbox_note", ""),
            "mailbox": p.get("email") or "", "aliases": p.get("emailAliases") or [],
            "ready": not pending and not (PLACEHOLDER.search(sig_html) or PLACEHOLDER.search(sig_text)),
            "pending_fields": pending,
            "signature_html": themed(sig_html), "signature_text": sig_text,
            "signature_html_first_touch": themed(ft_html), "signature_text_first_touch": ft_text,
            "dark_html": themed(sig_html, dark=True),
            "reply_html": themed(render_reply(p)),
            "reply_text": f'{p["name"]} · Stromy\n' + " · ".join(
                value for value in (p.get("phone"), p.get("website_label")) if value),
            "dark_reply_html": themed(render_reply(p), dark=True),
        }
    return out


def preview_page(entry: dict) -> str:
    return (
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1"><title>Signature preview</title>'
        '<style>body{font-family:Arial;margin:12px}.p{padding:8px;margin:0 0 16px;border:1px solid #ccc;max-width:560px}'
        'pre{white-space:pre-wrap;overflow-wrap:anywhere}a{overflow-wrap:anywhere}'
        '.l{background:#fff;color:#16161A}.d{background:#1f1f23;color:#e6e6ea}</style>'
        f'<h3>{html.escape(entry["name"])}</h3>'
        f'<p>{"Ready for installation" if entry["ready"] else "Draft — confirm: " + html.escape(", ".join(entry["pending_fields"]))}</p>'
        '<p>The default adapts where email clients retain theme CSS. Outlook paste may keep only the light fallback. '
        'The explicit dark version below is also available separately.</p>'
        f'<div class="p l"><p>Light palette</p>{entry["signature_html"].removeprefix(THEME_CSS)}</div>'
        f'<div class="p d"><p>Dark palette</p>{entry["dark_html"]}</div>'
        f'<div class="p d"><p>CSS removed: light fallback on a dark message background</p>'
        f'{entry["signature_html"].removeprefix(THEME_CSS)}</div>'
        f'<h4>Short reply signature</h4>{entry["reply_html"].removeprefix(THEME_CSS)}'
        f'<pre>{html.escape(entry["signature_text"])}</pre></html>')


def install_page(markup: str, name: str, dark: bool = False) -> str:
    # No visible instructions: Cmd+A copies only the signature, not preview labels.
    return (
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{html.escape(name)} — Stromy signature</title>'
        f'<body style="margin:0;padding:0;background:{DARK_BG if dark else "#fff"};">' + markup + '</body></html>\n'
    )


def output_files(built: dict) -> dict[Path, str]:
    files = {OUT: json.dumps(built, indent=2, ensure_ascii=False) + "\n"}
    items = []
    for sid, entry in built.items():
        files[PREVIEW / f"{sid}.html"] = preview_page(entry)
        files[PREVIEW / f"{sid}.txt"] = entry["signature_text"] + "\n"
        files[INSTALL / f"{sid}.html"] = install_page(entry["signature_html"], entry["name"])
        files[INSTALL / f"{sid}-reply.html"] = install_page(entry["reply_html"], entry["name"])
        files[INSTALL / f"{sid}-dark.html"] = install_page(entry["dark_html"], entry["name"], dark=True)
        files[INSTALL / f"{sid}-dark-reply.html"] = install_page(entry["dark_reply_html"], entry["name"], dark=True)
        state = "Ready" if entry["ready"] else "Draft: " + ", ".join(entry["pending_fields"])
        items.append(
            f'<li><strong>{html.escape(entry["name"])}</strong> — {html.escape(state)}<br>'
            f'<a href="preview/{sid}.html">Preview</a> · '
            f'<a href="install/{sid}.html">Copy full signature</a> · '
            f'<a href="install/{sid}-reply.html">Copy reply signature</a> · '
            f'<a href="install/{sid}-dark.html">Dark alternative</a></li>'
        )
    files[HERE / "index.html"] = (
        '<!doctype html><html lang="en"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>Stromy email signatures</title><body style="font-family:Arial;max-width:760px;margin:24px;line-height:1.6">'
        '<h1>Your Stromy email signature</h1><p>One shared design, individually managed in Outlook. No job titles.</p>'
        '<p>The default supports automatic dark styling where retained by the email client. '
        'Pasting into Outlook may remove that CSS; the light design remains readable. '
        'The dark alternative is a fixed dark card, not automatic detection.</p>'
        '<ol>' + ''.join(items) + '</ol><h2>Install</h2>'
        '<p>Open “Copy full signature”. Press Cmd+A, then Cmd+C. In Outlook for Mac: '
        'Outlook → Settings → Signatures → +. Name it “Stromy — Full”, paste normally with Cmd+V, '
        'and choose it as the account default for new messages. Repeat with “Copy reply signature”, '
        'name it “Stromy — Reply”, and choose it for replies/forwards.</p>'
        '<p>For Outlook on the web: <a href="https://outlook.office.com/mail/">Open Outlook</a> → '
        'Settings → Accounts → Signatures. Add the two signatures and choose their defaults.</p>'
        '<p>Install a draft only after its missing details are confirmed. Verify the From address, '
        'all links and logo in a test email. Check Mac, web and phone separately; do not assume they sync.</p>'
        '</body></html>\n'
    )
    william = built["william"]
    files[TEMPLATES / "email-signature.html"] = william["signature_html"] + "\n"
    files[TEMPLATES / "signatures" / "icon.fragment.html"] = william["signature_html"] + "\n"
    files[TEMPLATES / "signatures" / "text-only.fragment.html"] = william["reply_html"] + "\n"
    files[TEMPLATES / "signatures" / "mobile-plaintext.txt"] = william["signature_text"] + "\n"
    return files


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--require-ready", action="store_true")
    ap.add_argument("--person", action="append", help="Check readiness for these sender IDs only (repeatable)")
    ap.add_argument("--senders-py")
    args = ap.parse_args()
    built = build()
    selected = set(args.person or built)
    unknown = selected - built.keys()
    if unknown:
        ap.error("unknown sender IDs: " + ", ".join(sorted(unknown)))
    problems = []
    authoritative = None
    if args.senders_py:
        spec = importlib.util.spec_from_file_location("senders", args.senders_py)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)  # needs pydantic importable
        authoritative = mod.validate_signature_html
    for sid, e in built.items():
        try:
            local_validate(e["signature_html"])
            local_validate(e["signature_html_first_touch"])
            if authoritative:
                authoritative(e["signature_html"])
                authoritative(e["signature_html_first_touch"])
        except ValueError as exc:
            problems.append(f"{sid}: {exc}")
        problems.extend(f"{sid}: first-touch variant: {issue}" for issue in
                        first_touch_link_problems(e["signature_html_first_touch"], e["signature_text_first_touch"]))
        # negative control: the same rule must reject the full variant when it carries LinkedIn or a second link
        if "linkedin" in e["signature_html"].lower() and not first_touch_link_problems(e["signature_html"], e["signature_text"]):
            problems.append(f"{sid}: first-touch link check passed the full variant (the check cannot fail)")
        if not e["ready"]:
            msg = f"{sid}: confirm {', '.join(e['pending_fields']) or 'unresolved placeholder'} (people.json)"
            if args.require_ready and sid in selected:
                problems.append(msg)
            else:
                print("WARN " + msg)
        if len(e["signature_html"]) > 5000 or len(e["signature_html_first_touch"]) > 5000:
            problems.append(f"{sid}: html over 5000 chars (transport-rule limit)")
    for path, rendered in output_files(built).items():
        if args.check:
            if not path.exists() or path.read_text() != rendered:
                problems.append(f"{path.relative_to(HERE.parent)} is stale; run build.py")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(rendered)
    for p in problems:
        print("FAIL", p)
    print(f"{len(built)} signatures, {len(problems)} problems" + (" (senders.py validator used)" if authoritative else ""))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
