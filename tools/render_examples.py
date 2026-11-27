#!/usr/bin/env python3
"""Render the six BAD/GOOD reference images in skills/spacing-ladder/assets/examples/.

Each image has two rows: the clean versions as a user sees them, and the same
versions with the spacing drawn on top (bars = gaps, number = size in CSS px,
blue = container padding, red = BAD gaps, green = GOOD gaps).

The numbers here are the single source of truth for references/examples.md.
Needs Python 3 (standard library only) and Google Chrome or Chromium.

    python3 tools/render_examples.py            # all six
    python3 tools/render_examples.py --chrome /path/to/chrome
"""
import argparse
import html
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

OUT = pathlib.Path(__file__).resolve().parent.parent / "skills/spacing-ladder/assets/examples"

CSS = """
*{box-sizing:border-box;margin:0}
body{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;background:#eef0f6;color:#1b1d2a;padding:24px 28px;width:1048px}
h1{font-size:28px;margin-bottom:6px} .sub{font-size:15px;color:#4a4d5e;margin-bottom:22px;max-width:980px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px 22px}
.tag{display:inline-block;font-weight:700;font-size:15px;padding:6px 14px;border-radius:8px;margin-bottom:8px}
.tag.bad{background:#fde1e3;color:#b3151f}.tag.good{background:#dcf4e4;color:#17753c}
.stage{background:#f8f9fd;border-radius:14px;padding:22px 16px;min-height:150px;display:flex;justify-content:center}
.col{display:flex;flex-direction:column}.row{display:flex;flex-direction:row;align-items:center;white-space:nowrap}
.card{background:#fff;border-radius:14px;box-shadow:0 2px 10px rgba(30,30,80,.12)}
.sp{position:relative;flex:none}
.annot .sp.bad{background:#f6b8bd}.annot .sp.good{background:#b6e3c4}
.sp b{display:none;position:absolute;font-size:12px;font-weight:700;color:#000;left:50%;top:50%;transform:translate(-50%,-50%);background:rgba(255,255,255,.85);padding:0 3px;border-radius:3px;line-height:14px;z-index:3}
.annot .sp b{display:block}
.pad{position:relative}.annot .pad{background:#d9ddfb}.annot .pad>.in{background:#fff}
.padlbl{display:none;position:absolute;font-size:12px;font-weight:700;color:#2a3fb0;z-index:3}
.annot .padlbl{display:block}
.padnote{display:none;font-size:13px;font-weight:700;color:#2a3fb0;margin-top:4px;background:#fff;padding:1px 4px;border-radius:3px;align-self:flex-start}
.annot .padnote{display:block}
.btn{background:#4f46e5;color:#fff;font-weight:700;border-radius:10px;display:inline-flex;align-items:center}
.field{border:1.5px solid #b9bdd2;border-radius:8px;background:#fff;color:#6b6f85;font-size:14px;display:flex;align-items:center}
.lbl{font-size:13px;font-weight:600;color:#33364a}
.photo{background:linear-gradient(135deg,#5b4bdc,#c04fd8 60%,#f4a261);border-radius:10px}
.ico{width:22px;height:22px;border-radius:50%;background:#dcd9fb;color:#4f46e5;display:flex;align-items:center;justify-content:center;font-size:12px;flex:none}
.ln{background:#c9cde0;border-radius:3px;height:8px}
"""


def V(n, kind):
    return f'<div class="sp {kind}" style="height:{n}px"><b>{n}</b></div>'


def H(n, kind):
    return f'<div class="sp {kind}" style="width:{n}px;align-self:stretch"><b>{n}</b></div>'


def pad_labels(t, r, b, l):
    return (
        f'<span class="padlbl" style="top:{max(0, t / 2 - 8)}px;left:50%">{t}</span>'
        f'<span class="padlbl" style="right:{max(0, r / 2 - 6)}px;top:50%">{r}</span>'
        f'<span class="padlbl" style="bottom:{max(0, b / 2 - 8)}px;left:50%">{b}</span>'
        f'<span class="padlbl" style="left:{max(0, l / 2 - 6)}px;top:50%">{l}</span>'
    )


def pad_box(t, r, b, l, inner, cls="card", style="", note=None):
    pn = f'<div class="padnote">{note}</div>' if note else ""
    return (
        f'<div class="col"><div class="pad {cls}" style="padding:{t}px {r}px {b}px {l}px;{style}">'
        f'{pad_labels(t, r, b, l)}<div class="in">{inner}</div></div>{pn}</div>'
    )


