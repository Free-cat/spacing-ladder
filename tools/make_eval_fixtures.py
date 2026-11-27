#!/usr/bin/env python3
"""Render the eval screenshots in evals/*/files/. They are NOT the reference
images in the skill: the skill tells the agent to open those, so testing on them
would be contaminated. These are fresh, unannotated, user-style screenshots.

    python3 tools/make_eval_fixtures.py [--chrome PATH]

Planted facts (ground truth the graders rely on):
  pricing-card.png (1x)    padding 10 vs inner gaps 18-24; icon<->label 34 vs row step 6;
                           button 8 below the last row; button side padding 6 vs vertical 12.
  signup-card.png (1x)     follows the ladder; no real violation.
  header-a.png / header-b.png (1x)  A: every gap 28 (no groups); B: logo 72 nav 20 apart 72 actions 12-16 apart.
  settings-mobile.png (2x) 390 pt wide phone screen; icon<->label 34 vs row step 4;
                           section heading 22 above and 22 below; Log out button 8 below last row.
"""
import argparse
import pathlib
import subprocess
import tempfile

import render_examples as R  # reuse find_chrome

ROOT = pathlib.Path(__file__).resolve().parent.parent / "evals"
BASE = ('*{box-sizing:border-box;margin:0}body{font-family:-apple-system,"Helvetica Neue",Arial,sans-serif;'
        'color:#1b1d2a;background:%s;display:flex;justify-content:center}')

PRICING = """
<style>%s
.card{background:#fff;border-radius:14px;box-shadow:0 2px 12px rgba(20,20,60,.14);padding:10px;width:340px}
.badge{display:inline-block;background:#eceafe;color:#4f46e5;font-weight:700;font-size:12px;padding:3px 10px;border-radius:99px}
.title{font-size:22px;font-weight:800;margin-top:22px}
.price{font-size:34px;font-weight:800;margin-top:22px}.price span{font-size:15px;font-weight:500;color:#6b6f85}
.row{display:flex;align-items:center;margin-top:6px;font-size:14px}.row:first-of-type{margin-top:24px}
.ico{width:20px;height:20px;border-radius:50%%;background:#dcd9fb;color:#4f46e5;font-size:11px;display:flex;align-items:center;justify-content:center;margin-right:34px}
.btn{margin-top:8px;background:#4f46e5;color:#fff;font-weight:700;font-size:14px;border-radius:8px;padding:12px 6px;display:inline-block}
</style>
<div class="card">
 <span class="badge">Most popular</span>
 <div class="title">Pro plan</div>
 <div class="price">$29<span> / month</span></div>
 <div class="row"><div class="ico">&#10003;</div>Unlimited projects</div>
 <div class="row"><div class="ico">&#10003;</div>Priority support</div>
 <div class="row"><div class="ico">&#10003;</div>Custom domains</div>
 <div class="row"><div class="ico">&#10003;</div>Team analytics</div>
 <div class="btn">Start free trial</div>
</div>
""" % (BASE % "#eef0f6" + "body{padding:36px}")

SIGNUP = """
<style>%s
.card{background:#fff;border-radius:16px;box-shadow:0 2px 14px rgba(20,20,60,.12);padding:32px;width:380px}
h1{font-size:24px;font-weight:800}.sub{font-size:14px;color:#5a5e73;margin-top:8px}
.lbl{font-size:13px;font-weight:600;color:#33364a;margin-top:16px}.f{margin-top:6px;border:1.5px solid #b9bdd2;border-radius:8px;padding:12px 14px;font-size:14px;color:#7b7f95;width:100%%}
.grp{margin-top:28px}.grp .lbl:first-child{margin-top:0}
.btn{margin-top:28px;background:#4f46e5;color:#fff;font-weight:700;font-size:15px;border-radius:8px;padding:13px 22px;text-align:center}
.foot{margin-top:20px;font-size:13px;color:#5a5e73;text-align:center}.foot b{color:#4f46e5}
</style>
<div class="card">
 <h1>Create your account</h1>
 <div class="sub">Start your 14-day trial. No credit card needed.</div>
 <div class="grp">
  <div class="lbl">Full name</div><div class="f">Ada Lovelace</div>
  <div class="lbl">Work email</div><div class="f">ada@example.com</div>
  <div class="lbl">Password</div><div class="f">&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;&#8226;</div>
 </div>
 <div class="btn">Create account</div>
 <div class="foot">Already have an account? <b>Sign in</b></div>
</div>
""" % (BASE % "#eef0f6" + "body{padding:40px}")

