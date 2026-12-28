"""CURRICULUM.md와 lessons/dayNN.html로 목록 페이지(index.html)를 만든다.

사용: python3 tools/build_index.py   (저장소 루트에서)
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEEKS = {
    1: "메모리 계층과 CXL 개요", 2: "QEMU로 CXL 장치 다루기", 3: "커널 모듈 기초", 4: "장치 드라이버",
    5: "CXL 커널 드라이버와 DAX", 6: "메모리 할당기", 7: "바인딩과 미니 SDK", 8: "성능 분석과 정리",
}


def rows():
    for line in (ROOT / "CURRICULUM.md").read_text(encoding="utf-8").splitlines():
        m = re.match(r"^\|\s*(\d+)\s*\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|\s*$", line)
        if m:
            yield int(m[1]), int(m[2]), m[3], m[4]


def main():
    items = list(rows())
    done = {d for d, *_ in items if (ROOT / "lessons" / f"day{d:02d}.html").exists()}
    latest = max(done) if done else 0
    weeks = []
    for w in sorted({w for _, w, *_ in items}):
        lis = []
        for d, ww, topic, goal in items:
            if ww != w:
                continue
            cls = "done" + (" today" if d == latest else "") if d in done else ""
            t = html.escape(topic)
            title = f'<a class="t" href="lessons/day{d:02d}.html">{t}</a>' if d in done else f'<span class="t">{t}</span>'
            lis.append(f'<li class="{cls}" title="{html.escape(goal)}"><span class="d">Day {d}</span>{title}</li>')
        weeks.append(f'<div class="week"><h2>{w}주 · {html.escape(WEEKS.get(w, ""))}</h2><ul class="days">{"".join(lis)}</ul></div>')
    page = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>CXL 시스템 SW 56일</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Instrument+Sans:wght@400;600&family=Noto+Sans+KR:wght@400;700;900&family=Sofia+Sans+Condensed:wght@800;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/lesson.css">
</head>
<body>
<header class="wrap">
  <p class="kicker">하루 한 단원 · {len(done)}/{len(items)}일 진행</p>
  <h1>CXL 메모리 장치를 위한 호스트 시스템 소프트웨어를 56일 동안 직접 만들어 본다</h1>
  <p class="lead">C/C++·Linux 개발자가 메모리 계층과 CXL 기초부터 QEMU의 CXL 장치, 커널 모듈과 장치 드라이버, devdax 기반 메모리 할당기, Python 바인딩과 미니 SDK, 성능 분석까지 익히는 과정이다. 교안마다 그림을 눌러 보며 개념을 잡고, 실습 코드를 돌린 뒤 확인 문제로 점검한다.</p>
</header>
<main class="wrap weeks">
{chr(10).join(weeks)}
</main>
<footer class="wrap">실습 환경: MacBook Pro M4 · QEMU Linux VM. 커리큘럼 원본은 <a href="https://github.com/h9379203/cxl-systems-study/blob/main/CURRICULUM.md">CURRICULUM.md</a>.</footer>
</body>
</html>
"""
    (ROOT / "index.html").write_text(page, encoding="utf-8")
    print(f"index.html: {len(done)} lessons")


if __name__ == "__main__":
    main()
