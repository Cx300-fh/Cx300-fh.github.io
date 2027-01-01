#!/usr/bin/env python3
"""Builds the pages of the site (plain HTML, relative links, opens from disk).

    python3 build.py          # writes into docs/ when it exists next to this file, otherwise into ./site

Content lives in the dictionaries below; the look lives in site/assets/site.css.
"""
from __future__ import annotations

from html import escape
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "docs" if (HERE / "docs").is_dir() else HERE / "site"      # in the repository the pages go to docs/, which GitHub Pages serves
EMAIL = "li-yx24@mails.tsinghua.edu.cn"
LIVE = "https://cx300-fh.github.io"
SCISIGHT = "https://xiangwuguo.github.io/SciSense/"
NAV = [("Publications", "publications/"), ("Projects", "projects/"), ("Blog", "blog/"), ("CV", "cv/"), ("Gallery", "gallery/")]

PAPERS = [
    dict(name="ParallelWorld", sub="Test-Time Scaling for Embodied Reasoning", img="parallelworld.jpg",
         alt="ParallelWorld method figure: parallel future trajectories and verifier-guided selection",
         desc="An embodied agent explores several possible futures before it takes the next step: adaptive-horizon test-time scaling, "
              "with a verifier guiding a tree search over simulated outcomes.",
         authors="Min Chen, Shengjun Zhang, Yuxin Li, Zhang Zhang, Xin Fei, Chong Xia, Yueqi Duan",
         meta="arXiv 2608.22971, 2026. Under review.", paper="https://arxiv.org/abs/2608.22971",
         project="https://chen-min-22.github.io/ParallelWorld-page/", code=None, r="-1.4deg"),
    dict(name="MBench", sub="A Comprehensive Benchmark on Memory Capability for Video World Models", img="mbench.jpg",
         alt="MBench taxonomy wheel: entity, environment and causal consistency",
         desc="What does a generated world remember? MBench measures long-term memory as entity, environment and causal consistency, "
              "across 12 dimensions and two settings: leave and return, and text continuation.",
         authors="Shengjun Zhang, Zhang Zhang, Simin Huang, Zhenyu Tang, Hanyang Wang, Chensheng Dai, Min Chen, Yifan Li, Yuxin Li, "
                 "Yingjie Chen, Hao Liu, Chen Li, Jing Lyu, Yueqi Duan",
         meta="arXiv 2606.00793, 2026.", paper="https://arxiv.org/abs/2606.00793",
         project="https://peanutup.github.io/MBench-project/", code="https://github.com/study-overflow/MBench", r="1.1deg"),
]
POSTS = [
    dict(title="Planner × Skill: From Hierarchy to Capability Alignment", date="18 Oct 2026", length="25 min, EN / 中文",
         href="blog/planner-skill-alignment/", verb="Read the survey", r="-.7deg",
         text="A survey of how planners understand skill boundaries, how executors follow each invocation, and how long-horizon "
              "outcomes inform learning. With an interactive capability atlas."),
    dict(title="Astra: Embodiment Is Not Dead", date="15 Sep 2026", length="14 min, EN / 中文",
         href="blog/reasoning-to-muscle-memory/", verb="Read the note", r=".6deg",
         text="GPT-6 Astra may be a powerful System 2 for robots. The harder question is how its first-time reasoning becomes a fast "
              "VLA skill, and eventually an embodied reflex."),
]
# CV content, English, following the Chinese CV of December 2026 (assets/Yuxin-Li-CV-zh.pdf)
CV_PROJECTS = [
    dict(title="OSWorld-Science 2.0: evaluating multimodal agents on scientific research", when="Oct 2026 – present", role="Core member",
         points=["Building a general agent benchmark for AI for Science: task understanding, scientific reasoning, heterogeneous tool "
                 "use and long-horizon workflows in real research software.",
                 "Responsible for the Physics, Wetlab (HeatMix robotic wet lab) and Cross-Software domains. Verified 189 data files, "
                 "built an offline scoring tool whose grader self-test passes 83/83, and designed the screening pipeline: "
                 "reference-policy acceptance, two-model screening, then full evaluation."]),
    dict(title="ScienceSight (Automation Lab): scientific judgment in AI-led experiments", when="Nov 2026 – present", role="Core member",
         points=["Led the team's cross-discipline task acceptance standard: a model-independent ladder of reference policies "
                 "(naive, procedure, expert, oracle), shortcut baselines, leakage checks, hidden counterexample branches and safety "
                 "red lines, with a checker that reports every task card as blocked, pending, author-ready or campaign-ready.",
                 "Designed 8 physics tasks from real data and real experimental setups: quantum dots, supernovae, transients, "
                 "sorption hysteresis, perovskite aging, photovoltaic calibration, RR Lyrae observation and battery cycling.",
                 "Ran 200 sessions with frontier models. Control tasks separate strong and weak models by about 75 points, analysis "
                 "tasks by under 10; models exhaust the cheap checks and fail where a costly control experiment is needed. Traced the "
                 "free points to closed issue vocabularies and tools that compute the answer, and proposed confounded faults, priced "
                 "checks and forecast-before-observe."]),
    dict(title="Scientific time-series reasoning and forecasting with large language models", when="Oct 2025 – Jun 2026",
         role="Core member, Tsinghua Student Research Training (SRT)",
         points=["Built an hourly dataset from 120 weather stations (about 4,800 series) and compared three ways of giving a series to "
                 "an LLM: raw numbers, statistical summaries, and a staged chain that describes the pattern, adds context, then "
                 "predicts.",
                 "In ordinary periods the LLM trails specialised models. In anomalous periods with external events, adding context "
                 "text cuts error by 19% and beats the numeric baseline on holidays. Beyond 24 steps the LLM regresses to the mean and "
                 "direction accuracy falls from 72% to 55%. A specialised baseline with LLM residual correction cuts error on "
                 "anomalous samples by 12%."]),
    dict(title="MBench: long-term memory of video world models", when="Jan 2026 – Jul 2026", role="Co-author, arXiv 2606.00793",
         points=["A benchmark that splits memory into entity, environment and causal consistency (12 sub-dimensions), in two settings: "
                 "MBench-A (action-conditioned, leave and return) and MBench-T (text continuation).",
                 "Evaluated Cosmos-Predict 2.5, HY-WorldPlay and other models, and analysed how memory and consistency degrade over "
                 "long generations."]),
    dict(title="ParallelWorld: test-time scaling for embodied reasoning", when="Aug 2026 – Nov 2026",
         role="Co-author, arXiv 2608.22971, under review",
         points=["Co-developed a test-time scaling framework that rolls out future states and searches over branches with a verifier, "
                 "improving planning and decisions on complex tasks.",
                 "Ran training on the HarnessVLA framework. On LIBERO-Pro, across 8 settings of instruction redirection and position "
                 "swap (800 episodes), ParallelWorld beats HarnessVLA in every setting: mean success 61.1% to 70.5%, Spatial position "
                 "swap 56% to 83%, Object instruction redirection 79% to 94%. Adapting search width to decision uncertainty reaches "
                 "73.3% (fixed K=4: 36.7%) in about half the time (2,402 s against 4,890 s)."]),
]
CV_HONORS = [
    "Tencent AI Open, Embodied Intelligence track: 13th nationally in the semifinals, 23rd in the finals",
    "41st National Undergraduate Physics Competition: Third Prize",
    "THUAI9 Artificial Intelligence Challenge, Tsinghua University: Third Prize in the individual and adversarial tracks",
    "Electronic Engineering Hardware Design Competition, Tsinghua University: Merit Award",
    "Tsinghua University scholarships for excellence in social work and in social practice",
]
CV_SKILLS = [
    ("Agent systems", "agent harnesses, tool calling, task planning, test-time search, verifiers, closed-loop execution, automated evaluation"),
    ("AI engineering", "LLM and VLM applications, post-training, LoRA, PyTorch, prompt engineering"),
    ("Tools", "Python, C/C++, Bash, Linux, Git"),
]
OTHER_PROJECTS = [
    dict(title="Quadruped navigation", when="Jun – Oct 2025", role="Tencent AI Open, Embodied Intelligence track",
         text="PPO policies for obstacle avoidance and path planning on varied terrain, trained in simulation and deployed on a real "
              "quadruped. 13th nationally in the semifinals, 23rd in the finals."),
    dict(title="Intelligent games and multi-agent control", when="May 2026", role="THUAI9 Artificial Intelligence Challenge, Tsinghua University",
         text="Independent entries in two tracks. Third Prize in both."),
    dict(title="From board to working system", when="Jul – Sep 2025", role="Electronic Engineering Hardware Design Competition, Tsinghua University",
         text="Embedded hardware with a team: PCB debugging, low-level drivers and hardware–software integration. Merit Award."),
]
CREDITS = [
    ("Basketball", "Molten GL7", "Verpacker Ing.", "Public domain", "https://commons.wikimedia.org/wiki/File:Molten_GL7.jpg"),
    ("Cassette", "Sony Duad cassette", "Retired electrician", "CC0", "https://commons.wikimedia.org/wiki/File:Sony_Duad_(Japanese_market_Ferri_Chrome)_cassette_(transparent).png"),
    ("Record", "12-inch vinyl LP", "Evan-Amos", "Public domain", "https://commons.wikimedia.org/wiki/File:12in-Vinyl-LP-Record-Angle.jpg"),
    ("Headphones", "Sony MDR-CD580", "Evan-Amos", "Public domain", "https://commons.wikimedia.org/wiki/File:Sony-MDR-CD580-Headphones.jpg"),
    ("Film roll", "Kodak Max 400", "Evan-Amos", "Public domain", "https://commons.wikimedia.org/wiki/File:Kodak-Max-400-35mm-Film.jpg"),
    ("Camera, seen from above", "Camera with lens on wood", "Jay Simmons (Unsplash)", "CC0", "https://commons.wikimedia.org/wiki/File:Camera_with_lens_on_wood_(Unsplash).jpg"),
    ("Game controller", "Xbox One controller", "Evan-Amos", "Public domain", "https://commons.wikimedia.org/wiki/File:Microsoft-Xbox-One-controller.jpg"),
    ("Map", "Beijing di tu = Map of Peking, Library of Congress", "Unknown", "Public domain", "https://commons.wikimedia.org/wiki/File:Beijing_di_tu_%3D_Map_of_Peking._LOC_2006458404.jpg"),
    ("Woodblock print", "Katsushika Hokusai, Under the Wave off Kanagawa, Art Institute of Chicago", "Hokusai", "CC0", "https://commons.wikimedia.org/wiki/File:1952.343_-_Under_the_Wave_off_Kanagawa_(Kanagawa_oki_nami.jpg"),
    ("Painting", "Vincent van Gogh, Wheat Field with Cypresses, The Metropolitan Museum of Art", "Van Gogh", "Public domain", "https://commons.wikimedia.org/wiki/File:Wheat-Field-with-Cypresses-(1889)-Vincent-van-Gogh-Met.jpg"),
    ("Postcard", "Greetings from Los Angeles, large-letter postcard", "Unknown", "Public domain", "https://commons.wikimedia.org/wiki/File:602,_Greetings_from_(NBY_436165).jpg"),
    ("Photo, palms", "Venice Beach palm trees at sunset", "Stuart Guest-Smith (Unsplash)", "CC0", "https://commons.wikimedia.org/wiki/File:Venice_Beach_palm_trees_at_sunset_(Unsplash).jpg"),
    ("Postcard, Paris", "Eiffel Tower and fountain, Exposition Universelle, 1889, photochrom", "Library of Congress", "Public domain", "https://commons.wikimedia.org/wiki/File:Eiffel_Tower_and_fountain,_Exposition_Universal,_1889,_Paris,_France.jpg"),
    ("Postcard, Venice", "Grand Canal, photochrom", "Detroit Publishing Co.", "Public domain", "https://commons.wikimedia.org/wiki/File:Grand_Canal_photochrom_2c.jpg"),
    ("Postcard, Great Wall", "Evocative view of the Great Wall of China", "Wikimedia Commons contributor", "CC0", "https://commons.wikimedia.org/wiki/File:Evocative_view_of_the_Great_Wall_of_China.jpg"),
    ("Postcard, Agra", "Taj Mahal, photochrom", "Library of Congress", "Public domain", "https://commons.wikimedia.org/wiki/File:Agra,_Taj_Mahal_LCCN95505064.jpg"),
    ("Postcard, Bavaria", "Neuschwanstein Castle, photochrom", "Library of Congress", "Public domain", "https://commons.wikimedia.org/wiki/File:Neuschwanstein_Castle_LOC_print_rotated.jpg"),
    ("Postcard, New York", "Statue of Liberty, Detroit Photographic Company", "Detroit Photographic Company", "Public domain", "https://commons.wikimedia.org/wiki/File:Detroit_Photographic_Company_(0707)_-_Statue_of_Liberty.jpg"),
    ("Postcard, Giza", "Temple of the Sphinx, photochrom", "Photoglob Co.", "Public domain", "https://commons.wikimedia.org/wiki/File:Kairo,_Temple_du_Sphinx_LCCN2017656954.jpg"),
]
CLIP = ('<svg class="clip" viewBox="0 0 40 104" aria-hidden="true"><path d="M13 34V80a8.5 8.5 0 0 0 17 0V20a13 13 0 0 0-26 0V82a17 17 0 0 0 34 0V36" '
        'fill="none" stroke="#8b9097" stroke-width="3.4" stroke-linecap="round"/></svg>')
