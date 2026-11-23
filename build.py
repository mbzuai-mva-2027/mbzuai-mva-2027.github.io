"""Build index.html from content.md.

content.md format (the approved page text):
  intro paragraph, then "- **Label:** value" facts, then "## Proposals" with a numbered
  list "N. Title (Supervisor)", then one section per proposal separated by a line "---":
  "## Title", "- **Label:** value" lines, then paragraphs; "### " lines become subheads.

Usage: python3 build.py   (reads content.md, writes index.html next to it)
"""
import html
import re
from pathlib import Path

HERE = Path(__file__).parent
UPDATED = "23 November 2026"


def inline(s):
    """Escape, then render **bold** and [text](url)."""
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", lambda m: f'<a href="{html.escape(m.group(2))}">{m.group(1)}</a>', s)
    return s


def facts(block):
    """'- **Label:** value' lines -> list of (label, value)."""
    out = []
    for line in block.splitlines():
        m = re.match(r"^- \*\*(.+?):\*\* (.+)$", line)
        if m:
            out.append((m.group(1), m.group(2)))
    return out


def parse(md):
    parts = [p.strip() for p in re.split(r"\n---\n", md)]
    head, sections = parts[0], parts[1:]
    intro = head.split("\n\n", 1)[0]
    head_facts = facts(head)
    toc = [re.match(r"^\d+\. (.+) \((.+)\)$", l).groups() for l in head.splitlines() if re.match(r"^\d+\. ", l)]
    props = []
    for sec in sections:
        title = re.search(r"^## (.+)$", sec, re.M).group(1)
        meta = facts(sec)
        body = sec.split("\n\n", 2)[2]  # after the title and the facts block
        props.append({"title": title, "meta": meta, "body": body})
    assert len(toc) == len(props), "Proposals list and sections disagree"
    return intro, head_facts, toc, props


def body_html(body):
    out = []
    for block in body.split("\n\n"):
        block = block.strip()
        if block.startswith("### "):
            out.append(f"<h4>{inline(block[4:])}</h4>")
        elif block:
            out.append(f"<p>{inline(block)}</p>")
    return "\n          ".join(out)


MAIL_ICON = ('<svg aria-hidden="true" viewBox="0 0 24 24" width="18" height="18"><path fill="none" stroke="currentColor" '
             'stroke-width="2" stroke-linecap="round" stroke-linejoin="round" d="M4 6h16v12H4z M4 7l8 6 8-6"/></svg>')


def card(i, p):
    rows, contact = [], None
    for label, value in p["meta"]:
        if label == "Contact":
            m = re.match(r"\[([^\]]+)\]\(mailto:([^)]+)\)", value)
            contact = m.group(2)
        else:
            rows.append(f"<div><dt>{inline(label)}</dt><dd>{inline(value)}</dd></div>")
    btn = (f'<a class="btn" href="mailto:{html.escape(contact)}">{MAIL_ICON}<span>{html.escape(contact)}</span></a>'
           if contact else "")
    return f"""
      <article class="card" id="proposal-{i}">
        <div class="card-head">
          <span class="num">{i:02d}</span>
          <h3>{inline(p["title"])}</h3>
        </div>
        <dl class="meta">
          {"".join(rows)}
          <div><dt>Contact</dt><dd>{btn}</dd></div>
        </dl>
        <div class="desc">
          {body_html(p["body"])}
        </div>
      </article>"""


def build():
    intro, head_facts, toc, props = parse((HERE / "content.md").read_text(encoding="utf-8"))
    fact_tiles = "\n          ".join(f"<div><dt>{inline(l)}</dt><dd>{inline(v[:1].upper() + v[1:])}</dd></div>" for l, v in head_facts)
    toc_items = "\n          ".join(
        f'<li><a href="#proposal-{i}"><span class="num">{i:02d}</span><span class="t">{inline(t)}</span>'
        f'<span class="who">{inline(w)}</span></a></li>' for i, (t, w) in enumerate(toc, 1))
    cards = "".join(card(i, p) for i, p in enumerate(props, 1))
    page = TEMPLATE.format(intro=inline(intro), facts=fact_tiles, toc=toc_items, cards=cards,
                           n=len(props), updated=UPDATED)
    (HERE / "index.html").write_text(page, encoding="utf-8")


