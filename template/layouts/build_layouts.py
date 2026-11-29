# Builds the v2 layout library: one self-contained HTML per layout, each with the fixed signature strip.
# Usage: python3 template/layouts/build_layouts.py   -> writes template/layouts/F*.html (sample content only)
# Daily use: copy a layout HTML to images/YYYY/MM/<file>.html, set the theme class on <body>, replace the
# SAMPLE content, render with template/render.js, view the PNG, delete the .html before committing.
import os
HERE = os.path.dirname(os.path.abspath(__file__))

THEMES = """
body.t-cream{--bg:#F4F5F1;--ink:#102A2E;--mute:#3E4E52;--a1:#102A2E;--a2:#1E4A4E;--a3:#2E6E68;--gold:#D9B25F;--kick:#8A6420;--hot:#9A3B2E;--card:#FFFFFF;--line:#D7DCD4;--onA:#F4F5F1}
body.t-night{--bg:#0E2226;--ink:#F4F5F1;--mute:#B9C6C4;--a1:#1C3B40;--a2:#24525A;--a3:#2E6E68;--gold:#E2BE6A;--kick:#E2BE6A;--hot:#E07A5F;--card:#16313A;--line:#2C4A50;--onA:#F4F5F1}
body.t-sand{--bg:#F3ECE0;--ink:#2B1D14;--mute:#5C4A3C;--a1:#2B1D14;--a2:#6B2E24;--a3:#9A3B2E;--gold:#C99A3B;--kick:#9A3B2E;--hot:#9A3B2E;--card:#FFFBF4;--line:#DFD2BE;--onA:#FFFBF4}
body.t-paper{--bg:#FFFFFF;--ink:#14181A;--mute:#4A5458;--a1:#14181A;--a2:#33413F;--a3:#2E6E68;--gold:#D9B25F;--kick:#2E6E68;--hot:#B0412E;--card:#F3F5F4;--line:#DDE2E0;--onA:#FFFFFF}
"""

BASE = """*{box-sizing:border-box;margin:0;padding:0}
body{width:1080px;height:1350px;background:var(--bg);font-family:Inter,sans-serif;color:var(--ink);overflow:hidden;position:relative}
.wrap{padding:56px 64px 0}
.kicker{font-size:22px;font-weight:600;letter-spacing:3px;text-transform:uppercase;color:var(--kick)}
.serif{font-family:Lora,serif}
h1{font-family:Lora,serif;font-weight:700;font-size:72px;line-height:1.06;margin-top:16px;letter-spacing:-0.5px}
h1 em{font-style:italic;color:var(--a3)}
body.t-night h1 em{color:var(--gold)}
.sub{font-size:26px;line-height:1.4;color:var(--mute);margin-top:18px}
.code{font-size:17px;font-weight:700;padding:2px 8px;border-radius:6px;margin-left:6px;vertical-align:2px;background:var(--ink);color:var(--bg)}
.inv .code{background:var(--onA);color:var(--a1)}
.label{font-size:20px;font-weight:700;letter-spacing:3px;text-transform:uppercase;color:var(--mute)}
.card{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:24px 28px}
.q{font-family:Lora,serif;font-size:30px;line-height:1.3;font-weight:600}
/* ---- fixed signature strip: identical on every post ---- */
.foot{position:absolute;left:64px;right:64px;bottom:34px;display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid var(--line);padding-top:16px;gap:24px}
.src{font-size:16.5px;line-height:1.45;color:var(--mute);width:640px}
.who{white-space:nowrap;text-align:right;font-size:18px;line-height:1.35;color:var(--ink);font-weight:600}
.who span{display:block;font-weight:400;color:var(--mute);font-size:16.5px}
.who b{display:block;font-size:13px;letter-spacing:3px;color:var(--kick);font-weight:700;margin-bottom:4px}
"""

STRIP = """<div class="foot">
<p class="src">Sources: SAMPLE PUBLISHER (dd Mon yyyy); SAMPLE PUBLISHER (dd Mon yyyy). <b>V</b> official notice/filing · <b>R</b> reputable press · <b>E</b> author arithmetic: SAMPLE METHOD. Not investment advice.</p>
<p class="who"><b>PPP ARCHITECTURE SERIES</b>Ramesh Radhakrishnaraja, FCA<span>PPP &amp; project finance</span></p>
</div>"""