POSTMARK = ('<svg class="postmark" viewBox="0 0 140 140" aria-hidden="true"><defs><path id="pm" d="M70 70m-52 0a52 52 0 1 1 104 0a52 52 0 1 1-104 0"/></defs>'
            '<g fill="none" stroke="#161615" stroke-width="2.2"><circle cx="70" cy="70" r="64"/><circle cx="70" cy="70" r="40"/></g>'
            '<text font-family="IBM Plex Mono, monospace" font-size="12.5" fill="#161615" letter-spacing="2.2"><textPath href="#pm" startOffset="2%">TSINGHUA · BEIJING · XINYA COLLEGE ·</textPath></text>'
            '<text x="70" y="67" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="13" fill="#161615">DEC</text>'
            '<text x="70" y="84" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="13" fill="#161615">2026</text></svg>')


SITE_JS = r"""// copy the email address
document.querySelectorAll('[data-copy]').forEach(function (b) {
  b.addEventListener('click', function () {
    var s = b.parentElement.querySelector('[role="status"]');
    navigator.clipboard.writeText(b.dataset.copy).then(function () { s.textContent = 'Copied.'; },
      function () { s.textContent = 'Could not copy. Please select the address above.'; });
    setTimeout(function () { s.textContent = ''; }, 3500);
  });
});

// gallery: a print opens large; click outside, the button or Esc closes it
(function () {
  var links = document.querySelectorAll('[data-zoom]');
  if (!links.length || !window.HTMLDialogElement) return;
  var d = document.createElement('dialog');
  d.className = 'lightbox';
  d.innerHTML = '<img alt=""><form method="dialog"><button>Close</button></form>';
  document.body.appendChild(d);
  links.forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault();
      var img = d.querySelector('img');
      img.src = a.href; img.alt = a.querySelector('img').alt;
      d.showModal();
    });
  });
  d.addEventListener('click', function (e) { if (e.target === d) d.close(); });
})();

// the desk
(function () {
  var desk = document.querySelector('[data-desk]');
  if (!desk) return;
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var things = [].slice.call(desk.querySelectorAll('.thing'));

  // once per visit, the things are set down one after another
  if (!reduce && things[0].animate) {
    var seen = false;
    try { seen = sessionStorage.getItem('desk'); sessionStorage.setItem('desk', '1'); } catch (e) {}
    if (!seen) {
      var lift = desk.offsetWidth * 0.03;
      things.forEach(function (el, i) {
        var a = (i % 2 ? 1 : -1) * (4 + (i % 5) * 2);
        el.animate([{ opacity: 0, scale: '1.16', rotate: a + 'deg', translate: '0 ' + (-lift) + 'px' }, { opacity: 1, offset: 0.6 }, {}],
          { duration: 620, delay: 120 + i * 38, easing: 'cubic-bezier(.2,.9,.3,1.12)', fill: 'backwards' });
      });
    }
  }

  // with a mouse, everything can be picked up, thrown and put back. A short click on a paper still opens its page.
  if (!window.matchMedia('(hover: hover) and (pointer: fine)').matches) return;
  desk.classList.add('live');
  var tidy = desk.querySelector('[data-tidy]'), shuffle = desk.querySelector('[data-shuffle]'), top = 30, raf = 0;

  // depth: taller things shift a little against the pointer
  if (!reduce) desk.addEventListener('pointermove', function (e) {
    if (raf) return;
    raf = requestAnimationFrame(function () {
      raf = 0;
      var r = desk.getBoundingClientRect();
      desk.style.setProperty('--px', ((e.clientX - r.left) / r.width - 0.5).toFixed(3));
      desk.style.setProperty('--py', ((e.clientY - r.top) / r.height - 0.5).toFixed(3));
    });
  });

  things.forEach(function (el) {
    var sx, sy, lx, ly, lt = 0, ox = 0, oy = 0, dx = 0, dy = 0, vx = 0, vy = 0, moved = false, coast = 0, turns = 0;
    var kind = el.dataset.kind, spinEl = el.querySelector('.spin');
    function place() {
      el.style.setProperty('--dx', dx + 'px'); el.style.setProperty('--dy', dy + 'px');
      if (kind === 'ball') spinEl.style.setProperty('--spin', (dx / (el.offsetWidth / 2) * 57.3) + 'deg');   // a ball rolls as far as it travels
    }
    function glide() {                               // let go while moving and it slides on, slowing down
      var last = performance.now();
      coast = requestAnimationFrame(function step(now) {
        var dt = Math.min(32, now - last); last = now;
        dx += vx * dt; dy += vy * dt;
        var f = Math.pow(0.994, dt); vx *= f; vy *= f;
        var r = el.getBoundingClientRect(), d = desk.getBoundingClientRect(), cx = r.left + r.width / 2, cy = r.top + r.height / 2;
        if ((cx < d.left && vx < 0) || (cx > d.right && vx > 0)) vx = -vx * 0.4;
        if ((cy < d.top && vy < 0) || (cy > d.bottom && vy > 0)) vy = -vy * 0.4;
        place();
        if (Math.abs(vx) + Math.abs(vy) > 0.02) coast = requestAnimationFrame(step);
      });
    }
    el.addEventListener('dragstart', function (e) { e.preventDefault(); });
    el.addEventListener('pointerdown', function (e) {
      if (e.button !== 0) return;
      cancelAnimationFrame(coast);
      sx = lx = e.clientX; sy = ly = e.clientY; lt = e.timeStamp; vx = vy = 0; ox = dx; oy = dy; moved = false;
      el.classList.remove('back'); el.classList.add('held'); el.style.zIndex = ++top;
      el.setPointerCapture(e.pointerId);
    });
    el.addEventListener('pointermove', function (e) {
      if (!el.classList.contains('held')) return;
      dx = ox + e.clientX - sx; dy = oy + e.clientY - sy;
      var dt = Math.max(1, e.timeStamp - lt);
      vx = 0.7 * vx + 0.3 * (e.clientX - lx) / dt; vy = 0.7 * vy + 0.3 * (e.clientY - ly) / dt;
      lx = e.clientX; ly = e.clientY; lt = e.timeStamp;
      if (Math.abs(e.clientX - sx) + Math.abs(e.clientY - sy) > 5) moved = true;
      el.style.setProperty('--tilt', Math.max(-7, Math.min(7, vx * 5)) + 'deg');      // it swings a little as it is carried
      place();
    });
    function drop(e) {
      if (!el.classList.contains('held')) return;
      el.classList.remove('held'); el.style.setProperty('--tilt', '0deg');
      if (moved && tidy) tidy.hidden = false;
      if (e.timeStamp - lt > 80) vx = vy = 0;         // it was held still before letting go
      if (!reduce && moved && Math.abs(vx) + Math.abs(vy) > 0.25) glide();
    }
    el.addEventListener('pointerup', drop); el.addEventListener('pointercancel', drop);
    el.addEventListener('click', function (e) { if (moved) { e.preventDefault(); moved = false; } });
    if (kind === 'record') el.addEventListener('click', function () {                   // a short click gives the record a turn
      turns += 360; spinEl.style.transition = 'transform 1.6s cubic-bezier(.3,.6,.2,1)'; spinEl.style.setProperty('--spin', turns + 'deg');
    });
    el._move = function (x, y, tilt) {
      cancelAnimationFrame(coast); vx = vy = 0; dx = ox = x; dy = oy = y;
      el.classList.add('back'); el.style.setProperty('--tilt', tilt + 'deg'); place();
    };
  });

  if (shuffle) shuffle.addEventListener('click', function () {
    var s = desk.offsetWidth * 0.045;
    things.forEach(function (el) {
      if (el.tagName === 'A' && !el.dataset.kind) return;                  // the papers that are links stay where they are
      el._move((Math.random() * 2 - 1) * s, (Math.random() * 2 - 1) * s, Math.random() * 16 - 8);
      el.style.zIndex = 10 + Math.floor(Math.random() * 15);
    });
    if (tidy) tidy.hidden = false;
  });
  if (tidy) tidy.addEventListener('click', function () {
    things.forEach(function (el) { el._move(0, 0, 0); el.style.zIndex = ''; });
    tidy.hidden = true; top = 30;
  });
})();
"""


