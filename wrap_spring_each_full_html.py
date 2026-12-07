from pathlib import Path
import shutil
import re

SPRING_DIR = Path("docs/spring_each")
BACKUP_DIR = Path("backup_before_wrap_spring_each")

HTML_TEMPLATE = """<!DOCTYPE html>
<html lang="ja">

<head>
    <meta charset="UTF-8">
    <title>温泉ガイド-Each-Springs</title>
    <link href="https://fonts.googleapis.com/css2?family=Bitter:wght@400;700&display=swap" rel="stylesheet">
    <link href="../css/style.css" rel="stylesheet">
    <link href="../shasin2.ico" rel="shortcut icon">
</head>

<body id="each">

    <header>
        <div class="logo">
            <a href="../index.html"><img src="../images/logo.jpg" alt="ロゴ"></a>
        </div>
        <nav>
            <ul class="global-nav">
                <li><a href="../ranking.html">Ranking</a></li>
                <li><a href="../springlist.html">SpringList</a></li>
                <li><a href="../qualityexp.html">QualityExp</a></li>
                <li><a href="../contact.html">Contact</a></li>
            </ul>
        </nav>
    </header>

    <div id="wrap">
        <div class="content">
            <div class="main-center">
                <h1>Each-Springs</h1>
                <p>
                    それぞれの温泉地の概要を表示するページです。
                    <br>温泉地の泉質や効能などの特徴が表示されているのでぜひ見てください！
                </p>
                <section class="access clearfix">
{content}
                </section>
            </div>
        </div>
    </div>

    <footer>
        <small>(c)090-8405-7088</small>
    </footer>

</body>

</html>
"""

def backup():
    if BACKUP_DIR.exists():
        shutil.rmtree(BACKUP_DIR)
    shutil.copytree(SPRING_DIR, BACKUP_DIR)

def is_full_html(text: str) -> bool:
    lowered = text.lower()
    return "<!doctype html" in lowered or "<html" in lowered

def clean_content(text: str) -> str:
    text = text.strip()
    text = text.replace("</br>", "")
    text = re.sub(r"<br\s*/?>\s*</br>", "<br>", text, flags=re.IGNORECASE)
    return text

def indent_content(text: str, spaces: int = 20) -> str:
    prefix = " " * spaces
    lines = text.splitlines()
    return "\n".join(prefix + line if line.strip() else "" for line in lines)

def wrap_file(path: Path):
    text = path.read_text(encoding="utf-8")

    if not text.strip():
        print(f"skip (empty): {path}")
        return

    if is_full_html(text):
        print(f"skip (already full html): {path}")
        return

    cleaned = clean_content(text)
    wrapped = HTML_TEMPLATE.format(content=indent_content(cleaned))
    path.write_text(wrapped, encoding="utf-8")
    print(f"wrapped: {path}")

def main():
    if not SPRING_DIR.exists():
        print("docs/spring_each が見つかりません。")
        return

    backup()

    files = sorted(SPRING_DIR.glob("*.html"))
    if not files:
        print("docs/spring_each にHTMLがありません。")
        return

    for path in files:
        wrap_file(path)

    print("\\n完了しました。")
    print(f"バックアップ: {BACKUP_DIR}")

if __name__ == "__main__":
    main()