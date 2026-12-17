#!/usr/bin/env python3
"""Build the site and produce the two ZIPs the owner sends to his web/IT person.

Usage:  python3 scripts/package-zips.py [output_dir]      (default: dist-zips/)

Creates:
  misty-villas-built-site.zip     -> the real build (_site), clean URLs, for UPLOADING to hosting
  misty-villas-open-locally.zip   -> same site with relative links, opens by double-clicking index.html
"""
import os, re, shutil, subprocess, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "dist-zips"))
SITE = os.path.join(ROOT, "_site")
LOCAL = os.path.join(OUT, "_local_tmp")

def zip_dir(src, dest):
    with zipfile.ZipFile(dest, "w", zipfile.ZIP_DEFLATED) as z:
        for dp, _, fs in os.walk(src):
            for f in fs:
                p = os.path.join(dp, f)
                z.write(p, os.path.relpath(p, src))

def relativise(root):
    """Rewrite root-absolute href/src ("/images/x.png", "/guides/") to relative paths,
    mapping folder links to .../index.html so file:// works."""
    for dp, _, fs in os.walk(root):
        for f in fs:
            if not f.endswith(".html"):
                continue
            p = os.path.join(dp, f)
            rel = os.path.relpath(dp, root)
            depth = 0 if rel == "." else rel.count(os.sep) + 1
            up = "../" * depth or "./"
            def fix(m):
                attr, path = m.group(1), m.group(2)
                if path.startswith("//"):
                    return m.group(0)
                frag = ""
                if "#" in path:
                    path, frag = path.split("#", 1); frag = "#" + frag
                if path == "":
                    path = "/"
                if path.endswith("/"):
                    path += "index.html"
                return f'{attr}="{up}{path.lstrip("/")}{frag}"'
            s = open(p, encoding="utf-8").read()
            open(p, "w", encoding="utf-8").write(re.sub(r'\b(href|src)="(/[^"]*)"', fix, s))

os.chdir(ROOT)
if not os.path.isdir("node_modules"):
    subprocess.run(["npm", "install", "--silent"], check=True)
shutil.rmtree(SITE, ignore_errors=True)
subprocess.run(["npx", "eleventy"], check=True)

os.makedirs(OUT, exist_ok=True)
shutil.rmtree(LOCAL, ignore_errors=True)
shutil.copytree(SITE, LOCAL)
relativise(LOCAL)
zip_dir(SITE, os.path.join(OUT, "misty-villas-built-site.zip"))
zip_dir(LOCAL, os.path.join(OUT, "misty-villas-open-locally.zip"))
shutil.rmtree(LOCAL)
for f in ("misty-villas-built-site.zip", "misty-villas-open-locally.zip"):
    print(f, round(os.path.getsize(os.path.join(OUT, f)) / 1e6, 1), "MB")