def authors(s):
    a, b = s.split("Yuxin Li")
    return f"{escape(a)}<strong>Yuxin Li</strong>{escape(b)}"


def header_html(root, active=""):
    cur = ' aria-current="page"'
    nav = "".join(f'<a href="{root}{href}"{cur if label == active else ""}>{label}</a>' for label, href in NAV)
    return f"""<header class="site-header wrap">
  <a class="mark" href="{root or './'}" aria-label="Yuxin Li, home"><span>Yuxin</span><b>Li</b></a>
  <nav aria-label="Main">{nav}</nav>
</header>"""


def footer_html(root):
    return f"""<footer class="site-footer wrap">
  <span>© 2026 Yuxin Li</span>
  <a href="mailto:{EMAIL}">{EMAIL}</a>
  <a href="https://github.com/Cx300-fh">GitHub</a>
  <a href="{root}credits/">Object photos</a>
</footer>"""


def page(path, title, desc, body, active="", root=""):
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="author" content="Yuxin Li">
<link rel="icon" type="image/svg+xml" href="{root}assets/img/favicon.svg">
<link rel="preload" href="{root}assets/fonts/InterTight800.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{root}assets/site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
{header_html(root, active)}
<main id="main">
{body}
</main>
{footer_html(root)}
<script src="{root}assets/site.js" defer></script>
</body>
</html>
"""
    f = OUT / path
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(html, encoding="utf-8")


def strip(root, frames):
    return '<div class="strip" aria-hidden="true">' + "".join(f'<img src="{root}assets/img/frame-{i:02d}.jpg" alt="" loading="lazy">' for i in frames) + "</div>"


def film(root):
    return f"""<div class="screen">
  <span class="tape"></span><span class="tape"></span>
  <video controls preload="none" playsinline poster="{root}assets/video/poster.jpg" aria-label="ScienceSight teaser film, 90 seconds">
    <source src="{root}assets/video/sciencesight-teaser.mp4" type="video/mp4">
  </video>
  {strip(root, [1, 2, 3, 5, 7, 10, 11])}
