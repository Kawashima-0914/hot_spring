from pathlib import Path
import re
import shutil

ROOT = Path("docs")

# 先にバックアップ
BACKUP = Path("backup_before_strip")
if BACKUP.exists():
    shutil.rmtree(BACKUP)
shutil.copytree(ROOT, BACKUP)

# 除外した方がよいファイル
EXCLUDE = {
    "ranking.html",
    "search.html",      # search-spring.html を search.html にした後を想定
    "notfound.html",    # spring_noexit は不要なら除外しなくてもOK
    "base-prefecture.html",
    "base-spring-each.html",
}

# Djangoタグを消す
TAG_PATTERNS = [
    r"{%\s*load\s+[^%]*%}",
    r"{%\s*csrf_token\s*%}",
    r"{%\s*block\s+[^%]*%}",
    r"{%\s*endblock\s+[^%]*%}",
    r"{%\s*extends\s+[^%]*%}",
    r"{%\s*for\s+[^%]*%}",
    r"{%\s*endfor\s*%}",
    r"{%\s*if\s+[^%]*%}",
    r"{%\s*elif\s+[^%]*%}",
    r"{%\s*else\s*%}",
    r"{%\s*endif\s*%}",
    r"{%\s*comment\s*%}",
    r"{%\s*endcomment\s*%}",
]

# 変数 {{ ... }} を消すかどうか
# hidden value などで残っていると壊れるので、今回は全部空文字にする
VAR_PATTERN = r"{{\s*[^}]+\s*}}"

def process_file(path: Path):
    text = path.read_text(encoding="utf-8")

    # Djangoタグ除去
    for pat in TAG_PATTERNS:
        text = re.sub(pat, "", text, flags=re.MULTILINE)

    # {% url '...' %} や {% static '...' %} など、取りこぼしを全部除去
    text = re.sub(r"{%\s*[^%]*%}", "", text, flags=re.MULTILINE)

    # {{ ... }} を除去
    text = re.sub(VAR_PATTERN, "", text, flags=re.MULTILINE)

    # 空行を軽く整理
    text = re.sub(r"\n\s*\n\s*\n+", "\n\n", text)

    path.write_text(text, encoding="utf-8")
    print(f"processed: {path}")

def main():
    html_files = list(ROOT.rglob("*.html"))
    for path in html_files:
        if path.name in EXCLUDE:
            print(f"skipped   : {path}")
            continue
        process_file(path)

    print("\nDone.")
    print(f"Backup created at: {BACKUP}")

if __name__ == "__main__":
    main()