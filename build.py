"""Build index.html (and optional local copy): inject cards, quiz, and exam JSON into src/template.html."""
import argparse
import json
import os

ROOT = os.path.dirname(os.path.abspath(__file__))


def load_json(rel_path):
    with open(os.path.join(ROOT, rel_path), encoding="utf-8") as f:
        return json.load(f)


def encode_json(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")


def collect_images(cards, quizzes, exams):
    imgs = set()
    for row in cards:
        if len(row) > 9 and row[9]:
            imgs.add(row[9])
    for item in quizzes:
        if item.get("img"):
            imgs.add(item["img"])
    for exam in exams:
        for sec in exam.get("sections", []):
            if sec.get("img"):
                imgs.add(sec["img"])
    return sorted(imgs)


def build_html(tpl, cards_json, quiz_json, exam_json, img_base, pwa=True):
    page = (
        tpl.replace("/*__DATA__*/", cards_json)
        .replace("/*__QUIZ_DATA__*/", quiz_json)
        .replace("/*__EXAM_DATA__*/", exam_json)
        .replace("/*__IMG_BASE__*/", img_base)
    )
    head_part, body_part = page.split('<div class="wrap">', 1)
    pwa_tags = ""
    if pwa:
        pwa_tags = """<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Hafalan S7">
<meta name="apple-mobile-web-app-status-bar-style" content="default">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="icon" type="image/png" href="icon-192.png">
<link rel="manifest" href="manifest.webmanifest">
"""
    head = f"""<!doctype html>
<html lang="id">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#eef2f8" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0e131b" media="(prefers-color-scheme: dark)">
<meta name="robots" content="noindex">
{pwa_tags}<style>:root{{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}body{{margin:0;font:14px system-ui,-apple-system,sans-serif}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
"""
    return head + head_part.strip() + "\n</head>\n<body>\n<div class=\"wrap\">" + body_part.rstrip() + "\n</body>\n</html>\n"


def main():
    parser = argparse.ArgumentParser(description="Build Kartu Hafalan S7 HTML bundle.")
    parser.add_argument("--sync-local", help="Optional path to write standalone local HTML using ../images/.")
    args = parser.parse_args()

    cards = load_json(os.path.join("src", "cards.json"))
    quizzes = load_json(os.path.join("src", "quiz.json"))
    exams = load_json(os.path.join("src", "exams.json"))
    with open(os.path.join(ROOT, "src", "template.html"), encoding="utf-8") as f:
        tpl = f.read()

    card_ids = {f"{r[0]}-{r[1]}" for r in cards}
    missing_refs = [q["id"] for q in quizzes if q.get("cardId") not in card_ids]
    if missing_refs:
        raise SystemExit(f"Error: quiz cardId not found in cards.json: {missing_refs}")

    imgs = collect_images(cards, quizzes, exams)
    missing_imgs = [p for p in imgs if not os.path.isfile(os.path.join(ROOT, p))]
    if missing_imgs:
        raise SystemExit(f"Error: referenced images missing in repo: {missing_imgs}")

    cards_json = encode_json(cards)
    quiz_json = encode_json(quizzes)
    exam_json = encode_json(exams)

    out_repo = build_html(tpl, cards_json, quiz_json, exam_json, "", pwa=True)
    out_path = os.path.join(ROOT, "index.html")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(out_repo)
    print(f"index.html {len(out_repo)} bytes, {len(cards)} cards, {len(quizzes)} quizzes, {len(exams)} exams, {len(imgs)} images verified")

    if args.sync_local:
        local_dir = os.path.dirname(os.path.abspath(args.sync_local))
        os.makedirs(local_dir, exist_ok=True)
        missing_local = [p for p in imgs if not os.path.isfile(os.path.join(local_dir, "..", p))]
        if missing_local:
            raise SystemExit(f"Error: referenced images missing relative to {local_dir}/../: {missing_local}")
        out_local = build_html(tpl, cards_json, quiz_json, exam_json, "../", pwa=False)
        with open(args.sync_local, "w", encoding="utf-8") as f:
            f.write(out_local)
        print(f"{args.sync_local} {len(out_local)} bytes synced (IMG_BASE=../)")


if __name__ == "__main__":
    main()
