"""Build index.html: inject src/cards.json into src/template.html and wrap it in a full HTML document."""
import json, os

ROOT = os.path.dirname(os.path.abspath(__file__))
rows = json.load(open(os.path.join(ROOT, "src", "cards.json"), encoding="utf-8"))
tpl = open(os.path.join(ROOT, "src", "template.html"), encoding="utf-8").read()
data = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
page = tpl.replace("/*__DATA__*/", data)
head_part, body_part = page.split('<div class="wrap">', 1)

HEAD = """<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Hafalan S7">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<meta name="theme-color" content="#eef2f8" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0e131b" media="(prefers-color-scheme: dark)">
<meta name="robots" content="noindex">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="icon" type="image/png" href="icon-192.png">
<link rel="manifest" href="manifest.webmanifest">
<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0;font:14px system-ui,-apple-system,sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>
"""
out = HEAD + head_part.strip() + "\n</head>\n<body>\n<div class=\"wrap\">" + body_part.rstrip() + "\n</body>\n</html>\n"
open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8").write(out)
print("index.html", len(out), "bytes,", len(rows), "cards")
