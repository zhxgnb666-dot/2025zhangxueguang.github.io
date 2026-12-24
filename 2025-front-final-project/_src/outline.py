# -*- coding: utf-8 -*-
"""Print a compact outline of the vivo homepage DOM."""
import sys
from lxml import html

src = sys.argv[1] if len(sys.argv) > 1 else "home.html"
MAXDEPTH = int(sys.argv[2]) if len(sys.argv) > 2 else 5

doc = html.parse(src)
body = doc.find("body")


def label(el):
    tag = el.tag
    cls = el.get("class") or ""
    eid = el.get("id") or ""
    s = tag
    if eid:
        s += "#" + eid
    if cls:
        s += "." + ".".join(cls.split()[:3])
    style = el.get("style") or ""
    if "background" in style:
        s += " [style-bg]"
    return s


def walk(el, depth=0):
    if not isinstance(el.tag, str):
        return
    if el.tag in ("script", "style", "noscript", "svg", "path"):
        return
    txt = (el.text or "").strip()
    kids = [c for c in el if isinstance(c.tag, str)]
    imgs = el.findall(".//img")
    extra = ""
    if el.tag == "img":
        extra = " src=%s" % (el.get("src") or el.get("data-src") or "")[:90]
    line = "  " * depth + label(el)
    if imgs and el.tag != "img":
        extra += " [%d img]" % len(imgs)
    if txt and len(txt) < 60:
        extra += "  | " + txt
    print(line + extra)
    if depth >= MAXDEPTH:
        return
    for c in kids:
        walk(c, depth + 1)


walk(body)
