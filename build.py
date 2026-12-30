#!/usr/bin/env python3
"""Build index.html (BM) and en/index.html (EN) from src/page.html.

[[BM||EN]] holds both languages; {{c:N}} is a link to source N.
"""
import re
from pathlib import Path

ROOT = Path(__file__).parent
BASE = "https://syafiqkassim.uk/mindaadhd/"  # public address, with trailing slash
SRC = (ROOT / "src/page.html").read_text(encoding="utf-8")
PAGES = {
    0: ("index.html", "", '<span aria-current="true">BM</span><a href="en/" lang="en" hreflang="en">English</a>', "Sumber:", "Sumber"),
    1: ("en/index.html", "../", '<a href="../" lang="ms" hreflang="ms">BM</a><span aria-current="true">English</span>', "Sources:", "Source"),
}
for i, (out, root, lang, src, word) in PAGES.items():
    html = re.sub(r"\[\[(.*?)\|\|(.*?)\]\]", lambda m: m.group(i + 1), SRC, flags=re.S)
    html = re.sub(r"\{\{c:(\d+)\}\}", rf'<sup><a href="#s\1" aria-label="{word} \1">\1</a></sup>', html)
    html = html.replace("{{root}}", root).replace("{{base}}", BASE).replace("{{lang}}", lang).replace("{{src}}", src)
    assert not re.search(r"\[\[|\]\]|\{\{|\|\|", html), "unresolved placeholder"
    (ROOT / out).write_text(html, encoding="utf-8")
    print("built", out)