SETTINGS = """
<style>%s
.phone{width:390px;background:#f3f4f8;min-height:640px;padding:0 0 24px}
.bar{height:52px;display:flex;align-items:center;padding:0 16px;font-weight:800;font-size:20px;background:#fff}
.sec{font-size:12px;font-weight:700;letter-spacing:.06em;color:#6b6f85;margin:22px 16px 22px}
.list{background:#fff;margin:0 16px;border-radius:12px;padding:6px 14px}
.row{display:flex;align-items:center;height:44px;font-size:15px;margin-top:4px}.row:first-child{margin-top:0}
.ico{width:24px;height:24px;border-radius:7px;background:#dcd9fb;margin-right:34px;flex:none}
.out{margin:8px 16px 0;background:#fff;color:#c0262d;font-weight:700;font-size:15px;border-radius:12px;height:44px;display:flex;align-items:center;justify-content:center}
</style>
<div class="phone">
 <div class="bar">Settings</div>
 <div class="sec">ACCOUNT</div>
 <div class="list">
  <div class="row"><div class="ico"></div>Profile</div>
  <div class="row"><div class="ico"></div>Email and password</div>
  <div class="row"><div class="ico"></div>Payment methods</div>
 </div>
 <div class="sec">PREFERENCES</div>
 <div class="list">
  <div class="row"><div class="ico"></div>Notifications</div>
  <div class="row"><div class="ico"></div>Language</div>
  <div class="row"><div class="ico"></div>Appearance</div>
 </div>
 <div class="out">Log out</div>
</div>
""" % (BASE % "#f3f4f8" + "body{justify-content:flex-start}")


HEADER = """
<style>%s
.bar{background:#fff;border-radius:12px;box-shadow:0 2px 10px rgba(20,20,60,.12);padding:%s;width:940px;display:flex;align-items:center;white-space:nowrap}
.logo{font-weight:800;font-size:20px;color:#4f46e5}.nav{font-size:15px}.ico{width:28px;height:28px;border-radius:50%%;background:#eceafe;color:#4f46e5;font-size:12px;display:flex;align-items:center;justify-content:center}
.btn{background:#4f46e5;color:#fff;font-weight:700;font-size:14px;border-radius:8px;padding:9px 16px}
.nav,.btn,.ico,.logo{flex:none}
</style>
<div class="bar">
 <span class="logo">&#9670; Orbit</span><span style="width:%spx"></span>
 <span class="nav">Product</span><span style="width:%spx"></span><span class="nav">Pricing</span><span style="width:%spx"></span><span class="nav">Docs</span><span style="width:%spx"></span><span class="nav">Blog</span><span style="width:%spx"></span>
 <div class="ico">&#9906;</div><span style="width:%spx"></span><div class="ico">&#9825;</div><span style="width:%spx"></span><span class="nav">Log in</span><span style="width:%spx"></span><div class="btn">Sign up</div>
</div>
"""
HEADER_A = HEADER % (BASE % "#eef0f6" + "body{padding:20px}", "14px 20px", 28, 28, 28, 28, 28, 28, 28, 28)
HEADER_B = HEADER % (BASE % "#eef0f6" + "body{padding:20px}", "14px 24px", 72, 20, 20, 20, 72, 12, 16, 16)

FIXTURES = [
    ("flags-cramped-pricing-card", "pricing-card.png", PRICING, 1, (460, 470)),
    ("keeps-quiet-on-good-signup-card", "signup-card.png", SIGNUP, 1, (500, 600)),
    ("reads-2x-mobile-settings-screen", "settings-mobile.png", SETTINGS, 2, (390, 640)),
    ("compares-two-header-variants", "header-a.png", HEADER_A, 1, (1000, 100)),
    ("compares-two-header-variants", "header-b.png", HEADER_B, 1, (1000, 100)),
]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--chrome")
    a = ap.parse_args()
    chrome = R.find_chrome(a.chrome)
    with tempfile.TemporaryDirectory() as td:
        for case, fname, doc, scale, (w, h) in FIXTURES:
            out = ROOT / case / "files"
            out.mkdir(parents=True, exist_ok=True)
            src = pathlib.Path(td) / (fname + ".html")
            src.write_text("<!doctype html><meta charset=utf-8>" + doc, encoding="utf-8")
            subprocess.run([chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
                            f"--force-device-scale-factor={scale}", f"--window-size={w},{h}",
                            f"--screenshot={out / fname}", src.as_uri()],
                           check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print("rendered", case, fname)


if __name__ == "__main__":
    main()