def page(name, theme, css, body):
    html = f"""<!doctype html>
<!-- Layout {name}. Theme classes: t-cream, t-night, t-sand, t-paper. Replace every SAMPLE text; keep .foot (signature strip) unchanged except the sources line. -->
<html><head><meta charset="utf-8"><style>{THEMES}{BASE}{css}</style></head>
<body class="{theme}">
{body}
{STRIP}
</body></html>"""
    open(os.path.join(HERE, name + '.html'), 'w').write(html)

# F01 Number decoder ladder (the original Deal Signal mechanism, restyled)
page('F01-ladder', 't-cream', """
.ladder{margin-top:34px;display:flex;flex-direction:column}
.row{display:flex;align-items:center;border-radius:12px;height:96px;padding:0 30px;gap:26px;color:var(--onA)}
.val{font-size:46px;font-weight:800;white-space:nowrap}
.lab{font-size:22px;line-height:1.3;font-weight:500}
.op{font-size:21px;font-weight:700;color:var(--kick);margin:8px 0 8px 34px}
.r1{width:952px;background:var(--a1)}.r2{width:830px;background:var(--a2)}.r3{width:700px;background:var(--a3)}
.r4{width:952px;background:var(--gold);color:#102A2E;height:110px}.r4 .code{background:#102A2E;color:#F4F5F1}
.low{display:grid;grid-template-columns:1fr 1.1fr;gap:24px;margin-top:30px}
.low ul{list-style:none;display:grid;grid-template-columns:1fr 1fr;gap:4px 10px}.low li{font-size:21px}.low li:before{content:"□ ";color:var(--hot)}
""", """<div class="wrap">
<p class="kicker">SAMPLE PROJECT · CITY, COUNTRY</p>
<h1>SAMPLE expected fact.<br><em>SAMPLE contradiction.</em></h1>
<p class="sub">SAMPLE scale · contract model and term · latest dated stage</p>
<div class="ladder">
<div class="row r1 inv"><div class="val">X,XXXm</div><div class="lab">SAMPLE headline value <span class="code">V</span></div></div>
<div class="op">SAMPLE step</div>
<div class="row r2 inv"><div class="val">X,XXXm</div><div class="lab">SAMPLE after step <span class="code">E</span></div></div>
<div class="op">SAMPLE step</div>
<div class="row r3 inv"><div class="val">XXXm</div><div class="lab">SAMPLE after step <span class="code">E</span></div></div>
<div class="op">SAMPLE step</div>
<div class="row r4"><div class="val">X.XXm</div><div class="lab">SAMPLE the number to benchmark <span class="code">E</span></div></div>
</div>
<div class="low"><div class="card"><p class="label">The lender question</p><p class="q" style="margin-top:10px">SAMPLE question?</p></div>
<div class="card"><p class="label">Not yet disclosed</p><ul style="margin-top:10px"><li>SAMPLE</li><li>SAMPLE</li><li>SAMPLE</li><li>SAMPLE</li></ul></div></div>
</div>""")

# F02 One-number card: built to be reshared
page('F02-one-number', 't-night', """
.wrap{padding-top:120px}
.big{font-family:Lora,serif;font-weight:700;font-size:260px;line-height:0.95;letter-spacing:-6px;color:var(--gold);margin-top:40px}
.unit{font-size:40px;font-weight:700;margin-top:18px}
.line{font-family:Lora,serif;font-size:52px;line-height:1.15;font-weight:600;margin-top:46px;max-width:900px}
.line em{color:var(--gold)}
.ctx{font-size:25px;line-height:1.45;color:var(--mute);margin-top:34px;max-width:900px;border-left:4px solid var(--gold);padding-left:22px}
""", """<div class="wrap">
<p class="kicker">TURNING POINT · SAMPLE MARKET</p>
<p class="big">XX%</p>
<p class="unit">SAMPLE what the number measures <span class="code">V</span></p>
<p class="line">SAMPLE one sentence on why this number <em>changes the market</em>.</p>
<p class="ctx">SAMPLE context: who it hits, dated trigger, what to watch next.</p>
</div>""")

