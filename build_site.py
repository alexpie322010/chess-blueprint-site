"""Builds site/index.html for The Chess Blueprint landing page.
Reuses the board renderer from build_blueprint.py so diagrams match the PDF."""
import os
import build_blueprint as bb

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "site", "index.html")

PUZZLE = "Ne4 Kg1 Pf2 Pg2 Ph2 kg8 qd5 pf7 pg6 ph7"
puzzle_q = bb.board(PUZZLE, s=40)
puzzle_a = bb.board(PUZZLE, s=40, arrows=[("e4", "f6", bb.GREEN), ("f6", "g8", bb.RED), ("f6", "d5", bb.RED)],
                    hl={"f6": "rgba(42,157,111,.45)", "g8": "rgba(209,73,91,.45)", "d5": "rgba(209,73,91,.45)"})

SHEETS_I = ["The Battlefield", "King, Queen &amp; Rook", "Bishop, Knight &amp; Pawn", "Special Rules", "Material &amp; Hanging Pieces",
            "The Opening Blueprint", "The Tactics Toolkit", "Checkmate Patterns", "The Thinking Routine"]
SHEETS_II = ["Blunder-Proofing", "Tactics II: Defenders", "Tactics III: Forcing Ideas", "Calculation", "Pawn Structure &amp; Plans",
             "Piece Activity", "Your Opening Repertoire", "King &amp; Pawn Endgames", "Rook Endgames &amp; Converting", "The Path to 1000"]
toc_i = "".join(f"<li><span>{i+2:02d}</span>{t}</li>" for i, t in enumerate(SHEETS_I))
toc_ii = "".join(f"<li><span>{i+11}</span>{t}</li>" for i, t in enumerate(SHEETS_II))

OUTCOMES = [("k", "See every threat before you move", "A four-step routine you run on every move, so nothing catches you by surprise.", "SHEETS 06 &middot; 10 &middot; 11"),
            ("p", "Stop hanging pieces", "Simple counting rules that tell you instantly whether a capture is safe.", "SHEETS 06 &middot; 11"),
            ("n", "Win material with tactics", "Forks, pins, skewers, discovered attacks, deflection, overloading and more.", "SHEETS 08 &middot; 12 &middot; 13"),
            ("b", "Calculate two moves deep", "A step-by-step method for checking forcing moves before you play them.", "SHEET 14"),
            ("r", "Always know the plan", "Read the pawn structure, find outposts and open files, and improve your worst piece.", "SHEETS 15&ndash;17"),
            ("q", "Win the endgames you used to draw", "The opposition, the rule of the square, rook endgames and converting a win.", "SHEETS 18&ndash;19")]
outcomes = "".join(f'<li><i>{bb.GLYPH[g]}</i><div><b>{t}</b><p>{d}</p><small>{r}</small></div></li>' for g, t, d, r in OUTCOMES)
stack = "".join(f'<img class="s s{k}" src="assets/locked{k}.jpg" alt="" width="360" height="466" loading="lazy">' for k in range(1, 6))

