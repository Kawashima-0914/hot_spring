import json
from pathlib import Path

DATA_FILE = Path("ranking-data.json")
OUTPUT_FILE = Path("docs/ranking.html")


def make_table(header, rows, table_id):
    html = [f'<table id="{table_id}">']

    html.append("<tr>")
    for cell in header:
        html.append(f'<td align="center"><b>{cell}</b></td>')
    html.append("</tr>")

    for row in rows:
        html.append("<tr>")
        for cell in row:
            html.append(f'<td align="center">{cell}</td>')
        html.append("</tr>")

    html.append("</table>")
    return "\n".join(html)


def make_section(title, rows):
    header = rows[0]
    body = rows[1:]

    left_rows = body[:5]
    right_rows = body[5:10]

    return f"""
        <div class="main-center clearbox">
            <section class="access clearfix">
                <h2 class="icon">{title}</h2>
                {make_table(header, left_rows, "table1")}
                {make_table(header, right_rows, "table2")}
            </section>
        </div>
    """


def main():
    data = json.loads(DATA_FILE.read_text(encoding="utf-8"))

    html = f"""<!DOCTYPE html>
<html lang="ja">

<head>
    <meta charset="UTF-8">
    <title>温泉ガイド-Ranking</title>
    <link href="https://fonts.googleapis.com/css2?family=Bitter:wght@400;700&display=swap" rel="stylesheet">
    <link href="css/style.css" rel="stylesheet">
    <link href="shasin2.ico" rel="shortcut icon">
</head>

<body id="ranking">

    <header>
        <div class="logo">
            <a href="index.html"><img src="images/logo.jpg" alt="ロゴ"></a>
        </div>
        <nav>
            <ul class="global-nav">
                <li>Ranking</li>
                <li><a href="springlist.html">SpringList</a></li>
                <li><a href="qualityexp.html">QualityExp</a></li>
                <li><a href="contact.html">Contact</a></li>
            </ul>
        </nav>
    </header>

    <div id="wrap">
        <div class="main-center clearbox">
            <h1>Ranking</h1>
            <p>
                温泉地のランキングのページです。
                <br>総合ランキング、雰囲気のランキング、食べ物ランキング、泉質ランキングの4つがあります。
            </p>
        </div>

        {make_section("総合ランキング", data["overall"])}
        {make_section("雰囲気ランキング", data["atmosphere"])}
        {make_section("食べ物ランキング", data["food"])}
        {make_section("泉質ランキング", data["quality"])}

    </div>

    <footer>
        <small>(c)090-8405-7088</small>
    </footer>

</body>

</html>
"""

    OUTPUT_FILE.write_text(html, encoding="utf-8")
    print(f"generated: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()