TEMPLATE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Research internships at MBZUAI for MVA students, 2027</title>
  <meta name="description" content="Research internship proposals from the Computing and Mathematical Sciences Division of MBZUAI, Abu Dhabi, for students of the MVA master's (ENS Paris-Saclay), from April 2027.">
  <meta property="og:title" content="Research internships at MBZUAI for MVA students, 2027">
  <meta property="og:description" content="Internship proposals from MBZUAI's Computing and Mathematical Sciences Division, Abu Dhabi, from April 2027.">
  <meta property="og:image" content="https://mbzuai-mva-2027.github.io/assets/mbzuai-logo-navy.png">
  <meta property="og:url" content="https://mbzuai-mva-2027.github.io/">
  <meta property="og:type" content="website">
  <link rel="canonical" href="https://mbzuai-mva-2027.github.io/">
  <meta name="theme-color" content="#0c2945">
  <link rel="icon" type="image/png" href="assets/favicon.png">
  <link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
  <style>
    :root {{
      --navy-dark: #0c2945; --navy: #154677; --sand: #e5c687; --sand-soft: #f5ead2;
      --ink: #142334; --muted: #566577; --bg: #f6f4ef; --card: #ffffff; --line: #e3ded2;
    }}
    * {{ box-sizing: border-box; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      margin: 0; background: var(--bg); color: var(--ink);
      font: 17px/1.65 -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, Roboto, "Helvetica Neue", Arial, sans-serif;
      -webkit-font-smoothing: antialiased;
    }}
    a {{ color: var(--navy); }}
    .wrap {{ max-width: 940px; margin: 0 auto; padding: 0 24px; }}

    /* Header */
    .hero {{
      position: relative; overflow: hidden; color: #fff; background: var(--navy-dark);
      padding: 28px 0 44px;
    }}
    .hero::after {{
      content: ""; position: absolute; inset: 0; pointer-events: none; opacity: .55;
      background:
        radial-gradient(circle at 88% 18%, rgba(229,198,135,.22), transparent 38%),
        radial-gradient(circle at 8% 110%, rgba(21,70,119,.9), transparent 45%);
    }}
    .hero svg.net {{ position: absolute; right: -40px; top: 40px; width: 420px; opacity: .22; pointer-events: none; }}
    .hero .wrap {{ position: relative; z-index: 1; }}
    .logo img {{ height: 64px; width: auto; display: block; }}
    .eyebrow {{
      margin: 44px 0 0; color: var(--sand); font-size: 13px; font-weight: 650;
      letter-spacing: .12em; text-transform: uppercase;
    }}
    h1 {{
      margin: 10px 0 16px; font-size: clamp(31px, 5.4vw, 50px); line-height: 1.08;
      letter-spacing: -.02em; font-weight: 750; max-width: 760px;
    }}
    h1 em {{ font-style: normal; color: var(--sand); }}
    .lead {{ margin: 0; max-width: 700px; color: rgba(255,255,255,.86); font-size: 18px; }}
    .facts {{
      display: grid; grid-template-columns: 1fr 1fr 1.4fr; gap: 12px; margin: 30px 0 0; padding: 0;
    }}
    .facts div {{
      background: rgba(255,255,255,.06); border: 1px solid rgba(229,198,135,.35);
      border-radius: 12px; padding: 14px 16px;
    }}
    .facts dt {{ color: var(--sand); font-size: 12px; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; }}
    .facts dd {{ margin: 4px 0 0; font-size: 16px; line-height: 1.45; }}

    /* Contents */
    main {{ padding: 40px 0 56px; }}
    h2 {{ font-size: 14px; letter-spacing: .12em; text-transform: uppercase; color: var(--muted); margin: 0 0 14px; }}
    .toc {{ list-style: none; margin: 0 0 36px; padding: 0; display: grid; gap: 10px; }}
    .toc a {{
      display: grid; grid-template-columns: auto 1fr; column-gap: 14px; align-items: baseline;
      text-decoration: none; color: var(--ink); background: var(--card); border: 1px solid var(--line);
      border-radius: 12px; padding: 14px 18px; transition: border-color .15s, transform .15s;
    }}
    .toc a:hover {{ border-color: var(--navy); transform: translateY(-1px); }}
    .toc .num {{ grid-row: span 2; font-weight: 750; color: var(--navy); font-variant-numeric: tabular-nums; }}
    .toc .t {{ font-weight: 650; line-height: 1.35; }}
    .toc .who {{ color: var(--muted); font-size: 15px; }}

    /* Proposal cards */
    .card {{
      background: var(--card); border: 1px solid var(--line); border-top: 4px solid var(--sand);
      border-radius: 14px; padding: 30px 32px 26px; margin: 0 0 22px; scroll-margin-top: 16px;
      box-shadow: 0 1px 2px rgba(12,41,69,.04), 0 8px 24px rgba(12,41,69,.05);
    }}
    .card-head {{ display: flex; gap: 16px; align-items: flex-start; }}
    .card-head .num {{
      flex: none; width: 44px; height: 44px; border-radius: 50%; display: grid; place-items: center;
      background: var(--navy-dark); color: var(--sand); font-weight: 750; font-size: 15px;
    }}
    h3 {{ margin: 4px 0 0; font-size: clamp(21px, 3vw, 25px); line-height: 1.25; color: var(--navy-dark); letter-spacing: -.01em; }}
    .meta {{
      display: grid; grid-template-columns: minmax(0, 1.3fr) minmax(0, 1fr) auto; gap: 10px 28px;
      margin: 20px 0 18px; padding: 16px 0; border-top: 1px solid var(--line); border-bottom: 1px solid var(--line);
    }}
    .meta dt {{ font-size: 12px; font-weight: 700; letter-spacing: .1em; text-transform: uppercase; color: var(--muted); }}
    .meta dd {{ margin: 2px 0 0; }}
    .btn {{
      display: inline-flex; align-items: center; gap: 8px; margin-top: 4px; padding: 8px 14px;
      background: var(--navy); color: #fff; border-radius: 999px; text-decoration: none; font-size: 15px;
      font-weight: 600; white-space: nowrap;
    }}
    .btn:hover {{ background: var(--navy-dark); }}
    .desc p {{ margin: 0 0 14px; }}
    .desc h4 {{ margin: 22px 0 6px; font-size: 17px; color: var(--navy); }}

    /* Footer */
    footer {{ background: var(--navy-dark); color: rgba(255,255,255,.8); padding: 30px 0 36px; font-size: 15px; }}
    footer .wrap {{ display: flex; gap: 24px; align-items: center; justify-content: space-between; flex-wrap: wrap; }}
    footer img {{ height: 40px; width: auto; display: block; }}
    footer a {{ color: var(--sand); }}
    footer p {{ margin: 0; }}

    @media (max-width: 720px) {{
      body {{ font-size: 16px; }}
      .wrap {{ padding: 0 16px; }}
      .logo img {{ height: 44px; }}
      .eyebrow {{ margin-top: 32px; }}
      .lead {{ font-size: 16.5px; }}
      .facts {{ grid-template-columns: 1fr; }}
      .hero svg.net {{ width: 300px; right: -90px; top: 70px; }}
      .card {{ padding: 22px 18px 18px; }}
      .meta {{ grid-template-columns: 1fr; }}
      .card-head .num {{ width: 38px; height: 38px; font-size: 14px; }}
    }}
  </style>