# F03 Myth vs reality split
page('F03-myth-reality', 't-paper', """
.split{display:grid;grid-template-columns:1fr 1fr;gap:0;margin-top:40px;border-radius:16px;overflow:hidden;border:1px solid var(--line)}
.side{padding:34px 32px;min-height:600px}
.myth{background:var(--card)}.real{background:var(--a1);color:var(--onA)}
.tag{font-size:22px;font-weight:800;letter-spacing:4px}
.myth .tag{color:var(--hot)}.real .tag{color:var(--gold)}
.side h2{font-family:Lora,serif;font-size:40px;line-height:1.18;margin-top:20px}
.myth h2{text-decoration:line-through;text-decoration-color:var(--hot);text-decoration-thickness:3px;color:var(--mute)}
.side p{font-size:23px;line-height:1.45;margin-top:22px}
.real .code{background:var(--onA);color:var(--a1)}
""", """<div class="wrap">
<p class="kicker">SAMPLE TOPIC · SAMPLE REGION</p>
<h1>SAMPLE what everyone assumes<br><em>vs what the filings say.</em></h1>
<div class="split">
<div class="side myth"><p class="tag">THE ASSUMPTION</p><h2>SAMPLE common belief in one line.</h2><p>SAMPLE why people believe it.</p></div>
<div class="side real"><p class="tag">THE EVIDENCE</p><h2>SAMPLE sourced reality in one line.</h2><p>SAMPLE number one <span class="code">V</span><br>SAMPLE number two <span class="code">R</span></p></div>
</div>
</div>""")

# F04 Winners / losers board
page('F04-winners-losers', 't-cream', """
.board{display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:38px}
.col h3{font-size:22px;font-weight:800;letter-spacing:4px;padding:14px 22px;border-radius:12px 12px 0 0;color:#fff}
.win h3{background:var(--a3)}.lose h3{background:var(--hot)}
.item{background:var(--card);border:1px solid var(--line);border-top:none;padding:20px 22px}
.item:last-child{border-radius:0 0 12px 12px}
.who2{font-size:25px;font-weight:700}.why{font-size:20px;line-height:1.4;color:var(--mute);margin-top:6px}
.trig{margin-top:26px;font-size:22px;line-height:1.4}
""", """<div class="wrap">
<p class="kicker">TURNING POINT · SAMPLE TRIGGER, dd Mon yyyy</p>
<h1>SAMPLE the shift.<br><em>SAMPLE who pays for it.</em></h1>
<div class="board">
<div class="col win"><h3>GAINS</h3>
<div class="item"><p class="who2">SAMPLE party</p><p class="why">SAMPLE reason <span class="code">R</span></p></div>
<div class="item"><p class="who2">SAMPLE party</p><p class="why">SAMPLE reason <span class="code">E</span></p></div>
<div class="item"><p class="who2">SAMPLE party</p><p class="why">SAMPLE reason</p></div></div>
<div class="col lose"><h3>LOSES</h3>
<div class="item"><p class="who2">SAMPLE party</p><p class="why">SAMPLE reason <span class="code">V</span></p></div>
<div class="item"><p class="who2">SAMPLE party</p><p class="why">SAMPLE reason</p></div>
<div class="item"><p class="who2">SAMPLE party</p><p class="why">SAMPLE reason</p></div></div>
</div>
<p class="trig"><b>Watch next:</b> SAMPLE dated event that confirms or kills the shift.</p>
</div>""")

# F05 Scoreboard / league table
page('F05-scoreboard', 't-paper', """
table{width:100%;border-collapse:collapse;margin-top:34px;font-size:23px}
th{font-size:17px;letter-spacing:2.5px;text-transform:uppercase;color:var(--mute);text-align:left;padding:10px 12px;border-bottom:2px solid var(--ink)}
td{padding:17px 12px;border-bottom:1px solid var(--line)}
td.n{font-weight:800;font-size:26px;text-align:right;white-space:nowrap}
.rank{font-family:Lora,serif;font-weight:700;color:var(--kick);font-size:28px;width:56px}
.bar{height:12px;background:var(--a3);border-radius:6px}
tr.hl td{background:#FFF6DF}
.note{font-size:21px;line-height:1.4;margin-top:22px;color:var(--mute)}
""", """<div class="wrap">
<p class="kicker">SCOREBOARD · SAMPLE SCOPE, AS OF dd Mon yyyy</p>
<h1>SAMPLE the ranking says<br><em>SAMPLE the surprise.</em></h1>
<table><tr><th>#</th><th>SAMPLE item</th><th style="width:300px">Share</th><th style="text-align:right">Value</th></tr>
<tr><td class="rank">1</td><td>SAMPLE</td><td><div class="bar" style="width:280px"></div></td><td class="n">X.X <span class="code">V</span></td></tr>
<tr><td class="rank">2</td><td>SAMPLE</td><td><div class="bar" style="width:200px"></div></td><td class="n">X.X <span class="code">V</span></td></tr>
<tr class="hl"><td class="rank">3</td><td>SAMPLE highlighted</td><td><div class="bar" style="width:150px;background:var(--hot)"></div></td><td class="n">X.X <span class="code">R</span></td></tr>
<tr><td class="rank">4</td><td>SAMPLE</td><td><div class="bar" style="width:90px"></div></td><td class="n">X.X <span class="code">R</span></td></tr>
<tr><td class="rank">5</td><td>SAMPLE</td><td><div class="bar" style="width:40px"></div></td><td class="n">X.X <span class="code">E</span></td></tr>
</table>
<p class="note">SAMPLE one line on what the ranking means.</p>
</div>""")

