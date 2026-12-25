#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""K-Daily Kids 컬러 정답지 사이트 생성기.

scenes.py(키즈판 원고)을 읽어 scenes.json 과 index.html 을 만든다.
이미지는 ../kdaily-kids/color/NN_color.png 를 img/NN.webp 로 미리 변환해 둔 것을 쓴다.
사용법: python3 work/kdaily-kids-guide/build_site.py
"""
import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "kdaily-kids"))
import scenes as S  # noqa: E402

SEASON_ORDER = ["Spring", "Summer", "Autumn", "Winter"]

PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>K-Daily Kids — Color Reference</title>
<meta name="description" content="Full-color reference pictures for the 24 scenes of K-Daily Kids: Our First Year in Seoul, a coloring book for children ages 6 to 10.">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#fbf8f3">
<style>
:root{{
  --paper:#fbf8f3; --ink:#2c2723; --soft:#6f6459; --line:#e6ddd1;
  --accent:#c0642f; --card:#fffdfa;
}}
*{{box-sizing:border-box}}
html{{-webkit-text-size-adjust:100%}}
body{{margin:0;background:var(--paper);color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  line-height:1.65;font-size:17px}}
header{{padding:44px 20px 26px;text-align:center;border-bottom:1px solid var(--line);
  background:linear-gradient(180deg,#fffdfa,#fbf8f3)}}
h1{{font-family:Georgia,"Times New Roman",serif;font-weight:600;letter-spacing:.02em;
  font-size:2.1rem;margin:0 0 6px}}
.sub{{color:var(--soft);font-size:.98rem;margin:0}}
.kicker{{text-transform:uppercase;letter-spacing:.18em;font-size:.7rem;color:var(--accent);
  margin:0 0 12px;font-weight:700}}
main{{max-width:780px;margin:0 auto;padding:0 18px 64px}}
.intro{{padding:26px 4px 8px;color:#463f38;font-size:1.03rem}}
.intro p{{margin:0 0 12px}}
.hint{{background:var(--card);border:1px solid var(--line);border-radius:14px;
  padding:14px 16px;font-size:.95rem;color:#5c534b;margin:16px 0 6px}}
h2.season{{font-family:Georgia,serif;font-size:1.25rem;font-weight:600;letter-spacing:.04em;
  margin:42px 0 4px;padding-bottom:8px;border-bottom:1px solid var(--line)}}
h2.season span{{color:var(--soft);font-weight:400;font-size:.84rem;letter-spacing:.06em;margin-left:8px}}
figure{{margin:26px 0;background:var(--card);border:1px solid var(--line);border-radius:16px;
  overflow:hidden;box-shadow:0 1px 2px rgba(44,39,35,.04)}}
.num{{display:flex;align-items:baseline;gap:10px;padding:15px 16px 0}}
.num b{{font-family:Georgia,serif;font-size:.95rem;color:var(--accent);letter-spacing:.08em}}
.num h3{{margin:0;font-family:Georgia,serif;font-size:1.1rem;font-weight:600;line-height:1.3}}
figure img{{display:block;width:100%;height:auto;background:#fff;margin:12px 0 0}}
figcaption{{padding:12px 16px 18px;font-size:1rem;color:#3d3733}}
figcaption p{{margin:0 0 10px}}
figcaption .mission{{background:#f6f0e7;border-radius:10px;padding:10px 12px;font-size:.94rem;color:#4a423a}}
figcaption .mission b{{color:var(--accent);font-size:.76rem;letter-spacing:.14em;text-transform:uppercase;display:block;margin-bottom:3px}}
figcaption .quiz{{font-size:.95rem;color:#5c534b;margin-top:10px}}
figcaption .quiz em{{color:#3d3733;font-style:normal;font-weight:600}}
footer{{border-top:1px solid var(--line);padding:26px 20px 54px;text-align:center;
  color:var(--soft);font-size:.88rem}}
footer p{{margin:4px 0}}
.top{{display:block;text-align:center;font-size:.85rem;color:var(--soft);margin:8px 0 0}}
@media(min-width:620px){{
  h1{{font-size:2.5rem}}
  figcaption{{font-size:1.04rem}}
}}
@media(prefers-color-scheme:dark){{
  :root{{--paper:#141210;--ink:#efe8df;--soft:#a89c8f;--line:#2e2823;--card:#1c1916}}
  .intro{{color:#d9d0c6}} header{{background:linear-gradient(180deg,#1c1916,#141210)}}
  figcaption{{color:#ddd4c9}}
  figcaption .mission{{background:#241f1a;color:#ded4c8}}
  figcaption .quiz{{color:#c3b8ab}} figcaption .quiz em{{color:#efe8df}}
}}
{protect_css}</style>
</head>
<body id="top">
<header>
  <p class="kicker">Color Reference</p>
  <h1>K-Daily Kids</h1>
  <p class="sub">Our First Year in Seoul · twenty-four scenes</p>
</header>
<main>
  <div class="intro">
    <p>These are the color versions of the twenty-four pictures in your book. Each one shows the same scene you are coloring — the season, the clothes, the food and the light as the Kim family found them.</p>
    <p>Use them as a starting point, not a rule. Mix your own colors, make the sky green, make Bori blue. The picture is yours once you open the book.</p>
    <div class="hint">The numbers here match the numbers in your book: scene 01 in the book is scene 01 on this page. Pinch to zoom on a phone, or stand the phone beside you while you color. Bori is the small orange cat with the white tail tip — can you find him in every picture?</div>
  </div>
{body}
  <a class="top" href="#top">Back to top ↑</a>
</main>
<footer>
  <p>Color reference pages for <em>K-Daily Kids: Our First Year in Seoul</em>.</p>
  <p>© Brother Books.</p>
</footer>
{protect_js}</body>
</html>
"""