</div>"""


def paper_rows(root):
    rows = []
    for p in PAPERS:
        links = f'<a href="{p["paper"]}">Paper</a><a href="{p["project"]}">Project page</a>' + (f'<a href="{p["code"]}">Code</a>' if p["code"] else "")
        rows.append(f"""<article class="paper">
  <a class="paper-fig" style="--r:{p['r']}" href="{p['project']}" aria-label="{p['name']} project page">{CLIP}
    <span class="print" style="display:block"><img src="{root}assets/img/{p['img']}" alt="{escape(p['alt'])}" loading="lazy"></span></a>
  <div>
    <h3><a href="{p['paper']}">{p['name']}</a></h3>
    <p class="sub">{escape(p['sub'])}</p>
    <p class="desc">{escape(p['desc'])}</p>
    <p class="authors">{authors(p['authors'])}</p>
    <p class="typed">{escape(p['meta'])}</p>
    <div class="links">{links}</div>
  </div>
</article>""")
    return '<div class="papers">' + "\n".join(rows) + "</div>"


def post_cards(root=""):
    return '<div class="cards">' + "\n".join(f"""<article class="card" style="--r:{p['r']}">
  <p class="typed"><span>{p['date']}</span><span>{p['length']}</span></p>
  <h3><a href="{root}{p['href']}">{escape(p['title'])}</a></h3>
  <p>{escape(p['text'])}</p>
  <div class="links"><a href="{root}{p['href']}">{p['verb']}</a></div>
