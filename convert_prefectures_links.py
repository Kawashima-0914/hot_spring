from pathlib import Path
import re
import shutil

PREF_DIR = Path("docs/prefectures")
BACKUP_DIR = Path("backup_before_convert_prefectures")

FORM_PATTERN = re.compile(
    r'<form\s+action="[^"]*"\s+method="post"\s+name="(?P<form_name>[^"]+)">\s*'
    r'(?:\{%\s*csrf_token\s*%\}\s*)?'
    r'<input\s+name="id2"\s+type="hidden"\s+value="(?P<value>[^"]+)"\s*/>\s*'
    r'<div\s+class="con">\s*'
    r'<a\s+href="\./spring_each/"\s+onclick="document\.(?P<onclick_name>[^.]+)\.submit\(\);\s*return false;">\s*'
    r'<img\s+class="spring_img"\s+src="(?P<img_src>[^"]+)"\s*/>\s*'
    r'</a>\s*'
    r'<p>(?P<spring_name>.*?)</p>\s*'
    r'</div>\s*'
    r'</form>',
    re.DOTALL
)

def backup():
    if BACKUP_DIR.exists():
        shutil.rmtree(BACKUP_DIR)
    shutil.copytree(PREF_DIR, BACKUP_DIR)

def replacer(match: re.Match) -> str:
    form_name = match.group("form_name").strip()
    value = match.group("value").strip()
    onclick_name = match.group("onclick_name").strip()
    img_src = match.group("img_src").strip()
    spring_name = match.group("spring_name").strip()

    if form_name != value or value != onclick_name:
        print(f"[WARN] name/value/onclick が一致しません: {form_name}, {value}, {onclick_name}")

    file_name = f"../spring_each/{value}.html"

    return (
        f'<div class="con">\n'
        f'  <a href="{file_name}">\n'
        f'    <img class="spring_img" src="{img_src}" alt="{spring_name}"/>\n'
        f'  </a>\n'
        f'  <p>{spring_name}</p>\n'
        f'</div>'
    )

def convert_file(path: Path):
    text = path.read_text(encoding="utf-8")

    new_text, count = FORM_PATTERN.subn(replacer, text)

    path.write_text(new_text, encoding="utf-8")
    print(f"converted: {path}  ({count}件置換)")

def main():
    if not PREF_DIR.exists():
        print("docs/prefectures フォルダが見つかりません。")
        return

    backup()

    html_files = sorted(PREF_DIR.glob("*.html"))
    if not html_files:
        print("変換対象のHTMLが見つかりません。")
        return

    for path in html_files:
        convert_file(path)

    print("\n完了しました。")
    print(f"バックアップ: {BACKUP_DIR}")

if __name__ == "__main__":
    main()