</head>
<body>
  <header class="hero">
    <svg class="net" viewBox="0 0 400 400" aria-hidden="true">
      <g stroke="#e5c687" stroke-width="3" fill="none">
        <path d="M40 80 L120 60 L190 120 L270 90 L350 140 M120 60 L150 170 L230 210 L270 90 M150 170 L80 230 L130 310 L230 290 L230 210 L320 250 L350 140 M230 290 L300 350"/>
      </g>
      <g fill="#e5c687">
        <circle cx="40" cy="80" r="10"/><circle cx="120" cy="60" r="16"/><circle cx="190" cy="120" r="12"/>
        <circle cx="270" cy="90" r="18"/><circle cx="350" cy="140" r="11"/><circle cx="150" cy="170" r="14"/>
        <circle cx="230" cy="210" r="20"/><circle cx="80" cy="230" r="9"/><circle cx="130" cy="310" r="15"/>
        <circle cx="230" cy="290" r="12"/><circle cx="320" cy="250" r="14"/><circle cx="300" cy="350" r="9"/>
      </g>
    </svg>
    <div class="wrap">
      <a class="logo" href="https://mbzuai.ac.ae"><img src="assets/mbzuai-logo-bilingual-white.svg" alt="Mohamed bin Zayed University of Artificial Intelligence"></a>
      <p class="eyebrow">MVA forum &middot; 2 December 2026</p>
      <h1>Research internships at MBZUAI for <em>MVA students</em>, 2027</h1>
      <p class="lead">{intro}</p>
      <dl class="facts">
          {facts}
      </dl>
    </div>
  </header>

  <main>
    <div class="wrap">
      <h2>{n} proposals</h2>
      <ol class="toc">
          {toc}
      </ol>
{cards}
    </div>
  </main>

  <footer>
    <div class="wrap">
      <a href="https://mbzuai.ac.ae"><img src="assets/mbzuai-logo-en-white.svg" alt="MBZUAI"></a>
      <p>Computing and Mathematical Sciences Division, MBZUAI, Abu Dhabi.<br>Last updated {updated}.</p>
    </div>
  </footer>
</body>
</html>
"""

if __name__ == "__main__":
    build()