</article>""" for p in POSTS) + "</div>"


def home():
    r = ""
    o = f"{r}assets/obj/"
    body = f"""<section class="hero" aria-labelledby="name">
  <div class="desk" data-desk>
    <div class="hero-text">
      <h1 id="name">Yuxin Li<span class="dot">.</span></h1>
      <p class="intro">Undergraduate at Tsinghua University, in Xinya College. I build and evaluate agent systems: planning and tool use over long tasks, automated scientific workflows, and embodied agents with world models.</p>
      <div class="links"><a href="cv/">CV</a><a href="https://github.com/Cx300-fh">GitHub</a><a href="mailto:{EMAIL}">Email</a></div>
    </div>

    <a class="thing flat m-hide" href="cv/" style="--x:4.6;--y:26.2;--w:10.2;--r:-1.5deg;--z:4;view-transition-name:sheet-cv">
      <img class="sheet-img" src="{r}assets/img/cv-sheet.jpg" alt="Curriculum vitae" width="700" height="991">
      <span class="idphoto"><span class="tape"></span><img src="{r}assets/img/id-photo.jpg" alt=""></span><span class="tag hand">CV</span></a>
    <a class="thing flat m-hide" href="publications/" style="--x:16.8;--y:26.2;--w:14.2;--z:4">
      <span class="stack">{CLIP}<span class="print p-back"><img src="{r}assets/img/mbench.jpg" alt=""></span><span class="print p-front"><img src="{r}assets/img/parallelworld.jpg" alt="Papers"></span></span>
      <span class="tag hand">papers</span></a>
    <a class="thing flat m-hide" href="blog/" style="--x:32.6;--y:26.6;--w:8.4;--r:2deg;--z:4">
      <span class="minicard">Planner × Skill<br>Astra: Embodiment<br>Is Not Dead</span><span class="tag hand">notes</span></a>
    <a class="thing flat m-hide" href="projects/sciencesight/" style="--x:16.8;--y:41.4;--w:23.6;--r:-1deg;--z:4;view-transition-name:film" aria-label="ScienceSight, the film">
      {strip(r, [1, 3, 8, 9, 11])}<span class="tag hand">ScienceSight, the film</span></a>

    <div class="pile">
    <div class="thing" data-kind="record" style="--x:51.4;--y:2.8;--w:15.8;--h:.4;--z:2;--mx:24;--my:3;--mw:46"><img class="spin" src="{o}vinyl.webp" alt="" aria-hidden="true"></div>
    <div class="thing flat" style="--x:43.4;--y:2.4;--w:16.4;--r:-3deg;--z:3;--mx:3;--my:2;--mw:47"><img src="{o}sleeve.jpg" alt="" aria-hidden="true"></div>
    <div class="thing" style="--x:44.2;--y:15.6;--w:7.2;--r:-7deg;--h:.9;--z:6;--mx:5;--my:42;--mw:21"><img src="{o}cassette.webp" alt="" aria-hidden="true"><span class="hand cassette-label">R&amp;B / hip-hop</span></div>
    <div class="thing" style="--x:68.4;--y:1.6;--w:3.1;--r:-8deg;--h:.3;--z:5;--mx:84;--my:3;--mw:10"><img class="sticker" src="{r}assets/img/dog.jpg" alt="" aria-hidden="true"></div>
    <div class="thing flat" style="--x:70.4;--y:2.4;--w:12.8;--r:2deg;--z:2;--mx:50;--my:46;--mw:46"><span class="tape" style="left:38%;top:-.7cqw;transform:rotate(-4deg)"></span><span class="print"><img src="{o}wave.jpg" alt="" aria-hidden="true"></span></div>
    <div class="thing flat m-hide" style="--x:76.8;--y:9.6;--w:7.4;--r:-5deg;--z:3"><span class="print"><img src="{o}vangogh.jpg" alt="" aria-hidden="true"></span></div>

    <div class="thing flat" style="--x:85.4;--y:1.8;--w:12.8;--r:3deg;--z:2;--mx:4;--my:66;--mw:38"><img class="hero-map" src="{o}map-beijing.jpg" alt="" aria-hidden="true"></div>
    <div class="thing" style="--x:86.4;--y:3.4;--w:10.8;--r:-12deg;--h:2.4;--z:6;--mx:8;--my:71;--mw:31"><img src="{o}camera-top.webp" alt="" aria-hidden="true"></div>
    <div class="thing" style="--x:96.6;--y:13.2;--w:2.1;--r:14deg;--h:1.6;--z:7;--mx:42;--my:92;--mw:6"><img src="{o}film.webp" alt="" aria-hidden="true"></div>

    <a class="thing" data-kind="ball" href="https://cx300-fh.github.io/NBA/" aria-label="Courtside, my NBA site" style="--x:44.6;--y:20.6;--w:15.2;--h:3.2;--z:7;--mx:4;--my:104;--mw:38"><img class="spin" src="{o}basketball.webp" alt=""><span class="tag hand">Courtside, my NBA site</span></a>
    <div class="thing flat" style="--x:61.6;--y:19.4;--w:10;--r:-6deg;--z:3;--mx:50;--my:84;--mw:38"><img src="{o}la-postcard.jpg" alt="" aria-hidden="true"></div>
    <div class="thing" style="--x:62;--y:27.6;--w:8.8;--r:-10deg;--h:1.8;--z:7;--mx:46;--my:106;--mw:25"><img src="{o}controller.webp" alt="" aria-hidden="true"></div>
    <div class="thing flat" style="--x:73.6;--y:17.8;--w:6.6;--r:5deg;--z:3;--mx:47;--my:131;--mw:21"><span class="print snap"><img src="{o}palms.jpg" alt="" aria-hidden="true"></span></div>
    <a class="thing flat m-hide" href="gallery/" style="--x:72.4;--y:27.4;--w:10.4;--r:-3deg;--z:4"><span class="print snap"><img src="{o}snap-skyline.jpg" alt="Gallery"></span><span class="tag hand">gallery</span></a>
    <div class="thing" style="--x:86;--y:17.8;--w:10;--r:-8deg;--h:2.2;--z:6;--mx:73;--my:104;--mw:23"><img src="{o}headphones.webp" alt="" aria-hidden="true"></div>

    <div class="thing flat" style="--x:43.2;--y:40.2;--w:10.6;--r:-3deg;--z:3;--mx:4;--my:164;--mw:45"><span class="print"><img src="{o}card-eiffel.jpg" alt="" aria-hidden="true"></span></div>
    <div class="thing flat" style="--x:51;--y:41.2;--w:10.6;--r:2deg;--z:4;--mx:51;--my:167;--mw:45"><span class="print"><img src="{o}card-venice.jpg" alt="" aria-hidden="true"></span></div>
    <div class="thing flat" style="--x:58.8;--y:40;--w:10.6;--r:-1.5deg;--z:3;--mx:5;--my:197;--mw:45"><span class="print"><img src="{o}card-greatwall.jpg" alt="" aria-hidden="true"></span></div>
    <div class="thing flat" style="--x:66.6;--y:41.4;--w:10.6;--r:3deg;--z:4;--mx:50;--my:200;--mw:45"><span class="print"><img src="{o}card-taj.jpg" alt="" aria-hidden="true"></span></div>
    <div class="thing flat m-hide" style="--x:74.4;--y:40;--w:10.6;--r:-2deg;--z:3"><span class="print"><img src="{o}card-neuschwanstein.jpg" alt="" aria-hidden="true"></span></div>
    <div class="thing flat m-hide" style="--x:82.2;--y:41.2;--w:10.6;--r:1.5deg;--z:4"><span class="print"><img src="{o}card-liberty.jpg" alt="" aria-hidden="true"></span></div>
    <div class="thing flat m-hide" style="--x:91.6;--y:38.4;--w:7.2;--r:5deg;--z:5"><span class="print"><img src="{o}card-sphinx.jpg" alt="" aria-hidden="true"></span></div>
    </div>
    <span class="hand hint"><span aria-hidden="true">go on, move things around, or </span><button type="button" data-shuffle>shuffle</button></span>
    <button class="tidy" type="button" hidden data-tidy>Tidy the desk</button>
  </div>