# F06 Milestone timeline / contract clock
page('F06-timeline', 't-sand', """
.tl{position:relative;margin-top:60px;padding-left:70px}
.tl:before{content:"";position:absolute;left:28px;top:10px;bottom:10px;width:5px;background:var(--line);border-radius:3px}
.ev{position:relative;margin-bottom:34px}
.ev:before{content:"";position:absolute;left:-52px;top:8px;width:22px;height:22px;border-radius:50%;background:var(--a2);border:4px solid var(--bg)}
.ev.now:before{background:var(--gold);width:30px;height:30px;left:-56px;top:4px}
.date{font-size:20px;font-weight:800;letter-spacing:2px;color:var(--kick)}
.what{font-family:Lora,serif;font-size:32px;font-weight:600;margin-top:4px;line-height:1.2}
.det{font-size:21px;color:var(--mute);margin-top:4px}
.gap{display:inline-block;margin:-10px 0 24px -18px;background:var(--a2);color:var(--onA);font-weight:700;font-size:20px;padding:6px 14px;border-radius:8px}
""", """<div class="wrap">
<p class="kicker">SAMPLE PROJECT · THE CLOCK</p>
<h1>SAMPLE date one.<br><em>SAMPLE date two.</em></h1>
<div class="tl">
<div class="ev"><p class="date">MON YYYY</p><p class="what">SAMPLE milestone <span class="code">V</span></p><p class="det">SAMPLE detail</p></div>
<span class="gap">SAMPLE gap ≈ XX months <span class="code" style="background:#FFFBF4;color:#2B1D14">E</span></span>
<div class="ev now"><p class="date">MON YYYY · TODAY'S TRIGGER</p><p class="what">SAMPLE milestone <span class="code">R</span></p><p class="det">SAMPLE detail</p></div>
<div class="ev"><p class="date">MON YYYY</p><p class="what">SAMPLE next milestone</p><p class="det">SAMPLE detail</p></div>
</div>
</div>""")

# F07 Capital stack (vertical stacked bar + legend)
page('F07-capital-stack', 't-cream', """
.stackwrap{display:flex;gap:44px;margin-top:40px;align-items:flex-end}
.stack{width:330px;height:640px;display:flex;flex-direction:column;border-radius:14px;overflow:hidden}
.blk{display:flex;align-items:center;justify-content:center;color:var(--onA);font-weight:800;font-size:30px}
.leg{flex:1}
.li{border-left:8px solid;padding:6px 0 6px 20px;margin-bottom:26px}
.li .v{font-size:40px;font-weight:800}.li .t{font-size:22px;color:var(--mute);line-height:1.35}
""", """<div class="wrap">
<p class="kicker">SAMPLE PROJECT · WHO FUNDS IT</p>
<h1>SAMPLE expected fact.<br><em>SAMPLE contradiction.</em></h1>
<div class="stackwrap">
<div class="stack"><div class="blk" style="flex:13;background:var(--gold);color:#102A2E">XX%</div><div class="blk" style="flex:14;background:var(--a3)">XX%</div><div class="blk" style="flex:73;background:var(--a1)">XX%</div></div>
<div class="leg">
<div class="li" style="border-color:var(--gold)"><p class="v">X.Xbn <span class="code">V</span></p><p class="t">SAMPLE equity</p></div>
<div class="li" style="border-color:var(--a3)"><p class="v">X.Xbn <span class="code">V</span></p><p class="t">SAMPLE grants / mezz</p></div>
<div class="li" style="border-color:var(--a1)"><p class="v">X.Xbn <span class="code">E</span></p><p class="t">SAMPLE senior debt</p></div>
<div class="card" style="margin-top:10px"><p class="label">The lender question</p><p class="q" style="font-size:26px;margin-top:8px">SAMPLE question?</p></div>
</div></div>
</div>""")

