from pathlib import Path
import re
import shutil

DOCS = Path("docs")
BACKUP = Path("backup_before_expand_templates")

BASE_PREF = DOCS / "base-prefecture.html"
BASE_SPRING = DOCS / "base-spring-each.html"

PREF_DIR = DOCS / "prefectures"
SPRING_DIR = DOCS / "spring_each"

EXTENDS_PREF_RE = re.compile(r"{%\s*extends\s+'base-prefecture\.html'\s*%}")
EXTENDS_SPRING_RE = re.compile(r"{%\s*extends\s+'base-spring-each\.html'\s*%}")

BLOCK_CONTENT_RE = re.compile(
    r"{%\s*block\s+content\s*%}(.*?){%\s*endblock\s+content\s*%}",
    re.DOTALL
)

BLOCK_HEADER_RE = re.compile(
    r"{%\s*block\s+header\s*%}.*?{%\s*endblock\s+header\s*%}",
    re.DOTALL
)

BASE_CONTENT_SLOT_RE = re.compile(
    r"{%\s*block\s+content\s*%}.*?{%\s*endblock\s+content\s*%}",
    re.DOTALL
)

def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")

def write_text(path: Path, text: str):
    path.write_text(text, encoding="utf-8")

def backup():
    if BACKUP.exists():
        shutil.rmtree(BACKUP)
    shutil.copytree(DOCS, BACKUP)

def extract_block_content(child_text: str) -> str:
    m = BLOCK_CONTENT_RE.search(child_text)
    if not m:
        return ""
    return m.group(1).strip()

def clean_child_text(child_text: str) -> str:
    child_text = EXTENDS_PREF_RE.sub("", child_text)
    child_text = EXTENDS_SPRING_RE.sub("", child_text)
    child_text = BLOCK_HEADER_RE.sub("", child_text)
    child_text = BLOCK_CONTENT_RE.sub("", child_text)
    return child_text.strip()

def build_full_html(base_text: str, child_text: str) -> str:
    content = extract_block_content(child_text)
    full = BASE_CONTENT_SLOT_RE.sub(content, base_text)
    full = BLOCK_HEADER_RE.sub("", full)
    return full

def process_prefecture_file(path: Path, base_text: str):
    child = read_text(path)
    if not EXTENDS_PREF_RE.search(child):
        print(f"skip: {path} (base-prefecture 継承なし)")
        return
    full = build_full_html(base_text, child)
    write_text(path, full)
    print(f"expanded: {path}")

def process_spring_file(path: Path, base_text: str):
    child = read_text(path)
    if not EXTENDS_SPRING_RE.search(child):
        print(f"skip: {path} (base-spring-each 継承なし)")
        return
    full = build_full_html(base_text, child)
    write_text(path, full)
    print(f"expanded: {path}")

def main():
    if not BASE_PREF.exists():
        print("docs/base-prefecture.html が見つかりません。")
        return
    if not BASE_SPRING.exists():
        print("docs/base-spring-each.html が見つかりません。")
        return

    backup()

    base_pref_text = read_text(BASE_PREF)
    base_spring_text = read_text(BASE_SPRING)

    for path in sorted(PREF_DIR.glob("*.html")):
        process_prefecture_file(path, base_pref_text)

    for path in sorted(SPRING_DIR.glob("*.html")):
        process_spring_file(path, base_spring_text)

    print("\n完了しました。")
    print(f"バックアップ: {BACKUP}")

if __name__ == "__main__":
    main()