</section>

<section class="section wrap" aria-labelledby="now">
  <h2 id="now">Now</h2>
  <div class="spread">
    {film(r)}
    <div class="spread-copy">
      <p class="wordmark"><span>Science</span><b>Sight</b></p>
      <p class="pair"><b>AI can run the experiment<span class="dot">.</span></b><span>Can it read the result?</span></p>
      <p class="body">ScienceSight is a benchmark for scientific judgment in AI-led experiments. An agent works in a simulated lab across 35 tasks, and a rubric scores how it plans, reads surprising results and revises its predictions.</p>
      <p class="body">I designed eight of its physics tasks and led the acceptance standard every task has to pass.</p>
      <div class="links"><a href="projects/sciencesight/">About the project</a><a href="{SCISIGHT}">ScienceSight site</a></div>
      <span class="hand">90 seconds, sound on</span>
    </div>
  </div>
</section>

<section class="section wrap" aria-labelledby="pubs">
  <h2 id="pubs">Papers</h2>
  {paper_rows(r)}
</section>

<section class="section wrap" aria-labelledby="writing">
  <h2 id="writing">Notes</h2>
  {post_cards()}
</section>

<section class="section wrap" aria-labelledby="about">
  <h2 id="about">About</h2>
  <div class="postcard">
    <div class="message">
      <p>I study electronic information science and technology at Tsinghua University, in Xinya College, class of 2028.</p>
      <p>My work has moved from world models and embodied reasoning, with Prof. Yueqi Duan’s group (MBench, ParallelWorld), toward agent systems and AI for science: ScienceSight and OSWorld-Science 2.0.</p>
      <p>Off the clock: R&amp;B and hip-hop, basketball, travel and photography. I also make videos with Tsinghua’s student press corps.</p>
      <div class="links"><a href="cv/">Curriculum vitae</a><a href="https://github.com/Cx300-fh">GitHub</a></div>
      <p class="hand" aria-hidden="true">Yuxin</p>
    </div>
    <div class="address">
      <div class="stamp"><img src="{r}assets/img/dog.jpg" alt="" aria-hidden="true"></div>{POSTMARK}
      <p class="line">Yuxin Li</p>
      <p class="line">Xinya College, Tsinghua University, Beijing</p>
      <p class="line email"><a href="mailto:{EMAIL}">{EMAIL}</a></p>
      <button type="button" data-copy="{EMAIL}">Copy email address</button>
      <p role="status"></p>
    </div>
  </div>