# F08 Then vs now shift (turning point)
page('F08-then-now', 't-night', """
.shift{display:grid;grid-template-columns:1fr 90px 1fr;align-items:center;margin-top:50px}
.pane{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:30px;min-height:430px}
.pane.now{background:var(--a3);border-color:var(--a3)}
.when{font-size:20px;font-weight:800;letter-spacing:3px;color:var(--mute)}
.pane.now .when{color:var(--gold)}
.num{font-family:Lora,serif;font-size:92px;font-weight:700;margin-top:18px;line-height:1}
.desc{font-size:23px;line-height:1.4;margin-top:20px}
.arrow{font-size:70px;text-align:center;color:var(--gold);font-weight:800}
.so{margin-top:34px;font-size:25px;line-height:1.45;border-left:4px solid var(--gold);padding-left:22px}
""", """<div class="wrap">
<p class="kicker">TURNING POINT · SAMPLE TRIGGER</p>
<h1>SAMPLE the old rule.<br><em>SAMPLE the new one.</em></h1>
<div class="shift">
<div class="pane"><p class="when">THEN · YYYY</p><p class="num">X.X</p><p class="desc">SAMPLE what it was <span class="code">V</span></p></div>
<div class="arrow">→</div>
<div class="pane now inv"><p class="when">NOW · MON YYYY</p><p class="num">X.X</p><p class="desc">SAMPLE what it is <span class="code">R</span></p></div>
</div>
<p class="so"><b>So what:</b> SAMPLE who must reprice, rebid or refinance.</p>
</div>""")

# F09 Flow of money / risk (who pays whom)
page('F09-flow', 't-sand', """
.flow{margin-top:46px;display:flex;flex-direction:column;align-items:center;gap:0}
.node{width:640px;border-radius:14px;padding:22px 28px;text-align:center;color:var(--onA)}
.node .n1{font-size:30px;font-weight:800}.node .n2{font-size:20px;margin-top:4px;opacity:.9}
.edge{height:74px;display:flex;align-items:center;gap:16px;font-size:21px;font-weight:700;color:var(--kick)}
.edge i{display:block;width:5px;height:74px;background:var(--gold);border-radius:3px}
.risk{margin-top:28px;width:100%}
""", """<div class="wrap">
<p class="kicker">SAMPLE PROJECT · FOLLOW THE CASH</p>
<h1>SAMPLE expected fact.<br><em>SAMPLE contradiction.</em></h1>
<div class="flow">
<div class="node inv" style="background:var(--a1)"><p class="n1">SAMPLE payer</p><p class="n2">SAMPLE role <span class="code">V</span></p></div>
<div class="edge"><i></i>SAMPLE payment ≈ X.Xbn / yr <span class="code">E</span></div>
<div class="node inv" style="background:var(--a2)"><p class="n1">SAMPLE SPV</p><p class="n2">SAMPLE role</p></div>
<div class="edge"><i></i>SAMPLE flow</div>
<div class="node" style="background:var(--gold);color:#2B1D14"><p class="n1">SAMPLE who is last in line</p><p class="n2">SAMPLE why</p></div>
</div>
<div class="card risk"><p class="label">Not yet disclosed</p><p style="font-size:22px;margin-top:8px">SAMPLE · SAMPLE · SAMPLE · SAMPLE</p></div>
</div>""")

# F10 Carousel page (cover and inner pages share this; publish as PDF carousel)
page('F10-carousel-page', 't-paper', """
.pg{position:absolute;top:56px;right:64px;font-size:20px;font-weight:700;color:var(--mute);letter-spacing:2px}
.wrap{padding-top:90px}
.step{font-size:26px;font-weight:800;color:var(--kick);letter-spacing:3px}
.body{font-size:30px;line-height:1.5;margin-top:34px;max-width:920px}
.body b{color:var(--a3)}
.swipe{position:absolute;right:64px;bottom:150px;font-size:24px;font-weight:700;color:var(--a3)}
""", """<p class="pg">1 / 6</p>
<div class="wrap">
<p class="step">SAMPLE SECTION</p>
<h1 style="font-size:84px">SAMPLE big<br><em>cover claim.</em></h1>
<p class="body">SAMPLE one paragraph with one sourced number <span class="code">V</span> and <b>one idea</b> per page.</p>
</div>
<p class="swipe">Swipe →</p>""")
print('built')