# ---------------------------------------------------------------- examples
def ex1(k, v):
    """Product card"""
    pad = v["pad"]
    inner = (
        '<div class="photo" style="height:120px"></div>'
        + V(v["photo_title"], k)
        + '<div style="font-weight:800;font-size:19px">Product name</div>'
        + V(v["title_desc"], k)
        + f'<div style="font-size:14px;color:#454860;line-height:{v["lh"]}">Short product description<br>over two lines of text</div>'
        + V(v["desc_btn"], k)
        + '<div class="btn" style="padding:11px 20px;font-size:14px;align-self:flex-start">Add to cart</div>'
    )
    return pad_box(*pad, f'<div class="col" style="width:230px">{inner}</div>', style="")


def ex2(k, v):
    """Icon list card"""
    rows = []
    for i, t in enumerate(["Free delivery", "30-day returns", "Secure payment"]):
        if i:
            rows.append(V(v["row"], k))
        rows.append(
            '<div class="row"><div class="ico">&#10003;</div>'
            + H(v["ico_lbl"], k)
            + f'<span style="font-size:14px">{t}</span></div>'
        )
    inner = (
        '<div style="font-weight:800;font-size:17px">Why shop with us</div>'
        + V(v["title_list"], k)
        + "".join(rows)
    )
    return pad_box(*v["pad"], f'<div class="col" style="width:220px">{inner}</div>')


def ex3(k, v):
    """Form"""
    ft, fs = v["fpad"]
    bt, bs = v["bpad"]

    def field(label, text):
        return (
            f'<div class="lbl">{label}</div>{V(v["lbl_field"], k)}'
            f'<div class="field" style="padding:{ft}px {fs}px;width:230px">{text}</div>'
        )

    inner = (
        field("Email", "name@example.com")
        + V(v["field_field"], k)
        + field("Password", "&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;")
        + V(v["field_btn"], k)
        + f'<div class="btn" style="padding:{bt}px {bs}px;font-size:14px;align-self:flex-start"><span>&#10003;</span>{H(v["btn_ico"], k)}<span>Sign in</span></div>'
    )
    return (
        f'<div class="col"><div class="col" style="width:230px">{inner}</div>'
        f'<div class="padnote">field padding {ft}/{fs} &middot; button padding {bt}/{bs}</div></div>'
    )


def ex4(k, v):
    """Typography"""
    p = (
        f'<div style="font-size:14px;color:#454860;line-height:{v["lh"]};width:300px">'
        "Replace the filter every six months, or sooner if the indicator shows red. "
        "Use only parts from the approved list."
        "</div>"
    )
    inner = (
        '<div style="font-weight:800;font-size:18px">Heading one</div>'
        + V(v["h_p"], k)
        + p
        + V(v["pairs"], k)
        + '<div style="font-weight:800;font-size:18px">Heading two</div>'
        + V(v["h_p"], k)
        + p
    )
    return f'<div class="col" style="padding:0 6px">{inner}</div>'


def ex5(k, v):
    """Header"""
    pt, ps = v["pad"]

    def nav(t):
        return f'<span style="font-size:13px">{t}</span>'

    items = (
        '<span style="font-weight:800;font-size:16px;color:#4f46e5">&#9670; brand</span>'
        + H(v["groups"], k)
        + nav("Menu") + H(v["menu"], k) + nav("Prices") + H(v["menu"], k) + nav("Blog")
        + H(v["groups"], k)
        + '<div class="ico" style="width:24px;height:24px">&#9906;</div>' + H(v["actions"], k)
        + '<div class="ico" style="width:24px;height:24px">&#9825;</div>' + H(v["actions"], k)
        + '<span style="font-weight:800;font-size:13px">Sign in</span>'
    )
    return pad_box(pt, ps, pt, ps, f'<div class="row">{items}</div>', style="border-radius:14px",
                   note=f"padding {pt}/{ps}/{pt}/{ps}")


def ex6(k, v):
    """Page rhythm"""
    blocks = []
    for i in range(3):
        if i:
            blocks.append(V(v["between"][i - 1], k))
        blocks.append(
            '<div style="width:300px"><div class="ln" style="width:110px;height:12px;background:#8a8fb0"></div>'
            + V(v["head"][i], k)
            + '<div style="height:70px;background:#e3e6f4;border-radius:8px"></div></div>'
        )
    return f'<div class="col">{"".join(blocks)}</div>'