TEMPLATE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>The Chess Blueprint: Get to 1000 ELO | $9.99 PDF Guide</title>
<meta name="description" content="The step-by-step visual chess guide that takes you from your first move to 1000 ELO. 20 sheets, 62 diagrams, one clear plan. Instant PDF download, $9.99.">
<meta property="og:title" content="The Chess Blueprint: Get to 1000 ELO">
<meta property="og:description" content="20 visual sheets. 62 diagrams. One clear plan from your first move to 1000 ELO. Instant PDF, $9.99.">
<meta property="og:image" content="assets/og.jpg">
<meta property="og:type" content="product">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#0b2545">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='12' fill='%230b2545'/%3E%3Ctext x='32' y='48' font-size='44' text-anchor='middle' fill='white'%3E%E2%99%9E%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://storefront-api.fourthwall.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Serif+Display:ital@0;1&family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Symbols+2&text=%E2%99%94%E2%99%95%E2%99%96%E2%99%97%E2%99%98%E2%99%99%E2%99%9A%E2%99%9B%E2%99%9C%E2%99%9D%E2%99%9E%E2%99%9F&display=block" rel="stylesheet">
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"Product","name":"The Chess Blueprint","description":"A 21-page visual PDF guide: 20 sheets and 62 diagrams taking you from your first move to 1000 ELO.","image":"assets/cover.jpg","brand":{"@type":"Brand","name":"The Chess Blueprint"},"offers":{"@type":"Offer","price":"9.99","priceCurrency":"USD","availability":"https://schema.org/InStock"}}
</script>
<style>
:root{--navy:#0b2545;--navy-2:#0e3160;--deep:#061631;--cyan:#3fa7d6;--ice:#cfe9ff;--amber:#e39b2d;--amber-d:#b8731a;--paper:#f8f5ee;--ink:#1d2a3c;--muted:#4f5f75;--line:rgba(11,37,69,.18);--red:#d1495b;--green:#2a9d6f;
--mono:'JetBrains Mono',ui-monospace,monospace;--serif:'DM Serif Display',Georgia,serif;--sans:'Inter',system-ui,-apple-system,sans-serif;--chess:'Noto Sans Symbols 2','Segoe UI Symbol','Apple Symbols',sans-serif}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font-family:var(--sans);color:var(--ink);background:var(--paper);-webkit-font-smoothing:antialiased;line-height:1.55}
img{max-width:100%;height:auto;display:block}
a{color:inherit}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
.paper-grid{background-color:var(--paper);background-image:linear-gradient(rgba(63,140,200,.07) 1px,transparent 1px),linear-gradient(90deg,rgba(63,140,200,.07) 1px,transparent 1px),linear-gradient(rgba(63,140,200,.035) 1px,transparent 1px),linear-gradient(90deg,rgba(63,140,200,.035) 1px,transparent 1px);background-size:80px 80px,80px 80px,16px 16px,16px 16px}
.bp{color:#fff;background:radial-gradient(ellipse at 60% 30%,#17467d 0%,#0e3160 45%,#061631 100%);position:relative;overflow:hidden}
.bp::before{content:'';position:absolute;inset:0;background-image:linear-gradient(rgba(191,227,255,.13) 1px,transparent 1px),linear-gradient(90deg,rgba(191,227,255,.13) 1px,transparent 1px),linear-gradient(rgba(191,227,255,.06) 1px,transparent 1px),linear-gradient(90deg,rgba(191,227,255,.06) 1px,transparent 1px);background-size:80px 80px,80px 80px,16px 16px,16px 16px;pointer-events:none}
.bp>*{position:relative}
.eyebrow{font:700 12px var(--mono);letter-spacing:.24em;text-transform:uppercase;color:var(--cyan)}
.bp .eyebrow{color:#9fdcff}
h1,h2,h3{font-family:var(--serif);font-weight:400;margin:0;letter-spacing:-.01em}
h2{font-size:clamp(30px,4.4vw,46px);line-height:1.08;color:var(--navy)}
.bp h2{color:#fff}
.lead{font-size:clamp(16px,1.6vw,19px);color:var(--muted)}
section{padding:88px 0}
.sec-head{max-width:720px;margin-bottom:44px}
.sec-head .eyebrow{display:block;margin-bottom:12px}
.sec-head p{margin:14px 0 0}

/* buttons */
.btn{appearance:none;border:0;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;gap:12px;font:800 17px/1 var(--sans);letter-spacing:.01em;padding:20px 30px;border-radius:6px;background:var(--amber);color:#1a1104;box-shadow:0 2px 0 #9c6113,0 10px 30px rgba(227,155,45,.35);transition:transform .15s ease,box-shadow .15s ease,background .15s;text-decoration:none;white-space:nowrap}
.btn:hover{background:#f0a93a;transform:translateY(-2px);box-shadow:0 4px 0 #9c6113,0 16px 34px rgba(227,155,45,.45)}
.btn:active{transform:translateY(1px);box-shadow:0 1px 0 #9c6113,0 6px 16px rgba(227,155,45,.3)}
.btn .price{font:700 15px var(--mono);padding-left:12px;border-left:1.5px solid rgba(26,17,4,.35)}
.btn[aria-busy=true]{opacity:.85;pointer-events:none}
.btn[aria-busy=true] .lbl::after{content:'';display:inline-block;width:14px;height:14px;margin-left:10px;border:2px solid currentColor;border-right-color:transparent;border-radius:50%;animation:spin .7s linear infinite;vertical-align:-2px}
@keyframes spin{to{transform:rotate(360deg)}}
.btn.sm{padding:12px 18px;font-size:14px;box-shadow:0 2px 0 #9c6113}
.micro{font:500 12.5px var(--mono);letter-spacing:.04em;color:var(--muted);margin-top:14px;display:flex;flex-wrap:wrap;gap:6px 16px}
.bp .micro{color:#bcd9f2}
.micro span::before{content:'\2713';color:var(--green);margin-right:6px;font-weight:700}
.bp .micro span::before{color:#5fe0a8}

/* nav */
.nav{position:absolute;top:0;left:0;right:0;z-index:5}
.nav .wrap{display:flex;align-items:center;justify-content:space-between;height:72px}
.logo{display:flex;align-items:center;gap:10px;font:400 21px var(--serif);color:#fff;text-decoration:none;white-space:nowrap}
.logo i{font:normal 26px/1 var(--chess);color:#fff}
.nav .btn.sm{background:transparent;color:#fff;box-shadow:none;border:1.5px solid rgba(207,233,255,.6)}
.nav .btn.sm:hover{background:rgba(255,255,255,.08);transform:none}

/* hero */
.hero{padding:128px 0 92px}
.hero .wrap{display:grid;grid-template-columns:1.05fr .95fr;gap:48px;align-items:center}
.hero h1{font-size:clamp(44px,6.4vw,78px);line-height:.98;margin:18px 0 22px}
.hero h1 em{font-style:italic;color:#9fdcff}
.hero .lead{color:#cfe3f3;max-width:540px;margin:0 0 30px}
.hero-stats{display:flex;gap:28px;margin-top:34px;padding-top:24px;border-top:1px solid rgba(207,233,255,.22)}
.hero-stats div{font:400 32px/1 var(--serif)}
.hero-stats small{display:block;font:600 10.5px var(--mono);letter-spacing:.16em;color:#9fc6e6;margin-top:7px;text-transform:uppercase}
.mock{position:relative;perspective:1600px;display:flex;justify-content:center}
.mock .back{position:absolute;width:62%;top:6%;right:2%;transform:rotate(7deg);box-shadow:0 20px 50px rgba(0,0,0,.45);border-radius:3px;opacity:.95}
.mock .front{width:74%;transform:rotateY(-14deg) rotateX(4deg) translateX(-6%);transform-origin:left center;box-shadow:-2px 0 0 rgba(255,255,255,.18) inset,22px 30px 60px rgba(0,0,0,.55),0 0 0 1px rgba(207,233,255,.25);border-radius:2px 6px 6px 2px;position:relative;z-index:2}
.mock::after{content:'';position:absolute;bottom:-28px;left:12%;right:12%;height:40px;background:radial-gradient(ellipse,rgba(0,0,0,.5),transparent 70%);filter:blur(6px)}
.badge{position:absolute;z-index:3;left:-1%;bottom:8%;width:118px;height:118px;border-radius:50%;background:var(--amber);color:#061631;display:flex;flex-direction:column;align-items:center;justify-content:center;transform:rotate(-12deg);box-shadow:0 10px 30px rgba(0,0,0,.35);text-align:center}
.badge::before{content:'';position:absolute;inset:7px;border:1.4px solid #061631;border-radius:50%}
.badge b{font:800 30px/1 var(--sans)}
.badge small{font:700 10px var(--mono);letter-spacing:.12em;margin-top:4px}

/* problem */
.pain{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
.card{background:rgba(255,255,255,.72);border:1px solid var(--line);padding:24px 24px 20px;position:relative}
.card h3{font-size:23px;color:var(--navy);margin:8px 0 8px}
.card p{margin:0;color:var(--muted);font-size:15.5px}
.card .n{font:700 11px var(--mono);letter-spacing:.18em;color:var(--red)}
.turn{margin-top:30px;background:var(--navy);color:#fff;padding:30px 34px;display:grid;grid-template-columns:auto 1fr;gap:24px;align-items:center}
.turn i{font:normal 64px/1 var(--chess);color:transparent;-webkit-text-stroke:1.5px #fff}
.turn p{margin:0;font:400 clamp(21px,2.4vw,28px)/1.3 var(--serif)}
.turn p b{color:var(--amber);font-weight:400}

/* route */
.route{display:grid;grid-template-columns:repeat(5,1fr);position:relative;margin-top:10px}
.route::before{content:'';position:absolute;top:31px;left:10%;right:10%;height:3px;background:linear-gradient(90deg,var(--navy),var(--cyan) 70%,var(--amber))}
.stop{text-align:center;padding:0 8px;position:relative}
.stop .dot{width:64px;height:64px;border-radius:50%;margin:0 auto 16px;background:var(--navy);border:5px solid var(--paper);box-shadow:0 0 0 2px var(--navy);color:#fff;font:800 15px/54px var(--sans)}
.stop:last-child .dot{background:var(--amber);box-shadow:0 0 0 2px var(--amber);color:#1a1104}
.stop b{display:block;font:700 12px var(--mono);letter-spacing:.12em;color:var(--navy);text-transform:uppercase}
.stop p{margin:6px 0 0;font-size:14.5px;color:var(--muted)}
.stop small{display:block;margin-top:8px;font:600 11px var(--mono);color:var(--amber-d);letter-spacing:.06em}

/* results + locked stack */
#inside{overflow:hidden}
.vault-grid{display:grid;grid-template-columns:.9fr 1.1fr;gap:56px;align-items:center}
.vault{position:relative;display:block;text-decoration:none;max-width:440px;width:100%;margin:0 auto}
.stack{position:relative;height:460px}
.stack img{position:absolute;left:50%;bottom:24px;width:58%;margin-left:-29%;transform-origin:50% 100%;border:1px solid var(--line);box-shadow:0 14px 30px rgba(11,37,69,.22);transition:transform .35s ease}
.s1{transform:rotate(-18deg) translateX(-26px)}.s2{transform:rotate(-9deg) translateX(-12px)}.s3{transform:rotate(0deg)}.s4{transform:rotate(9deg) translateX(12px)}.s5{transform:rotate(18deg) translateX(26px)}
.vault:hover .s1{transform:rotate(-22deg) translateX(-40px)}.vault:hover .s2{transform:rotate(-11deg) translateX(-20px)}.vault:hover .s4{transform:rotate(11deg) translateX(20px)}.vault:hover .s5{transform:rotate(22deg) translateX(40px)}
.lock{position:absolute;left:50%;top:46%;transform:translate(-50%,-50%);z-index:6;background:var(--navy);color:#fff;padding:18px 24px 16px;text-align:center;border-top:4px solid var(--amber);box-shadow:0 20px 40px rgba(6,22,49,.4);white-space:nowrap}
.lock svg{display:block;margin:0 auto 8px;color:var(--amber)}
.lock b{display:block;font:400 21px var(--serif)}
.lock small{display:block;margin-top:4px;font:600 11px var(--mono);letter-spacing:.08em;color:#9fc6e6;text-transform:uppercase}
.outcomes{list-style:none;margin:0;padding:0;display:grid;gap:12px}
.outcomes li{display:grid;grid-template-columns:48px 1fr;gap:16px;align-items:start;background:rgba(255,255,255,.72);border:1px solid var(--line);padding:16px 18px 14px}
.outcomes i{width:48px;height:48px;background:var(--navy);color:#fff;font:normal 30px/48px var(--chess);text-align:center;font-style:normal}
.outcomes b{display:block;font:400 21px/1.15 var(--serif);color:var(--navy)}
.outcomes p{margin:4px 0 6px;color:var(--muted);font-size:15px}
.outcomes small{font:700 11px var(--mono);letter-spacing:.1em;color:var(--amber-d)}

/* puzzle */
.puzzle{display:grid;grid-template-columns:auto 1fr;gap:56px;align-items:center}
.board-frame{background:#fff;padding:18px 18px 10px;border:1px solid rgba(207,233,255,.3);box-shadow:0 30px 60px rgba(0,0,0,.4)}
.board-frame svg{display:block;max-width:100%;height:auto}
.bd .co{font:600 9px var(--mono);fill:#5b7697;text-anchor:middle}
.bd .pw{font-family:var(--chess);text-anchor:middle;fill:#fff;stroke:#142033;paint-order:stroke;stroke-linejoin:round}
.bd .pb{font-family:var(--chess);text-anchor:middle;fill:#141c29}
.opts{display:flex;flex-wrap:wrap;gap:12px;margin:26px 0 18px}
.opt{appearance:none;cursor:pointer;font:700 18px var(--mono);padding:14px 22px;background:transparent;color:#fff;border:1.5px solid rgba(207,233,255,.55);border-radius:6px;transition:background .15s,border-color .15s}
.opt:hover{background:rgba(255,255,255,.08);border-color:#fff}
.opt.wrong{border-color:var(--red);color:#ffb3bd;text-decoration:line-through}
.opt.right{background:var(--green);border-color:var(--green)}
.feedback{min-height:84px;font-size:16px;color:#cfe3f3;max-width:520px}
.feedback b{color:#fff}
.feedback .ok{color:#5fe0a8;font:700 12px var(--mono);letter-spacing:.16em;display:block;margin-bottom:6px}
.feedback .no{color:#ff8b9b;font:700 12px var(--mono);letter-spacing:.16em;display:block;margin-bottom:6px}
.after{display:none;margin-top:8px}
.after.show{display:block;animation:rise .4s ease}
@keyframes rise{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:none}}

/* inside */
.inside{display:grid;grid-template-columns:1fr 1fr;gap:22px}
.part{background:rgba(255,255,255,.75);border:1.3px solid var(--navy)}
.part-h{background:var(--navy);color:#fff;padding:14px 20px;display:flex;justify-content:space-between;align-items:baseline}
.part-h b{font:700 12px var(--mono);letter-spacing:.16em}
.part-h i{font:600 11px var(--mono);font-style:normal;color:var(--amber);letter-spacing:.1em}
.part ul{list-style:none;margin:0;padding:6px 20px 10px}
.part li{display:flex;gap:14px;padding:9px 0;border-bottom:1px dashed var(--line);font-weight:600;color:var(--navy);font-size:15.5px}
.part li:last-child{border-bottom:0}
.part li span{font:700 13px var(--mono);color:var(--amber-d);width:22px}
.feat{display:grid;grid-template-columns:repeat(4,1fr);gap:16px;margin-top:22px}
.feat div{border-top:3px solid var(--navy);background:rgba(255,255,255,.72);border-left:1px solid var(--line);border-right:1px solid var(--line);border-bottom:1px solid var(--line);padding:18px 18px 14px}
.feat b{display:block;font:400 21px var(--serif);color:var(--navy)}
.feat p{margin:6px 0 0;font-size:14.5px;color:var(--muted)}

/* fit */
.fit{display:grid;grid-template-columns:1fr 1fr;gap:22px}
.fit ul{list-style:none;margin:0;padding:0}
.fit li{padding:11px 0 11px 34px;position:relative;border-bottom:1px dashed var(--line);font-size:16px}
.fit li::before{position:absolute;left:4px;top:9px;font-weight:800;font-size:18px}
.yes li::before{content:'\2713';color:var(--green)}
.no-list li::before{content:'\2715';color:var(--red)}
.fit h3{font-size:26px;color:var(--navy);margin-bottom:8px}

/* offer */
.offer{display:grid;grid-template-columns:.9fr 1.1fr;gap:56px;align-items:center}
.offer-img{position:relative;max-width:400px;justify-self:center}
.offer-img img{box-shadow:0 30px 70px rgba(0,0,0,.5),0 0 0 1px rgba(207,233,255,.2)}
.price-card{background:#fff;color:var(--ink);padding:36px 36px 30px;border-top:6px solid var(--amber);box-shadow:0 30px 70px rgba(0,0,0,.4)}
.price-card .eyebrow{color:var(--amber-d)}
.price-row{display:flex;align-items:flex-end;gap:14px;margin:12px 0 4px}
.price-row b{font:400 72px/0.9 var(--serif);color:var(--navy)}
.price-row span{font:600 13px var(--mono);color:var(--muted);letter-spacing:.06em;padding-bottom:8px}
.incl{list-style:none;margin:20px 0 26px;padding:0}
.incl li{padding:9px 0 9px 30px;position:relative;border-bottom:1px solid #eef1f5;font-size:15.5px}
.incl li::before{content:'\2713';position:absolute;left:2px;top:8px;color:var(--green);font-weight:800}
.price-card .btn{width:100%}
.secure{display:flex;align-items:center;justify-content:center;gap:8px;margin-top:14px;font:600 12px var(--mono);color:var(--muted);letter-spacing:.04em}

/* faq */
.faq{max-width:820px}
.faq details{border-bottom:1px solid var(--line);padding:4px 0}
.faq summary{cursor:pointer;list-style:none;padding:18px 40px 18px 0;font:600 18px var(--sans);color:var(--navy);position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:'+';position:absolute;right:6px;top:12px;font:400 30px var(--sans);color:var(--amber-d);transition:transform .2s}
.faq details[open] summary::after{transform:rotate(45deg)}
.faq details p{margin:0 0 18px;color:var(--muted);font-size:16px;max-width:720px}

/* final */
.final{text-align:center;padding:96px 0}
.final h2{font-size:clamp(34px,5vw,58px);max-width:820px;margin:0 auto 18px}
.final .lead{color:#cfe3f3;max-width:600px;margin:0 auto 32px}
.final .micro{justify-content:center}
footer{background:var(--deep);color:#8fb3d6;padding:28px 0;font:500 12px var(--mono);letter-spacing:.06em}
footer .wrap{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap}

/* sticky bar */
.sticky{position:fixed;left:0;right:0;bottom:0;z-index:20;background:rgba(6,22,49,.96);backdrop-filter:blur(8px);border-top:1px solid rgba(207,233,255,.18);transform:translateY(110%);transition:transform .3s ease}
.sticky.show{transform:none}
.sticky .wrap{display:flex;align-items:center;justify-content:space-between;gap:14px;height:72px}
.sticky .t{color:#fff;display:flex;align-items:center;gap:14px;min-width:0}
.sticky img{width:36px;box-shadow:0 4px 10px rgba(0,0,0,.4)}
.sticky .t b{font:400 18px var(--serif);display:block;white-space:nowrap}
.sticky .t small{font:600 11px var(--mono);color:#9fc6e6;letter-spacing:.08em}
.toast{position:fixed;left:50%;bottom:90px;transform:translateX(-50%);background:#fff;color:var(--ink);padding:14px 20px;border-left:4px solid var(--red);box-shadow:0 10px 30px rgba(0,0,0,.25);font-size:14px;z-index:30;max-width:90vw;display:none}

@media (max-width:900px){
  section{padding:68px 0}
  .hero{padding:104px 0 64px}
  .hero .wrap{grid-template-columns:1fr;gap:40px}
  .mock{max-width:420px;margin:0 auto;width:100%}
  .pain,.feat{grid-template-columns:1fr 1fr}
  .vault-grid{grid-template-columns:1fr;gap:28px}
  .stack{height:380px}
  .puzzle{grid-template-columns:1fr;gap:32px}
  .board-frame{max-width:420px;margin:0 auto}
  .inside,.fit,.offer{grid-template-columns:1fr}
  .offer-img{max-width:280px}
  .route{grid-template-columns:1fr;gap:18px}
  .route::before{top:10px;bottom:10px;left:31px;right:auto;width:3px;height:auto;background:linear-gradient(180deg,var(--navy),var(--cyan) 70%,var(--amber))}
  .stop{display:grid;grid-template-columns:64px 1fr;gap:0 18px;text-align:left;align-items:center}
  .stop .dot{margin:0;grid-row:span 3}
}
@media (max-width:560px){
  .wrap{padding:0 16px}
  .hero h1{font-size:42px}
  .logo{font-size:17px;gap:8px}
  .logo i{font-size:22px}
  .hero .eyebrow{font-size:10.5px;letter-spacing:.14em}
  .hero{padding-top:92px}
  .btn{width:100%;padding:19px 20px;font-size:16px}
  .nav .btn.sm{width:auto}
  .hero-stats{gap:18px}
  .hero-stats div{font-size:26px}
  .pain,.feat{grid-template-columns:1fr}
  .stack{height:320px}
  .outcomes li{grid-template-columns:40px 1fr;gap:12px;padding:14px}
  .outcomes i{width:40px;height:40px;font-size:25px;line-height:40px}
  .turn{grid-template-columns:1fr;padding:24px}
  .turn i{font-size:48px}
  .price-card{padding:28px 22px 24px}
  .sticky .btn{width:auto;padding:13px 16px;font-size:14px}
  .sticky .t small{display:none}
  .badge{width:92px;height:92px}
  .badge b{font-size:23px}
}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
</style>
</head>
<body>

<header class="nav">
  <div class="wrap">
    <a class="logo" href="#top"><i>&#9822;</i>The Chess Blueprint</a>
    <button class="btn sm buy" data-loc="nav"><span class="lbl">Get it &middot; $9.99</span></button>
  </div>
</header>

<section class="hero bp" id="top">
  <div class="wrap">
    <div>
      <span class="eyebrow">The complete system &middot; Zero to 1000 ELO</span>
      <h1>Get to 1000 ELO.<br><em>Follow the blueprint.</em></h1>
      <p class="lead">A step-by-step visual guide for players who keep losing games they should win. 20 sheets that take you from your first move to winning endgames. No 400-page books. No guesswork. Just the plan.</p>
      <button class="btn buy" id="hero-cta" data-loc="hero"><span class="lbl">Get the Blueprint</span><span class="price">$9.99</span></button>
      <div class="micro"><span>Instant PDF download</span><span>One-time payment</span><span>Secure checkout</span></div>
      <div class="hero-stats">
        <div>20<small>Sheets</small></div>
        <div>62<small>Diagrams</small></div>
        <div>0&rarr;1000<small>ELO roadmap</small></div>
      </div>
    </div>
    <div class="mock">
      <img class="back" src="assets/locked2.jpg" alt="" width="360" height="466">
      <img class="front" src="assets/cover.jpg" alt="The Chess Blueprint cover" width="1224" height="1584" fetchpriority="high">
      <div class="badge"><b>$9.99</b><small>PDF GUIDE</small></div>
    </div>
  </div>
</section>

<section class="paper-grid">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">Sound familiar?</span>
      <h2>You know how the pieces move. So why do you keep losing?</h2>
    </div>
    <div class="pain">
      <div class="card"><span class="n">PROBLEM 01</span><h3>Pieces just vanish</h3><p>You're winning, you make a normal-looking move, and your queen is gone. You never saw the attack coming.</p></div>
      <div class="card"><span class="n">PROBLEM 02</span><h3>No idea what to do</h3><p>The opening's over and you're just shuffling pieces, waiting for your opponent to make a mistake first.</p></div>
      <div class="card"><span class="n">PROBLEM 03</span><h3>Wins slip away</h3><p>You get a winning position, then stalemate them, or let them back into the game in the endgame.</p></div>
    </div>
    <div class="turn">
      <i>&#9822;</i>
      <p>Below 1000, games aren't won by brilliance. They're won by the player who makes <b>fewer simple mistakes</b>. That's a skill, and it can be learned step by step.</p>
    </div>
  </div>
</section>

<section class="paper-grid" style="padding-top:20px">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">The route</span>
      <h2>Five milestones from your first game to 1000.</h2>
      <p class="lead">Every sheet builds on the last, like floors of a building. Master them in order and you always know exactly what to learn next.</p>
    </div>
    <div class="route">
      <div class="stop"><div class="dot">100</div><b>Learn the rules</b><p>Every piece, check, mate and the draws that catch beginners out.</p><small>SHEETS 02&ndash;05</small></div>
      <div class="stop"><div class="dot">250</div><b>Stop blundering</b><p>Piece values, counting, and never leaving a piece hanging again.</p><small>SHEETS 06 &middot; 11</small></div>
      <div class="stop"><div class="dot">400</div><b>Spot tactics</b><p>Forks, pins, skewers, discovered attacks and the classic mates.</p><small>SHEETS 07&ndash;10 &middot; 12&ndash;13</small></div>
      <div class="stop"><div class="dot">700</div><b>Calculate &amp; plan</b><p>Candidate moves, pawn structure, active pieces, a real repertoire.</p><small>SHEETS 14&ndash;17</small></div>
      <div class="stop"><div class="dot">1000</div><b>Convert wins</b><p>Endgame technique so winning positions become won games.</p><small>SHEETS 18&ndash;20</small></div>
    </div>
  </div>
</section>

<section class="paper-grid" id="inside" style="padding-top:20px">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">The results</span>
      <h2>What you'll be able to do.</h2>
      <p class="lead">Each sheet teaches one skill with real diagrams, arrows and plain-English explanations, plus a drill to make it stick. Here's what you walk away with.</p>
    </div>
    <div class="vault-grid">
      <a class="vault" href="#buy" aria-label="Get the full blueprint">
        <div class="stack">{{STACK}}</div>
        <div class="lock"><svg width="22" height="26" viewBox="0 0 13 15" aria-hidden="true"><path d="M2.5 6V4.5a4 4 0 0 1 8 0V6M1 6h11v8H1z" fill="none" stroke="currentColor" stroke-width="1.4"/></svg><b>20 sheets &middot; 62 diagrams</b><small>Unlocked instantly after checkout</small></div>
      </a>
      <ul class="outcomes">{{OUTCOMES}}</ul>
    </div>
  </div>
</section>

<section class="bp" id="puzzle">
  <div class="wrap puzzle">
    <div class="board-frame" id="board">{{PUZZLE_Q}}</div>
    <div>
      <span class="eyebrow">Try a puzzle from the book</span>
      <h2 style="margin-top:12px">White to move. Win the black queen.</h2>
      <p class="lead" style="color:#cfe3f3;margin-top:14px">This is one of the checkpoint puzzles from Sheet 10. Pick a move:</p>
      <div class="opts">
        <button class="opt" data-move="nd6">Nd6</button>
        <button class="opt" data-move="nf6">Nf6+</button>
        <button class="opt" data-move="ng5">Ng5</button>
      </div>
      <div class="feedback" id="fb" aria-live="polite">Look for a move that attacks two things at once.</div>
      <div class="after" id="after">
        <button class="btn buy" data-loc="puzzle"><span class="lbl">Get all 20 sheets</span><span class="price">$9.99</span></button>
      </div>
    </div>
  </div>
</section>

<section class="paper-grid">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">What's inside</span>
      <h2>Two parts. Twenty sheets. One clear path.</h2>
    </div>
    <div class="inside">
      <div class="part"><div class="part-h"><b>PART I &middot; FOUNDATIONS</b><i>100&ndash;400 ELO</i></div><ul><li><span>01</span>Before You Make a Move</li>{{TOC_I}}</ul></div>
      <div class="part"><div class="part-h"><b>PART II &middot; CLIMBING TO 1000</b><i>400&ndash;1000 ELO</i></div><ul>{{TOC_II}}</ul></div>
    </div>
    <div class="feat">
      <div><b>62 diagrams</b><p>Every concept shown on a real board, with arrows and highlights.</p></div>
      <div><b>Drills &amp; quizzes</b><p>Practice tasks on most sheets, with answers printed upside down.</p></div>
      <div><b>Training plan</b><p>A weekly schedule and a 60-day mission checklist.</p></div>
      <div><b>Final exam</b><p>Checkpoint puzzles at 400 and 1000 to prove your progress.</p></div>
    </div>
  </div>
</section>

<section class="paper-grid" style="padding-top:20px">
  <div class="wrap">
    <div class="sec-head">
      <span class="eyebrow">Is this for you?</span>
      <h2>Built for one kind of player.</h2>
    </div>
    <div class="fit">
      <div class="card yes"><h3>Perfect if you&hellip;</h3><ul>
        <li>Are brand new, or rated anywhere below 1000</li>
        <li>Play online and keep losing pieces to tricks</li>
        <li>Want a clear plan instead of random YouTube videos</li>
        <li>Prefer short, visual lessons you can finish in one sitting</li>
      </ul></div>
      <div class="card no-list"><h3>Not for you if you&hellip;</h3><ul>
        <li>Are already rated well above 1000</li>
        <li>Want deep opening theory and long variations</li>
        <li>Want to get better without playing any games</li>
        <li>Are looking for a 500-page reference book</li>
      </ul></div>
    </div>
  </div>
</section>

<section class="bp" id="buy">
  <div class="wrap offer">
    <div class="offer-img"><img src="assets/cover.jpg" alt="The Chess Blueprint cover" loading="lazy" width="1224" height="1584"></div>
    <div class="price-card">
      <span class="eyebrow">The Chess Blueprint &middot; PDF</span>
      <div class="price-row"><b>$9.99</b><span>ONE-TIME<br>NO SUBSCRIPTION</span></div>
      <p style="margin:6px 0 0;color:var(--muted)">Less than the cost of a single chess lesson.</p>
      <ul class="incl">
        <li><b>21-page visual guide</b>: 20 sheets in 2 parts</li>
        <li><b>62 diagrams</b> with arrows and highlights</li>
        <li><b>Drills, quizzes &amp; two checkpoint exams</b></li>
        <li><b>Weekly training plan</b> and a 60-day mission</li>
        <li><b>Instant download</b>: read on phone, tablet or print it</li>
      </ul>
      <button class="btn buy" data-loc="offer"><span class="lbl">Get the Blueprint now</span><span class="price">$9.99</span></button>
      <div class="secure"><svg width="13" height="15" viewBox="0 0 13 15" aria-hidden="true"><path d="M2.5 6V4.5a4 4 0 0 1 8 0V6M1 6h11v8H1z" fill="none" stroke="currentColor" stroke-width="1.6"/></svg>Secure checkout powered by Fourthwall</div>
    </div>
  </div>
</section>

<section class="paper-grid">
  <div class="wrap">
    <div class="sec-head"><span class="eyebrow">Questions</span><h2>Frequently asked.</h2></div>
    <div class="faq">
      <details open><summary>How do I get the guide?</summary><p>Checkout is handled securely by Fourthwall. As soon as your payment goes through you get access to the PDF download, so you can start reading in under a minute.</p></details>
      <details><summary>I've never played chess. Is this too advanced?</summary><p>No. Part I starts from zero: how to set up the board and how every piece moves. Part II only begins once you've got the foundations, with a checkpoint to tell you when you're ready.</p></details>
      <details><summary>Does it work for chess.com and Lichess ratings?</summary><p>Yes. The skills are the same on every site. Rating numbers differ between platforms (Lichess ratings usually run higher), but the ideas that win games below 1000 are identical.</p></details>
      <details><summary>Will it guarantee I reach 1000?</summary><p>No book can play your games for you. What the blueprint gives you is the exact list of skills that decide games below 1000, in the right order, with drills and a training plan. Follow it and play regularly, and you'll know exactly what to work on next.</p></details>
      <details><summary>Can I read it on my phone?</summary><p>Yes. It's a standard PDF that works on any phone, tablet or computer. It also prints well, and many players like to keep the sheets next to the board.</p></details>
      <details><summary>Is it a subscription?</summary><p>No. You pay $9.99 once and the PDF is yours to keep.</p></details>
    </div>
  </div>
</section>

<section class="final bp">
  <div class="wrap">
    <span class="eyebrow">Your next game starts now</span>
    <h2 style="margin-top:14px">Stop guessing. Start following the blueprint.</h2>
    <p class="lead">20 sheets. 62 diagrams. One clear path from your first move to 1000 ELO.</p>
    <button class="btn buy" data-loc="final"><span class="lbl">Get the Blueprint</span><span class="price">$9.99</span></button>
    <div class="micro"><span>Instant PDF download</span><span>One-time payment</span><span>Secure checkout</span></div>
  </div>
</section>

<footer><div class="wrap"><span>&copy; <span id="yr"></span> The Chess Blueprint</span><span>Checkout &amp; delivery by Fourthwall</span></div></footer>

<div class="sticky" id="sticky" aria-hidden="true">
  <div class="wrap">
    <div class="t"><img src="assets/cover.jpg" alt="" width="36" height="47"><div><b>The Chess Blueprint</b><small>INSTANT PDF &middot; 0&rarr;1000 ELO</small></div></div>
    <button class="btn sm buy" data-loc="sticky" tabindex="-1"><span class="lbl">Get it &middot; $9.99</span></button>
  </div>
</div>

<div class="toast" id="toast" role="status"></div>
<template id="puzzle-a">{{PUZZLE_A}}</template>

<script src="config.js"></script>
<script>
(function () {
  "use strict";
  var C = window.CHESS_BLUEPRINT || {};
  var API = "https://storefront-api.fourthwall.com/v1";
  var PASS = ["utm_source", "utm_medium", "utm_campaign", "utm_term", "utm_content", "gclid", "fbclid", "_ga", "_fbp", "_fbc"];

  function shopBase() {
    var d = String(C.shopDomain || "").trim().replace(/^https?:\/\//, "").replace(/\/+$/, "");
    return d ? "https://" + d : "";
  }
  function baseParams() {
    var src = new URLSearchParams(location.search), out = new URLSearchParams();
    PASS.forEach(function (k) { if (src.get(k)) out.set(k, src.get(k)); });
    if (C.coupon) out.set("coupon", C.coupon);
    out.set("currency", C.currency || "USD");
    return out;
  }
  function withTimeout(promise, ms) {
    return Promise.race([promise, new Promise(function (_, rej) { setTimeout(function () { rej(new Error("timeout")); }, ms); })]);
  }
  function tokenQs() { return "storefront_token=" + encodeURIComponent(C.storefrontToken); }

  function resolveVariant() {
    if (C.variantId) return Promise.resolve(C.variantId);
    if (!(C.storefrontToken && C.productSlug)) return Promise.resolve("");
    return withTimeout(fetch(API + "/products/" + encodeURIComponent(C.productSlug) + "?" + tokenQs()), 5000)
      .then(function (r) { if (!r.ok) throw new Error("product " + r.status); return r.json(); })
      .then(function (p) {
        var v = (p.variants && p.variants[0]) || (p.offers && p.offers[0] && p.offers[0].variants && p.offers[0].variants[0]);
        return v ? v.id : "";
      }).catch(function (e) { console.warn("[checkout] variant lookup failed", e); return ""; });
  }

  function createCart(variant) {
    var url = API + "/carts?" + tokenQs() + "&currency=" + encodeURIComponent(C.currency || "USD");
    return withTimeout(fetch(url, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ items: [{ variantId: variant, quantity: 1 }] })
    }), 6000).then(function (r) { if (!r.ok) throw new Error("cart " + r.status); return r.json(); })
      .then(function (cart) { var id = cart.id || cart.cart_id; if (!id) throw new Error("no cart id"); return id; });
  }

  function directUrl(base, variant) {
    // Fourthwall's documented direct checkout link: /cart/checkout?products={variantId}:{qty}
    return base + "/cart/checkout?" + baseParams().toString() + "&products=" + encodeURIComponent(variant) + ":1";
  }

  function checkoutUrl() {
    var base = shopBase();
    return resolveVariant().then(function (variant) {
      if (base && variant && C.storefrontToken) {
        return createCart(variant).then(function (cartId) {
          var q = baseParams(); q.set("cartId", cartId);
          return base + "/cart/checkout?" + q.toString();
        }).catch(function (e) {
          console.warn("[checkout] cart API failed, using direct checkout link", e);
          return directUrl(base, variant);
        });
      }
      if (base && variant) {
        return directUrl(base, variant);
      }
      return C.productUrl || "";
    });
  }

  window.chessBlueprintCheckoutUrl = checkoutUrl; // handy for testing your config in the browser console

  function track(loc) {
    var value = Number(C.price) || 9.99, cur = C.currency || "USD";
    try {
      window.dataLayer = window.dataLayer || [];
      window.dataLayer.push({ event: "begin_checkout", cta_location: loc, value: value, currency: cur });
      if (window.gtag) window.gtag("event", "begin_checkout", { value: value, currency: cur, cta_location: loc });
      if (window.fbq) window.fbq("track", "InitiateCheckout", { value: value, currency: cur });
    } catch (e) {}
  }

  var toastT;
  function toast(msg) {
    var t = document.getElementById("toast");
    t.textContent = msg; t.style.display = "block";
    clearTimeout(toastT); toastT = setTimeout(function () { t.style.display = "none"; }, 5000);
  }

  var busy = false;
  document.querySelectorAll(".buy").forEach(function (btn) {
    btn.addEventListener("click", function () {
      if (busy) return;
      busy = true; btn.setAttribute("aria-busy", "true");
      var lbl = btn.querySelector(".lbl"), old = lbl.textContent;
      if (!btn.dataset.lbl) btn.dataset.lbl = old;
      lbl.textContent = "Opening secure checkout";
      track(btn.dataset.loc || "cta");
      checkoutUrl().then(function (url) {
        if (url) { window.location.href = url; return; }
        throw new Error("Checkout is not configured yet (edit config.js).");
      }).catch(function (e) {
        console.error(e);
        toast(e && e.message ? e.message : "Something went wrong opening checkout. Please try again.");
        busy = false; btn.removeAttribute("aria-busy"); lbl.textContent = old;
      });
    });
  });
  // restore buttons if the visitor comes back with the browser's back button
  window.addEventListener("pageshow", function (e) {
    if (!e.persisted) return;
    busy = false;
    document.querySelectorAll(".buy").forEach(function (b) { b.removeAttribute("aria-busy"); if (b.dataset.lbl) b.querySelector(".lbl").textContent = b.dataset.lbl; });
  });
  // warm up the connection to the checkout domain on first intent
  var warmed = false;
  function warm() {
    if (warmed || !shopBase()) return; warmed = true;
    var l = document.createElement("link"); l.rel = "preconnect"; l.href = shopBase(); document.head.appendChild(l);
  }
  document.querySelectorAll(".buy").forEach(function (b) { b.addEventListener("pointerenter", warm, { once: true }); b.addEventListener("touchstart", warm, { once: true, passive: true }); });

  // sticky bar: show once the hero CTA scrolls out of view, hide over the offer section
  var sticky = document.getElementById("sticky"), heroCta = document.getElementById("hero-cta"), offer = document.getElementById("buy");
  function upd() {
    var h = heroCta.getBoundingClientRect(), o = offer.getBoundingClientRect(), vh = window.innerHeight;
    var on = h.bottom < 0 && !(o.top < vh * 0.75 && o.bottom > vh * 0.25);
    sticky.classList.toggle("show", on);
    sticky.setAttribute("aria-hidden", on ? "false" : "true");
    sticky.querySelector("button").tabIndex = on ? 0 : -1;
  }
  window.addEventListener("scroll", upd, { passive: true });
  window.addEventListener("resize", upd);
  upd();

  // puzzle
  var done = false, fb = document.getElementById("fb");
  var msgs = {
    nd6: '<span class="no">NOT QUITE</span><b>Nd6</b> eyes f7, but the black queen simply takes it: <b>...Qxd6</b>. Try again.',
    ng5: '<span class="no">NOT QUITE</span><b>Ng5</b> attacks f7 and h7, but the queen captures along the 5th rank: <b>...Qxg5</b>. Try again.',
    nf6: '<span class="ok">CORRECT &mdash; A ROYAL FORK</span><b>Nf6+!</b> checks the king <i>and</i> attacks the queen. Black must move the king, then <b>Nxd5</b> wins the queen. Forks are Sheet 08, one of 20 sheets.'
  };
  document.querySelectorAll(".opt").forEach(function (b) {
    b.addEventListener("click", function () {
      if (done) return;
      var m = b.dataset.move;
      fb.innerHTML = msgs[m];
      if (m === "nf6") {
        done = true; b.classList.add("right");
        document.getElementById("board").innerHTML = document.getElementById("puzzle-a").innerHTML;
        document.getElementById("after").classList.add("show");
        try { (window.dataLayer = window.dataLayer || []).push({ event: "puzzle_solved" }); } catch (e) {}
      } else { b.classList.add("wrong"); }
    });
  });

  document.getElementById("yr").textContent = new Date().getFullYear();
})();
</script>
</body>
</html>
"""

html = (TEMPLATE.replace("{{OUTCOMES}}", outcomes).replace("{{STACK}}", stack).replace("{{PUZZLE_Q}}", puzzle_q).replace("{{PUZZLE_A}}", puzzle_a)
        .replace("{{TOC_I}}", toc_i).replace("{{TOC_II}}", toc_ii))
with open(OUT, "w", encoding="utf-8") as f:
    f.write(html)
print("wrote", OUT, len(html) // 1024, "KB")