</section>"""
    page("index.html", "Yuxin Li", "Yuxin Li is an undergraduate at Tsinghua University working on agent systems, AI for science, embodied intelligence and world models.", body)


def head(title, lede=""):
    return f'<div class="page-head wrap"><h1 class="page-title">{title}</h1>' + (f'<p class="lede">{lede}</p>' if lede else "") + "</div>"


def publications():
    r = "../"
    page("publications/index.html", "Publications, Yuxin Li", "Papers by Yuxin Li on embodied reasoning and world models.",
         head("Papers") + f'<div class="wrap">{paper_rows(r)}</div>', "Publications", r)


def blog():
    r = "../"
    page("blog/index.html", "Blog, Yuxin Li", "Research notes and surveys on embodied intelligence, planners and robot learning.",
         head("Notes", "Essays and surveys on embodied intelligence, world models and robot learning, in English and Chinese.") + f'<div class="wrap">{post_cards(r)}</div>', "Blog", r)


def entry(e, points=True):
    body = ("<ul>" + "".join(f"<li>{escape(x)}</li>" for x in e["points"]) + "</ul>") if points and "points" in e else f"<p>{escape(e['text'])}</p>"
    link = f'<a href="{e["href"]}">{escape(e["title"])}</a>' if e.get("href") else escape(e["title"])
    return f'<article class="entry"><p class="when">{e["when"]}</p><div><h3>{link}</h3><p class="role">{escape(e["role"])}</p>{body}</div></article>'


def projects():
    r = "../"
    research = [dict(CV_PROJECTS[1], href="sciencesight/"), CV_PROJECTS[0], CV_PROJECTS[2]]
    body = head("Projects", "Benchmarks for agents that do science, and the robots and boards that came before.") + f"""<div class="wrap">
  <div class="spread">
    {film(r)}
    <div class="spread-copy">
      <p class="wordmark"><span>Science</span><b>Sight</b></p>
      <p class="pair"><b>AI can run the experiment<span class="dot">.</span></b><span>Can it read the result?</span></p>
      <p class="body">A benchmark for scientific judgment in AI-led experiments. I designed eight of its physics tasks and led the acceptance standard.</p>
      <div class="links"><a href="sciencesight/">About the project</a></div>
    </div>
  </div>
  <div class="doc sheet">
    <h2>Research projects</h2>
    {''.join(entry(e) for e in research)}
    <h2>Competitions</h2>
    {''.join(entry(e, False) for e in OTHER_PROJECTS)}
  </div>
</div>"""
    page("projects/index.html", "Projects, Yuxin Li", "Projects by Yuxin Li: ScienceSight, OSWorld-Science 2.0, forecasting with language models, robots and hardware.", body, "Projects", r)


def sciencesight():
    r = "../../"
    me = CV_PROJECTS[1]["points"]
    body = f"""<div class="page-head wrap"><h1 class="page-title" style="text-transform:none"><span style="font-weight:300">Science</span>Sight</h1>
<p class="lede">A benchmark for scientific judgment in AI-led experiments. November 2026 to present.</p></div>
<div class="wrap">
  <div style="margin-top:36px;max-width:980px;view-transition-name:film">{film(r)}</div>
  <div class="doc sheet">
    <h2>What it asks</h2>
    <p class="pair" style="margin-top:16px"><b>AI can run the experiment<span class="dot">.</span></b><span>Can it read the result?</span></p>
    <p>Two reports can reach the same conclusion by different reasoning. ScienceSight puts an agent in a simulated lab and looks at what it predicted, which experiments it chose, and what evidence it used to decide. This version has 35 tasks across physics, chemistry and biology, each with its own rubric.</p>
    <div class="three">
      <div><h3>Fore<b>sight</b></h3><p>Before the test. Several explanations fit. Which experiment will tell us the most within the budget?</p></div>
      <div><h3>In<b>sight</b></h3><p>During the test. A result defies expectations. Is it measurement error or a real effect, and what should the next run be?</p></div>
      <div><h3>Hind<b>sight</b></h3><p>After the test. What did the agent learn, and does it hold under conditions nobody has measured yet?</p></div>
    </div>

    <h2>Three kinds of task</h2>
    <ul>
      <li><strong>Error analysis.</strong> Two readings agree. Are they accurate?</li>
      <li><strong>Negative results.</strong> No peak on the trace. No product, or a peak below what the instrument can see?</li>
      <li><strong>Discovery.</strong> Design the experiment, then predict a condition that was held back.</li>
    </ul>

    <h2>Inside one task</h2>
    <p>Steer the front row of a wind farm and the back rows gain. At 7 m/s the trade paid 3.9%. In the reference run shown in the film, the agent writes down 16 forecasts, reruns the farm at 8 m/s in the simulated tunnel, and reads the result row by row.</p>
    <div class="readout">lock    16 forecasts
run     8 m/s     yaw 18° 18° 0°
rows    −9.1      +1.7      +6.7 pp
farm    <b>−0.7 %</b></div>
    <p>The gain is gone. The agent rewrites its forecasts and switches plans, and the rubric gives credit for that.</p>
    <div class="figs">
      <figure style="--r:-.8deg"><span class="tape" style="left:38%;top:-14px;transform:rotate(-3deg)"></span><div class="print"><img src="{r}assets/img/sim-ph09.jpg" alt="Simulated wind tunnel with nine model turbines; tower bands show each row's change" loading="lazy"></div><figcaption class="hand">nine turbines, 8 m/s</figcaption></figure>
      <figure style="--r:.9deg"><span class="tape" style="left:42%;top:-14px;transform:rotate(4deg)"></span><div class="print"><img src="{r}assets/img/sim-c44.jpg" alt="Simulated balance weighing a sorbent pack beside an empty shell" loading="lazy"></div><figcaption class="hand">weigh on arrival: pack +2.457 mg, empty shell +2.310</figcaption></figure>
    </div>

    <h2>What I worked on</h2>
    <ul>{''.join(f'<li>{escape(x)}</li>' for x in me)}<li>Directed the 90-second teaser above.</li></ul>
    <p style="margin-top:22px"><a href="{SCISIGHT}"><strong>Visit the ScienceSight site</strong></a></p>
  </div>