EXAMPLES = [
    ("01-product-card", "1. Product card",
     "Three groups: photo / text / button. Padding is the largest gap inside the card; the title is closer to its description than to the photo.",
     ex1, 1180,
     dict(pad=(10, 8, 14, 8), photo_title=6, title_desc=14, lh=1.9, desc_btn=12),
     dict(pad=(24, 24, 24, 24), photo_title=18, title_desc=6, lh=1.4, desc_btn=22)),
    ("02-icon-list-card", "2. Icon + label list in a card",
     "A heading and a list; each row is an icon plus its label. An icon must sit closer to its label than rows sit to each other.",
     ex2, 860,
     dict(pad=(12, 10, 12, 10), title_list=8, row=6, ico_lbl=30),
     dict(pad=(22, 22, 22, 22), title_list=16, row=14, ico_lbl=12)),
    ("03-form", "3. Form: fields and button",
     "Two label+field pairs form one group; the button is a separate action. Label hugs its field, the button stands apart.",
     ex3, 1000,
     dict(lbl_field=0, field_field=12, field_btn=10, fpad=(12, 5), bpad=(10, 8), btn_ico=18),
     dict(lbl_field=6, field_field=16, field_btn=28, fpad=(11, 14), bpad=(11, 22), btn_ico=8)),
    ("04-typography", "4. Heading + paragraph pairs",
     "Two pairs. The gap under a heading is smaller than the gap above it, so each heading attaches to its own paragraph.",
     ex4, 880,
     dict(lh=1.9, h_p=16, pairs=12),
     dict(lh=1.45, h_p=8, pairs=32)),
    ("05-header", "5. Header",
     "Three groups: logo / navigation / actions. Gaps inside a group are tighter than gaps between groups, and the edges get room.",
     ex5, 740,
     dict(pad=(10, 8), menu=18, groups=18, actions=18),
     dict(pad=(16, 22), menu=14, groups=28, actions=8)),
    ("06-page-rhythm", "6. Page rhythm",
     "Three blocks, each a section heading plus content. Two values for the whole page beat arbitrary numbers.",
     ex6, 1040,
     dict(head=(13, 27, 19), between=(34, 21)),
     dict(head=(16, 16, 16), between=(40, 40))),
]


def page(title, sub, fn, bad, good):
    def cell(klass, label, annot, vals):
        k = "bad" if klass == "bad" else "good"
        return (f'<div class="{"annot" if annot else ""}"><span class="tag {k}">{label}</span>'
                f'<div class="stage">{fn(k, vals)}</div></div>')

    grid = (cell("bad", "BAD", False, bad) + cell("good", "GOOD", False, good)
            + cell("bad", "BAD &middot; measured", True, bad) + cell("good", "GOOD &middot; measured", True, good))
    return (f"<!doctype html><meta charset=utf-8><style>{CSS}</style>"
            f"<h1>{html.escape(title)}</h1><p class=sub>{html.escape(sub)}</p><div class=grid>{grid}</div>")


MEASURE = "<script>document.body.dataset.h=Math.ceil(document.querySelector('.grid').getBoundingClientRect().bottom+28)</script>"


def find_chrome(arg):
    if arg:
        return arg
    for c in ("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "/Applications/Chromium.app/Contents/MacOS/Chromium"):
        if pathlib.Path(c).exists():
            return c
    for c in ("google-chrome", "chromium", "chromium-browser", "chrome"):
        if shutil.which(c):
            return shutil.which(c)
    sys.exit("Chrome or Chromium not found; pass --chrome PATH")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chrome")
    ap.add_argument("--only", help="render one example, e.g. 05-header")
    a = ap.parse_args()
    chrome = find_chrome(a.chrome)
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        for name, title, sub, fn, height, bad, good in EXAMPLES:
            if a.only and a.only != name:
                continue
            src = pathlib.Path(td) / f"{name}.html"
            doc = page(title, sub, fn, bad, good)
            src.write_text(doc + MEASURE, encoding="utf-8")
            dom = subprocess.run([chrome, "--headless=new", "--disable-gpu", "--window-size=1104,3000",
                                  "--dump-dom", src.as_uri()], check=True, capture_output=True, text=True).stdout
            m = re.search(r'data-h="(\d+)"', dom)
            height = int(m.group(1)) if m else height
            src.write_text(doc, encoding="utf-8")
            subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                            "--force-device-scale-factor=2", f"--window-size=1104,{height}",
                            f"--screenshot={OUT / (name + '.png')}", src.as_uri()],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print("rendered", name)


if __name__ == "__main__":
    main()
