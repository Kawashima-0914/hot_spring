from pathlib import Path
import re
import json

SPRING_DIR = Path("docs/spring_each")
OUTPUT_FILE = Path("docs/js/search-data.js")

TITLE_RE = re.compile(r"<h2[^>]*class=\"icon\"[^>]*>(.*?)</h2>", re.DOTALL | re.IGNORECASE)
PREF_RE = re.compile(r"所在地：\s*([^<\n]+)", re.DOTALL)
TAG_RE = re.compile(r"<.*?>", re.DOTALL)

def strip_tags(text: str) -> str:
    return TAG_RE.sub("", text).strip()

def parse_title(raw_title: str):
    """
    例:
    網走湖畔温泉（あばしりこはん）
    油山温泉（ゆやま）
    """
    text = strip_tags(raw_title)
    m = re.match(r"^(.*?)（(.*?)）$", text)
    if m:
        return m.group(1).strip(), m.group(2).strip()
    return text.strip(), ""

def extract_data(path: Path):
    text = path.read_text(encoding="utf-8")

    title_match = TITLE_RE.search(text)
    pref_match = PREF_RE.search(text)

    if not title_match:
        print(f"[SKIP] title not found: {path.name}")
        return None

    name, kana = parse_title(title_match.group(1))
    prefecture = pref_match.group(1).strip() if pref_match else ""

    return {
        "name": name,
        "kana": kana,
        "prefecture": prefecture,
        "file": f"spring_each/{path.name}"
    }

def main():
    if not SPRING_DIR.exists():
        print("docs/spring_each が見つかりません。")
        return

    items = []
    for path in sorted(SPRING_DIR.glob("*.html")):
        data = extract_data(path)
        if data:
            items.append(data)

    js_lines = ["const searchData = ["]
    for i, item in enumerate(items):
        js_lines.append("  {")
        js_lines.append(f'    name: {json.dumps(item["name"], ensure_ascii=False)},')
        js_lines.append(f'    kana: {json.dumps(item["kana"], ensure_ascii=False)},')
        js_lines.append(f'    prefecture: {json.dumps(item["prefecture"], ensure_ascii=False)},')
        js_lines.append(f'    file: {json.dumps(item["file"], ensure_ascii=False)}')
        js_lines.append("  }" + ("," if i < len(items) - 1 else ""))
    js_lines.append("];")
    js_lines.append("")

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_FILE.write_text("\n".join(js_lines), encoding="utf-8")

    print(f"generated: {OUTPUT_FILE}")
    print(f"count: {len(items)}")

if __name__ == "__main__":
    main()