</div>"""
    page("projects/sciencesight/index.html", "ScienceSight, Yuxin Li", "ScienceSight, a benchmark for scientific judgment in AI-led experiments, and what Yuxin Li worked on.", body, "Projects", r)


def cv():
    r = "../"
    def cv_entry(e):
        return (f'<article class="entry"><h3>{escape(e["title"])}</h3><p class="when">{e["when"]}</p><div class="body"><p class="role">{escape(e["role"])}</p>'
                f'<ul>{"".join(f"<li>{escape(x)}</li>" for x in e["points"])}</ul></div></article>')
    body = head("CV") + f"""<div class="wrap">
  <div class="cv-actions"><a href="{r}assets/Yuxin-Li-CV.pdf" download>Download PDF (English)</a><a href="{r}assets/Yuxin-Li-CV-zh.pdf" download>下载中文版 PDF</a></div>
  <div class="doc sheet cv" style="view-transition-name:sheet-cv">
    <header><h1>Yuxin Li</h1><p>{EMAIL} &nbsp;|&nbsp; cx300-fh.github.io &nbsp;|&nbsp; github.com/Cx300-fh</p></header>
    <h2>Education</h2>
    <article class="entry"><h3>Tsinghua University</h3><p class="when">Aug 2024 – Jun 2028</p><div class="body"><p class="role">Electronic Information Science and Technology, Xinya College. GPA 3.7/4.0</p>
      <p>Research interests: agentic systems, AI for science, embodied intelligence, world models. Focus on LLM-driven agent architecture, planning and tool use for complex tasks, automated scientific workflows, and verifiable closed-loop reasoning.</p></div></article>
    <h2>Projects</h2>
    {''.join(cv_entry(e) for e in CV_PROJECTS)}
    <h2>Honors</h2>
    <ul>{''.join(f'<li>{escape(x)}</li>' for x in CV_HONORS)}</ul>
    <h2>Skills</h2>
    <ul>{''.join(f'<li><strong>{a}:</strong> {escape(b)}</li>' for a, b in CV_SKILLS)}</ul>
  </div>
</div>"""
    page("cv/index.html", "CV, Yuxin Li", "Curriculum vitae of Yuxin Li: education, projects, honors and skills.", body, "CV", r)


def gallery():
    r = "../"
    shots = [("g-portrait", "Yuxin in dark sunglasses and a cable-knit sweater, studio portrait", "studio day", "-1.6deg", 667, 1000, ""),
             ("g-skyline", "Yuxin by the water at night, a lit skyline behind", "city lights", "1.4deg", 1000, 667, ""),
             ("g-hall", "Yuxin in sunglasses, turning round in a row of auditorium seats", "back row", "-1deg", 1000, 563, "")]
    figs = "".join(f"""<figure style="--r:{rot};{vt}"><span class="tape" style="left:38%;top:0;transform:rotate(-4deg)"></span>
    <a class="print" href="{r}assets/img/{name}-full.jpg" data-zoom><img src="{r}assets/img/{name}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy"></a>
    <figcaption class="hand">{cap}</figcaption></figure>""" for name, alt, cap, rot, w, h, vt in shots)
    body = head("Gallery", "Away from the papers.") + f"""<div class="wrap"><div class="gallery">{figs}
  <figure style="--r:2deg"><span class="tape" style="left:36%;top:0;transform:rotate(3deg)"></span>
    <a class="print" href="{r}assets/img/dog.jpg" data-zoom><img src="{r}assets/img/dog.jpg" alt="A fluffy puppy wearing a backwards black baseball cap" width="800" height="800" loading="lazy"></a>
    <figcaption class="hand">same curiosity, different hat</figcaption></figure>
</div></div>"""
    page("gallery/index.html", "Gallery, Yuxin Li", "A small personal corner.", body, "Gallery", r)


def credits():
    r = "../"
    rows = "".join(f'<tr><td>{a}</td><td><a href="{u}">{escape(b)}</a></td><td>{escape(c)}</td><td>{d}</td></tr>' for a, b, c, d, u in CREDITS)
    body = head("Object photos", "The objects, prints and photographs on the desk are public-domain or CC0 images from Wikimedia Commons. The record sleeve is drawn for this site.") + f"""<div class="wrap"><div class="doc sheet">
  <table class="credits"><thead><tr><th>Object</th><th>Source</th><th>Photographer</th><th>Licence</th></tr></thead><tbody>{rows}</tbody></table>
  <p>Typefaces: Inter Tight, IBM Plex Mono and Caveat, under the SIL Open Font License.</p>
</div></div>"""
    page("credits/index.html", "Object photos, Yuxin Li", "Sources of the object photographs used on this site.", body, "", r)


def restyle_articles():
    """The two blog articles were built by the earlier site. Their content stays as it is; this gives them the
    current header and footer, removes the old profile sidebar, and adds the stylesheets that put them on paper.
    Safe to run again on a page that has already been converted."""
    import re
    root = "../../"
    for f in sorted((OUT / "blog").glob("*/index.html")):
        s = f.read_text(encoding="utf-8")
        if "research-essay" not in s:
            continue
        s = re.sub(r'<a class="skip-link"[^>]*>.*?</a>', '', s, flags=re.S)
        s = re.sub(r'<header class="site-header wrap">.*?</header>', lambda m: header_html(root, "Blog"), s, count=1, flags=re.S)
        s = re.sub(r'<aside class="profile-sidebar">.*?</aside>', '', s, count=1, flags=re.S)
        s = re.sub(r'<footer class="[^"]*wrap">.*?</footer>', lambda m: footer_html(root), s, count=1, flags=re.S)
        if "assets/article.css" not in s:
            s = s.replace("</head>", f'<link rel="stylesheet" href="{root}assets/site.css"><link rel="stylesheet" href="{root}assets/article.css"></head>', 1)
        s = s.replace(f'<link rel="icon" href="{root}favicon.svg"', f'<link rel="icon" href="{root}assets/img/favicon.svg"')
        f.write_text(s, encoding="utf-8")


def notfound():
    body = head("Not here", "This page has moved or never existed.") + '<div class="wrap"><p class="links" style="margin-top:28px"><a href="/">Back to the desk</a></p></div>'
    page("404.html", "Page not found, Yuxin Li", "Page not found.", body, "", "/")


if __name__ == "__main__":
    for f in (home, publications, blog, projects, sciencesight, cv, gallery, credits, notfound, restyle_articles):
        f()
    (OUT / "assets" / "site.js").write_text(SITE_JS, encoding="utf-8")
    (OUT / ".nojekyll").write_text("")
    print("built", sorted(str(p.relative_to(OUT)) for p in OUT.rglob("*.html")))
