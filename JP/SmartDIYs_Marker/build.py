#!/usr/bin/env python3
"""マニュアルの PDF を 1 回で作る。つなぐ → PDF → ページ番号を拾う → 目次を直して作り直す。

    python3 build.py          # このフォルダで実行 (準備は HowTo.md)
    python3 build.py --html   # HTML まで (PDF を作らない。ブラウザで見た目を確かめる用)

Markdown Preview Enhanced (MPE) の代わりに、Chrome (無ければ Edge) を画面なしで動かして
README.pdf を作る。見た目は MPE と同じ .crossnote/style.less を読む。
ページ番号は PDF のしおり (Chrome が見出しから作る) から取る。page_fetch.py (本文の文字から探す) は
MPE で作った PDF 用で、Chrome の PDF では空白が読めず見出しを拾えない。
目次のページ番号が変わったときだけ、もう一度作る (目次の行数は変わらないので 2 回で揃う)。
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote

try:
    from markdown_it import MarkdownIt
    from pypdf import PdfReader
except ImportError:
    sys.exit("markdown-it-py / pypdf がありません。HowTo.md の「準備」をご確認ください")

ROOT = Path(__file__).resolve().parent
README_MD = ROOT / "README.md"
README_HTML = ROOT / "README.html"
README_PDF = ROOT / "README.pdf"
PAGE_NUMBERS = ROOT / "page_numbers.json"
STYLE_LESS = ROOT / ".crossnote" / "style.less"

BROWSERS = [
    os.environ.get("CHROME", ""),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
    shutil.which("google-chrome") or "",
    shutil.which("chromium") or "",
]

# 用紙とページ番号。MPE の front matter (puppeteer の footerTemplate) と同じく、全ページの下の中央に番号を出す
PRINT_CSS = """
@page { size: A4; margin: 15mm 15mm 18mm 15mm;
        @bottom-center { content: counter(page); font-size: 8pt; color: #000; } }
@page :first { @bottom-center { content: none; } }   /* 表紙にはページ番号を出さない */
body { margin: 0; }
"""

SCOPE = ".markdown-preview.markdown-preview"


def find_browser():
    for path in BROWSERS:
        if path and Path(path).exists():
            return path
    sys.exit("Chrome / Edge が見つかりません。環境変数 CHROME に実行ファイルのパスを入れてください")


def style_css():
    """style.less (.markdown-preview の中に 1 段だけ入れ子) を、そのまま使える CSS にする。"""
    less = STYLE_LESS.read_text(encoding="utf-8")
    less = re.sub(r"/\*.*?\*/", "", less, flags=re.S)
    less = "\n".join(re.sub(r"(^|\s)//.*$", "", line) for line in less.splitlines())
    start = less.index("{", less.index(".markdown-preview")) + 1
    body = less[start:less.rindex("}")]
    rules, own, i = [], [], 0
    while i < len(body):
        brace = body.find("{", i)
        semi = body.find(";", i)
        if brace < 0:
            break
        if 0 <= semi < brace:           # .markdown-preview 自身の指定
            own.append(body[i:semi + 1].strip())
            i = semi + 1
            continue
        end = body.index("}", brace)
        selectors = ", ".join(f"{SCOPE} {s.strip()}" for s in body[i:brace].split(","))
        rules.append(f"{selectors} {{{body[brace + 1:end]}}}")
        i = end + 1
    return "\n".join([f"{SCOPE} {{ {' '.join(own)} }}", *rules])


def heading_id(text):
    """MPE が見出しに付けるアンカーと同じ形 (記号を除き、小文字、空白は -)。merge.py のリンクと揃える。"""
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"[^\w\s-]", "", text)
    return re.sub(r"\s+", "-", text.strip().lower())


def render_html():
    text = README_MD.read_text(encoding="utf-8")
    text = re.sub(r"\A---\n.*?\n---\n", "", text, flags=re.S)      # front matter (MPE 用)
    md = MarkdownIt("commonmark", {"html": True}).enable("table").enable("strikethrough")
    body = md.render(text)
    body = re.sub(r"<(h[1-6])>(.*?)</\1>",
                  lambda m: f'<{m[1]} id="{heading_id(m[2])}">{m[2]}</{m[1]}>', body)
    page = f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<title>SmartDIYs Marker 操作マニュアル</title>
<style>
{style_css()}
{PRINT_CSS}
</style>
</head>
<body>
<div class="markdown-preview markdown-preview">
{body}
</div>
</body>
</html>
"""
    README_HTML.write_text(page, encoding="utf-8")
    # 行き先の無いリンクを知らせる (見出しの名前を変えたときに切れる)
    ids = set(re.findall(r' id="([^"]+)"', page))
    for href in sorted(set(unquote(h) for h in re.findall(r'href="#([^"]+)"', page))):
        if href not in ids:
            print(f"  行き先の無いリンク: #{href}")


def print_pdf(browser):
    README_PDF.unlink(missing_ok=True)
    # ふだん使いのプロファイルで動くと、開いている Chrome と取り合って落ちることがある。使い捨てのものを渡す
    with tempfile.TemporaryDirectory() as profile:
        result = subprocess.run(
            [browser, "--headless", "--disable-gpu", "--no-first-run", "--no-default-browser-check",
             f"--user-data-dir={profile}", "--no-pdf-header-footer", "--allow-file-access-from-files",
             "--generate-pdf-document-outline",
             f"--print-to-pdf={README_PDF}", README_HTML.as_uri()],
            capture_output=True, text=True)
    if not README_PDF.exists():
        sys.exit(f"PDF を作れませんでした:\n{result.stderr}")


def fetch_pages():
    """PDF のしおりから、目次に載せる見出し (章・節) のページ番号を取る。"""
    reader = PdfReader(str(README_PDF))
    pages = {}

    def walk(items):
        for item in items:
            if isinstance(item, list):
                walk(item)
                continue
            title = " ".join(item.title.split())
            if re.match(r"^\d+\.(\d+)?\s", title):
                pages.setdefault(title, reader.get_destination_page_number(item) + 1)

    walk(reader.outline)
    if not pages:
        sys.exit("PDF にしおりがありません。Chrome が古い可能性があります")
    return json.dumps(pages, ensure_ascii=False, indent=2) + "\n"


def run(script):
    result = subprocess.run([sys.executable, script], cwd=ROOT, capture_output=True, text=True)
    if result.returncode != 0:
        sys.exit(f"{script} が失敗しました:\n{result.stdout}{result.stderr}")
    return result.stdout


def build_once(browser, html_only):
    out = run("merge.py")
    missing = [line for line in out.splitlines() if "page data not found" in line]
    render_html()
    if not html_only:
        print_pdf(browser)
    return missing


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--html", action="store_true", help="HTML まで作る (PDF は作らない)")
    args = parser.parse_args()

    browser = None if args.html else find_browser()
    print("1 回目を作ります")
    build_once(browser, args.html)
    if args.html:
        print(f"できました: {README_HTML.name}")
        return

    before = PAGE_NUMBERS.read_text(encoding="utf-8") if PAGE_NUMBERS.exists() else ""
    after = fetch_pages()
    missing = []
    if after != before:
        PAGE_NUMBERS.write_text(after, encoding="utf-8")
        print("目次のページ番号が変わったので、作り直します")
        missing = build_once(browser, False)
    for line in missing:
        print(f"  ページが見つからない見出し: {line.replace(' page data not found.', '')}")
    print(f"できました: {README_PDF.name}")


if __name__ == "__main__":
    main()
