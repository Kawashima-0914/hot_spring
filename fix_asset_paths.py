from pathlib import Path
import re
import shutil

ROOT = Path("docs")
BACKUP = Path("backup_before_fix_asset_paths")

ROOT_FILES = {
    "index.html",
    "contact.html",
    "qualityexp.html",
    "springlist.html",
    "ranking.html",
    "search.html",
    "notfound.html",
}

def backup():
    if BACKUP.exists():
        shutil.rmtree(BACKUP)
    shutil.copytree(ROOT, BACKUP)

def fix_root_file(text: str) -> str:
    text = text.replace('{% static \'css/style.css\' %}', 'css/style.css')
    text = text.replace('{% static "css/style.css" %}', 'css/style.css')

    text = re.sub(
        r'<link href="\.\./static/shasin2\.ico" rel="shortcut icon">',
        '<link href="shasin2.ico" rel="shortcut icon">',
        text
    )
    text = re.sub(
        r'<link href="\./static/shasin2\.ico" rel="shortcut icon">',
        '<link href="shasin2.ico" rel="shortcut icon">',
        text
    )

    text = re.sub(
        r'<a href="/startspring/"><img src="\.\./static/images/logo\.jpg"></a>',
        '<a href="index.html"><img src="images/logo.jpg" alt="ロゴ"></a>',
        text
    )
    text = re.sub(
        r'<a href="/startspring/"><img src="\./static/images/logo\.jpg"></a>',
        '<a href="index.html"><img src="images/logo.jpg" alt="ロゴ"></a>',
        text
    )

    text = text.replace('src="../static/images/webResult1.PNG"', 'src="images/webResult1.PNG"')
    text = text.replace('src="./static/images/webResult1.PNG"', 'src="images/webResult1.PNG"')

    return text

def fix_base_prefecture(text: str) -> str:
    text = text.replace('{% static \'css/style.css\' %}', '../css/style.css')
    text = text.replace('{% static "css/style.css" %}', '../css/style.css')

    text = re.sub(
        r'<link href="\.\./\.\./static/shasin2\.ico" rel="shortcut icon">',
        '<link href="../shasin2.ico" rel="shortcut icon">',
        text
    )

    text = re.sub(
        r'<a href="/startspring/"><img src="\.\./\.\./static/images/logo\.jpg"></a>',
        '<a href="../index.html"><img src="../images/logo.jpg" alt="ロゴ"></a>',
        text
    )

    text = text.replace('href="/startspring/ranking.html"', 'href="../ranking.html"')
    text = text.replace('href="/startspring/springlist.html"', 'href="../springlist.html"')
    text = text.replace('href="/startspring/qualityexp.html"', 'href="../qualityexp.html"')
    text = text.replace('href="/startspring/contact.html"', 'href="../contact.html"')

    return text

def fix_base_spring_each(text: str) -> str:
    text = text.replace('{% static \'css/style.css\' %}', '../css/style.css')
    text = text.replace('{% static "css/style.css" %}', '../css/style.css')

    text = re.sub(
        r'<link href="\.\./\.\./\.\./static/shasin2\.ico" rel="shortcut icon">',
        '<link href="../shasin2.ico" rel="shortcut icon">',
        text
    )

    text = re.sub(
        r'<a href="/startspring/"><img src="\.\./\.\./\.\./static/images/logo\.jpg"></a>',
        '<a href="../index.html"><img src="../images/logo.jpg" alt="ロゴ"></a>',
        text
    )

    text = text.replace('href="/startspring/ranking.html"', 'href="../ranking.html"')
    text = text.replace('href="/startspring/springlist.html"', 'href="../springlist.html"')
    text = text.replace('href="/startspring/qualityexp.html"', 'href="../qualityexp.html"')
    text = text.replace('href="/startspring/contact.html"', 'href="../contact.html"')

    return text

def main():
    if not ROOT.exists():
        print("docs フォルダが見つかりません。")
        return

    backup()

    for path in ROOT.rglob("*.html"):
        text = path.read_text(encoding="utf-8")

        if path.name in ROOT_FILES:
            text = fix_root_file(text)
        elif path.name == "base-prefecture.html":
            text = fix_base_prefecture(text)
        elif path.name == "base-spring-each.html":
            text = fix_base_spring_each(text)

        path.write_text(text, encoding="utf-8")
        print(f"fixed: {path}")

    print("\n完了しました。")
    print(f"バックアップ: {BACKUP}")

if __name__ == "__main__":
    main()