# 이미지 보호용 CSS/JS (색칠 참고용 열람 전용, 저장·인쇄·우클릭 차단)
PROTECT_CSS = """
/* --- image protection (QR color guide) --- */
body{-webkit-user-select:none;-moz-user-select:none;-ms-user-select:none;user-select:none;-webkit-touch-callout:none}
figure img{pointer-events:none;-webkit-user-drag:none;-moz-user-drag:none;user-drag:none;-webkit-user-select:none;user-select:none}
.img-wrap{position:relative;margin:12px 0 0;overflow:hidden;background:#fff;line-height:0}
.img-wrap img{margin:0}
.img-shield{position:absolute;inset:0;z-index:2;background:transparent;-webkit-touch-callout:none;-webkit-user-select:none;user-select:none}
html.peek body{filter:blur(18px)}
@media print{
  body{display:none !important}
  html::after{content:"Color reference viewing only. Printing is disabled.";display:block;padding:48px 24px;font-family:Georgia,"Times New Roman",serif;font-size:18px;line-height:1.5;text-align:center;color:#2c2723}
}
"""

PROTECT_JS = """<script>
(function(){
  document.addEventListener('contextmenu',function(e){e.preventDefault();},false);
  ['dragstart','selectstart','copy','cut'].forEach(function(t){
    document.addEventListener(t,function(e){e.preventDefault();},false);
  });
  document.addEventListener('keydown',function(e){
    var k=(e.key||'').toLowerCase();
    if(k==='f12'){e.preventDefault();return;}
    if(e.ctrlKey||e.metaKey){
      if(e.shiftKey&&(k==='i'||k==='j'||k==='c')){e.preventDefault();return;}
      if(!e.shiftKey&&(k==='s'||k==='p'||k==='u'||k==='c')){e.preventDefault();return;}
    }
  },false);
  document.addEventListener('visibilitychange',function(){
    document.documentElement.classList.toggle('peek',document.hidden);
  });
  window.addEventListener('pageshow',function(){document.documentElement.classList.remove('peek');});
})();
</script>
"""


FIG = """<figure id="s{n:02d}">
  <div class="num"><b>{n:02d}</b><h3>{title}</h3></div>
  <div class="img-wrap">
    <img draggable="false" src="img/{n:02d}.webp" alt="Color reference for scene {n}, {title}" loading="lazy" width="1084" height="1451">
    <div class="img-shield" aria-hidden="true"></div>
  </div>
  <figcaption>
    <p>{story}</p>
    <div class="mission"><b>Find Bori &amp; color</b>{mission}</div>
    <p class="quiz">{q} <em>{a}</em></p>
  </figcaption>
</figure>
"""


def main():
    scenes = []
    for n, title, season, story, quiz_q, quiz_a, mission in S.KIDS:
        scenes.append(dict(n=n, title=title, season=season, story=story,
                           quiz=quiz_q, answer=quiz_a, mission=mission))
    with open(os.path.join(HERE, "scenes.json"), "w", encoding="utf-8") as f:
        json.dump(scenes, f, ensure_ascii=False, indent=1)

    parts = []
    for season in SEASON_ORDER:
        group = [s for s in scenes if s["season"] == season]
        if not group:
            continue
        lo, hi = group[0]["n"], group[-1]["n"]
        parts.append(f'<h2 class="season" id="{season.lower()}">{season}<span>Scenes {lo}–{hi}</span></h2>')
        for s in group:
            parts.append(FIG.format(n=s["n"], title=html.escape(s["title"]),
                                    story=html.escape(s["story"]),
                                    mission=html.escape(s["mission"]),
                                    q=html.escape(s["quiz"]), a=html.escape(s["answer"])))

    with open(os.path.join(HERE, "index.html"), "w", encoding="utf-8") as f:
        f.write(PAGE.format(body="\n".join(parts), protect_css=PROTECT_CSS, protect_js=PROTECT_JS))
    open(os.path.join(HERE, ".nojekyll"), "w").close()
    print("scenes:", len(scenes), "| html chars:", len(open(os.path.join(HERE, "index.html")).read()))


if __name__ == "__main__":
    main()
