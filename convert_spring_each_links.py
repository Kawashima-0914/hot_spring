from pathlib import Path
import re
import shutil

SPRING_DIR = Path("docs/spring_each")
BACKUP_DIR = Path("backup_before_convert_spring_each")

FORM_PATTERN = re.compile(
    r'<form\s+action="[^"]*"\s+method="post"\s+name="(?P<form_name>[^"]+)">\s*'
    r'(?:\{%\s*csrf_token\s*%\}\s*)?'
    r'<input\s+name="id2"\s+type="hidden"\s+value="(?P<value>[^"]+)"\s*/>\s*'
    r'<div\s+class="con2">\s*'
    r'<a\s+href="\.\./spring_each/"\s+onclick="document\.(?P<onclick_name>[^.]+)\.submit\(\);\s*return false;">\s*'
    r'<img\s+class="spring_img"\s+src="(?P<img_src>[^"]+)"\s*/>\s*'
    r'</a>\s*'
    r'<p\s+class="feature">(?P<feature_text>.*?)</p>\s*'
    r'</div>\s*'
    r'</form>',
    re.DOTALL
)

def backup():
    if BACKUP_DIR.exists():
        shutil.rmtree(BACKUP_DIR)
    shutil.copytree(SPRING_DIR, BACKUP_DIR)

def extract_alt_text(feature_text: str, fallback: str) -> str:
    # 「伊豆高原温泉（いずこうげん）<br>類似度:2.472</br>」の先頭だけ使う
    first_part = re.split(r"<br\s*/?>", feature_text, maxsplit=1, flags=re.IGNORECASE)[0]
    first_part = re.sub(r"<.*?>", "", first_part).strip()
    return first_part if first_part else fallback

def replacer(match: re.Match) -> str:
    form_name = match.group("form_name").strip()
    value = match.group("value").strip()
    onclick_name = match.group("onclick_name").strip()
    img_src = match.group("img_src").strip()
    feature_text = match.group("feature_text").strip()

    if form_name != value or value != onclick_name:
        print(f"[WARN] name/value/onclick が一致しません: {form_name}, {value}, {onclick_name}")

    file_name = f"{value}.html"
    alt_text = extract_alt_text(feature_text, value)

    return (
        f'<div class="con2">\n'
        f'  <a href="{file_name}">\n'
        f'    <img class="spring_img" src="{img_src}" alt="{alt_text}"/>\n'
        f'  </a>\n'
        f'  <p class="feature">{feature_text}</p>\n'
        f'</div>'
    )

def convert_file(path: Path):
    text = path.read_text(encoding="utf-8")
    new_text, count = FORM_PATTERN.subn(replacer, text)
    path.write_text(new_text, encoding="utf-8")
    print(f"converted: {path}  ({count}件置換)")

def main():
    if not SPRING_DIR.exists():
        print("docs/spring_each フォルダが見つかりません。")
        return

    backup()

    html_files = sorted(SPRING_DIR.glob("*.html"))
    if not html_files:
        print("変換対象のHTMLが見つかりません。")
        return

    for path in html_files:
        convert_file(path)

    print("\n完了しました。")
    print(f"バックアップ: {BACKUP_DIR}")

if __name__ == "__main__":
    main()