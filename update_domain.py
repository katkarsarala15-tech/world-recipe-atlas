#!/usr/bin/env python3
import sys, os

if len(sys.argv) != 2:
    print("Usage: python3 update_domain.py https://your-live-url.com")
    sys.exit(1)

url = sys.argv[1].rstrip("/")
root = os.path.dirname(os.path.abspath(__file__))
old = "https://YOUR-SITE-URL"
changed = 0

for dirpath, _, files in os.walk(root):
    if ".git" in dirpath.split(os.sep):
        continue
    for fn in files:
        if fn.endswith((".html", ".xml", ".txt")) and fn != "update_domain.py":
            p = os.path.join(dirpath, fn)
            txt = open(p, "r", encoding="utf-8").read()
            if old in txt:
                open(p, "w", encoding="utf-8").write(txt.replace(old, url))
                changed += 1

print(f"Updated {changed} files to use {url}")
