#!/usr/bin/env python3
"""Setzt Sicherheitsregeln (CSP, Referrer, Klickschutz) als meta-Tags in alle Tiflis-Seiten."""
import pathlib, re, sys
root = pathlib.Path(sys.argv[1])
SUPA = "https://vqvsyrvuyulmktmqpmko.supabase.co"
ML = "https://assets.mailerlite.com https://*.mailerlite.com https://*.mlcdn.com"
def csp(page):
    news = page in {"gratis.html"}
    extra = (" " + ML) if news else ""
    parts = [
        "default-src 'self'",
        "script-src 'self' 'unsafe-inline'" + extra,
        "style-src 'self' 'unsafe-inline'" + (" https:" if news else ""),
        "img-src 'self' data: blob: https:",
        "font-src 'self' data:" + (" https:" if news else ""),
        "connect-src 'self' " + SUPA + extra,
        "frame-src 'self'" + extra,
        "media-src 'self' https:",
        "worker-src 'self'",
        "manifest-src 'self'",
        "object-src 'none'",
        "base-uri 'self'",
        "form-action 'self'" + extra,
        "upgrade-insecure-requests",
    ]
    return "; ".join(parts)
MARK = "<!-- sicherheit -->"
for f in sorted(root.glob("*.html")):
    s = f.read_text(encoding="utf-8")
    s = re.sub(r"\n?<!-- sicherheit -->.*?<!-- /sicherheit -->", "", s, flags=re.S)
    block = (f'\n{MARK}<meta http-equiv="Content-Security-Policy" content="{csp(f.name)}">'
             '<meta name="referrer" content="strict-origin-when-cross-origin">'
             '<script src="klickschutz.js"></script><!-- /sicherheit -->')
    m = re.search(r"<meta charset=[^>]*>", s, flags=re.I)
    if not m: print("KEIN charset:", f.name); continue
    s = s[:m.end()] + block + s[m.end():]
    f.write_text(s, encoding="utf-8")
    print("ok", f.name)
