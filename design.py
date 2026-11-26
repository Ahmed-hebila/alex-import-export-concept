"""Alex for Import & Export (Alexandria) — 'Port board' identity. Facts from aleximportexport.com only."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "_engine2"))
from common import write_site, BASE_CSS, ico, E

PHONE, TEL, EMAIL = "+20 3 385 5316", "+2033855316", "info@aleximportexport.com"
MOBILE, MTEL = "+20 111 711 7130", "+201117117130"
ADDR = "Somed Buildings (2), Building 3, Flat 210, facing Pharos University, Smouha, Alexandria"

CSS = BASE_CSS + """
:root{--sea:#0B4F6C;--deep:#072F40;--grain:#D9A441;--grain-lo:#b98626;--foam:#F4F7F6;--ink:#10212B;--muted:#5a6b74;
--d:"Sora",system-ui,sans-serif;--ar:"IBM Plex Sans Arabic",sans-serif;--board:"Martian Mono",monospace}
body{font-family:var(--d);font-size:17px;line-height:1.6;color:var(--ink);background:var(--foam)}
.ribbon{background:var(--deep);color:#cfe1e8}
.site-head{background:var(--foam);border-bottom:1px solid #0b4f6c22}
.brand{font-weight:700;font-size:20px;color:var(--sea);letter-spacing:-.02em}
.brand small{font-family:var(--ar);font-weight:600;color:var(--grain-lo);font-size:15px;margin-left:8px}
.site-nav a{color:var(--ink);font-weight:500}
.site-nav a[aria-current]{color:var(--sea);box-shadow:inset 0 -2px 0 var(--grain)}
.head-call{background:var(--sea);color:#fff;padding:11px 16px;border-radius:999px;font-weight:600}
.site-nav.open{background:var(--foam)}
.wrap{max-width:1200px;margin:0 auto;padding:0 clamp(16px,4vw,48px)}
h1,h2,h3{font-weight:700;letter-spacing:-.03em;line-height:1.04;color:var(--deep)}
.ar{font-family:var(--ar);font-weight:600;direction:rtl;unicode-bidi:isolate}
.btn{display:inline-flex;align-items:center;gap:10px;font:600 16.5px var(--d);text-decoration:none;padding:15px 24px;border-radius:999px;border:2px solid var(--sea);cursor:pointer}
.btn-sea{background:var(--sea);color:#fff}
.btn-grain{background:var(--grain);border-color:var(--grain);color:var(--deep)}
.btn-line{background:transparent;color:var(--sea)}

/* hero */
.hero{padding:clamp(44px,6vw,90px) 0 clamp(44px,6vw,80px)}
.hero .wrap{display:grid;grid-template-columns:5fr 7fr;gap:clamp(28px,5vw,64px);align-items:center}
.hero h1{font-size:clamp(38px,4.8vw,66px);max-width:14ch;text-wrap:balance}
.hero .ar{display:block;font-size:clamp(20px,2vw,26px);color:var(--grain-lo);margin-top:14px}
.hero p{margin-top:18px;font-size:18.5px;max-width:44ch;color:#2c3e48}
.actions{display:flex;flex-wrap:wrap;gap:10px;margin-top:26px}

/* the one bold element: a port departures board of their cargo */
.board{background:var(--deep);border-radius:14px;padding:18px clamp(12px,2vw,22px) 22px;box-shadow:0 30px 60px -30px #072f40aa}
.board-top{display:flex;justify-content:space-between;align-items:center;color:#8fb3c2;font-size:13px;padding:0 4px 12px;border-bottom:1px solid #ffffff1a}
.board-top b{color:var(--grain);font-family:var(--board);font-weight:600;letter-spacing:.04em}
.board table{width:100%;border-collapse:separate;border-spacing:0 6px;font-family:var(--board);margin-top:6px}
.board th{text-align:left;color:#8fb3c2;font-weight:500;font-size:11.5px;padding:6px 8px}
.board td{background:#0d3d52;color:#f3e2b8;padding:10px 8px;font-size:clamp(12px,1.15vw,15px);white-space:nowrap}
.board td:first-child{border-radius:6px 0 0 6px;color:#fff}
.board td:last-child{border-radius:0 6px 6px 0;color:var(--grain)}
.board td span{display:inline-block}
.ready .board td span{animation:flip .55s steps(6) both}
.ready .board tr:nth-child(2) td span{animation-delay:.08s}.ready .board tr:nth-child(3) td span{animation-delay:.16s}
.ready .board tr:nth-child(4) td span{animation-delay:.24s}.ready .board tr:nth-child(5) td span{animation-delay:.32s}
.ready .board tr:nth-child(6) td span{animation-delay:.4s}.ready .board tr:nth-child(7) td span{animation-delay:.48s}
@keyframes flip{0%{transform:rotateX(90deg);opacity:0}60%{transform:rotateX(-20deg);opacity:1}100%{transform:none}}

.band{padding:clamp(56px,7vw,100px) 0}
.band h2{font-size:clamp(32px,4vw,52px);max-width:18ch}
.lede{font-size:18.5px;max-width:58ch;margin-top:12px;color:#2c3e48}
.groups{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(18px,3vw,36px);margin-top:40px}
.groups section{border-top:3px solid var(--sea);padding-top:18px}
.groups section:nth-child(2){border-color:var(--grain)}
.groups section:nth-child(3){border-color:var(--ink)}
.groups h3{font-size:24px}
.groups .ar{display:block;color:var(--muted);font-size:16px;margin:2px 0 12px}
.groups ul{list-style:none}
.groups li{padding:10px 0;border-bottom:1px solid #0b4f6c1f;font-weight:500}
.sea{background:var(--sea);color:#e1eef3}
.sea h2{color:#fff}
.sea .lede{color:#d2e5ec}
.split{display:grid;grid-template-columns:1fr 1fr;gap:clamp(28px,6vw,90px);align-items:start}
.facts{list-style:none;border-top:2px solid var(--sea)}
.facts li{padding:14px 0;border-bottom:1px solid #0b4f6c22}
.facts small{display:block;color:var(--muted);font-size:14px}
.facts a,.facts strong{font-weight:600;font-size:19px;text-decoration:none;color:var(--deep);word-break:break-word}
.sea .facts{border-color:#ffffff66}.sea .facts li{border-color:#ffffff22}.sea .facts a,.sea .facts strong{color:#fff}.sea .facts small{color:#b9d3dd}
.page-head{padding:clamp(44px,6vw,88px) 0 clamp(20px,3vw,36px)}
.page-head h1{font-size:clamp(42px,6vw,84px);max-width:14ch}
.page-head .ar{display:block;color:var(--grain-lo);font-size:clamp(20px,2vw,26px);margin-top:10px}
.page-head p{font-size:19px;max-width:56ch;margin-top:14px}
.prose p{margin-bottom:16px;max-width:62ch;font-size:18px}
.contact{display:grid;grid-template-columns:7fr 5fr;gap:clamp(24px,5vw,60px)}
form{background:#fff;border-radius:16px;padding:clamp(20px,3vw,34px);border:1px solid #0b4f6c26}
label{display:block;font-weight:600;margin:16px 0 6px}
input,select,textarea{width:100%;font:inherit;padding:12px 14px;border:1.5px solid #0b4f6c40;border-radius:10px;background:#fff}
input:focus,select:focus,textarea:focus{outline:3px solid #d9a44166;border-color:var(--sea)}
textarea{min-height:130px}
.row2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
[data-status]{margin-top:12px;font-weight:600;color:var(--sea)}
.site-foot{background:var(--deep);color:#c3d6de;padding:52px clamp(16px,4vw,48px) 30px}
.foot{max-width:1200px;margin:0 auto;display:grid;grid-template-columns:2fr 1fr 1fr;gap:30px}
.foot h3{color:#fff;font-size:20px;margin-bottom:8px}
.foot a{display:block;text-decoration:none;padding:3px 0}
.credit{max-width:1200px;margin-left:auto!important;margin-right:auto!important}
.float-call{background:var(--sea);color:#fff;font-weight:600;border-radius:999px}
@media (max-width:900px){
  .hero .wrap,.groups,.split,.contact,.row2,.foot{grid-template-columns:1fr}
  .board td{white-space:normal}
}
"""

CARGO = [("Yellow corn","Food and feed"),("Milling wheat","Food"),("Lentils","Food"),("Semolina","Food"),
         ("Feed barley","Livestock feed"),("Sunflower meal","Livestock feed"),("H3PO4 85% min","Chemicals")]
rows = "".join(f"<tr><td><span>{a}</span></td><td><span>{b}</span></td></tr>" for a,b in CARGO)
BOARD = f"""<div class="board" role="img" aria-label="Board listing products: yellow corn, milling wheat, lentils, semolina, feed barley, sunflower meal, phosphoric acid 85%">
<div class="board-top"><span>Alexandria, since 1995</span><b>WHAT WE SUPPLY</b></div>
<table aria-hidden="true"><thead><tr><th>Product</th><th>Line</th></tr></thead><tbody>{rows}</tbody></table></div>"""

GROUPS = """<div class="groups">
<section><h3>Food products</h3><span class="ar">منتجات غذائية</span><ul><li>Corn</li><li>Wheat and milling wheat</li><li>Lentils</li><li>Semolina</li></ul></section>
<section><h3>Livestock feed</h3><span class="ar">أعلاف</span><ul><li>Yellow corn</li><li>Wheat bran</li><li>Feed barley</li><li>Sunflower meal</li><li>Fish powder</li></ul></section>
<section><h3>Chemicals</h3><span class="ar">كيماويات</span><ul><li>Phosphoric acid 85% min (H3PO4)</li></ul></section></div>"""
FORM_FACTS = f"""<ul class="facts"><li><small>Head office</small><strong>{ADDR}</strong></li><li><small>Landline</small><a href="tel:{TEL}">{PHONE} / 5317</a></li>
<li><small>Mobile</small><a href="tel:{MTEL}">{MOBILE}</a></li><li><small>Email</small><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul>"""

HOME = f"""
<section class="hero"><div class="wrap">
<div><h1>Grain, feed and chemicals, traded from Alexandria since 1995</h1><span class="ar">الإسكندرية للاستيراد والتصدير، من ١٩٩٥</span>
<p>We import and export food products, livestock feed and industrial chemicals, working with manufacturers and large buyers around the world.</p>
<div class="actions"><a class="btn btn-sea" href="contact.html">Send an inquiry</a><a class="btn btn-line" href="tel:{MTEL}">{ico('phone',18)} {MOBILE}</a></div></div>
{BOARD}</div></section>
<section class="band" style="background:#fff"><div class="wrap"><h2>What we supply</h2><p class="lede">Three product lines for food producers, farms and industry.</p>{GROUPS}</div></section>
<section class="band sea"><div class="wrap split"><div><h2>Visit us in Smouha</h2><p class="lede">Our head office is in Alexandria, facing Pharos University. You're welcome to visit, or reach us by phone and email.</p></div><div>{FORM_FACTS}</div></div></section>
"""

PRODUCTS = f"""
<section class="page-head"><div class="wrap"><h1>Products</h1><span class="ar">المنتجات</span><p>Food products, livestock feed and chemicals. Tell us the product, quantity and destination and we'll get back to you.</p></div></section>
<section class="band" style="padding-top:10px"><div class="wrap">{GROUPS}</div></section>
<section class="band" style="background:#fff"><div class="wrap split"><div><h2>Feed barley</h2><p class="lede">Barley suits dairy animals, calves, growing animals, sheep and goats, as well as poultry feed and horses. It can make up more than a third of a horse's or working animal's daily ration.</p></div>
<div><h2>Phosphoric acid</h2><p class="lede">H3PO4 at 85% minimum concentration, for industrial buyers.</p></div></div></section>
"""

ABOUT = f"""
<section class="page-head"><div class="wrap"><h1>Trading since 1995</h1><span class="ar">عن الشركة</span><p>Alexandria for Import and Export, Ahmed Farghaly & Co.</p></div></section>
<section class="band" style="padding-top:10px"><div class="wrap split"><div class="prose">
<p>We have worked in import and export since 1995, as an Egyptian company based in Alexandria.</p>
<p>Over the years we have done successful business with many manufacturers and with some of the largest buyers around the world, building our experience in food products, livestock feed and chemicals.</p>
<p>Our team, from import and export administration to sales and marketing, studies each market we work in so we can give every customer the best service.</p></div>
<div>{BOARD}</div></div></section>
"""

CONTACT = f"""
<section class="page-head"><div class="wrap"><h1>Send an inquiry</h1><span class="ar">تواصل معنا</span><p>Tell us what you need. We reply by email or phone.</p></div></section>
<section class="band" style="padding-top:10px"><div class="wrap contact">
<form><h2 style="font-size:30px">Your inquiry</h2>
<div class="row2"><div><label for="n">Contact person</label><input id="n" required autocomplete="name"></div><div><label for="co">Company name</label><input id="co" autocomplete="organization"></div></div>
<div class="row2"><div><label for="e">Email</label><input id="e" type="email" required autocomplete="email"></div><div><label for="p">Phone</label><input id="p" type="tel" autocomplete="tel"></div></div>
<label for="t">Product</label><select id="t"><option>Food products</option><option>Livestock feed</option><option>Phosphoric acid</option><option>Something else</option></select>
<label for="m">Quantity and destination</label><textarea id="m" placeholder="Product, tonnage, destination port, timing"></textarea>
<p style="margin-top:18px"><button class="btn btn-sea">Send inquiry</button></p><p data-status role="status"></p></form>
<div>{FORM_FACTS}</div></div></section>
"""

C = {"name":"Alex for Import & Export","desc":"Alexandria for Import and Export: food products, livestock feed and chemicals, traded from Alexandria, Egypt since 1995.",
     "phone":MOBILE,"tel":MTEL,"brand_html":'Alex Import & Export<small class="ar">الإسكندرية</small>',
     "footer_html":f"""<div class="foot"><div><h3>Alexandria for Import and Export</h3><p>Ahmed Farghaly & Co. Grain, feed and chemicals since 1995.</p></div>
     <div><h3>Call</h3><a href="tel:{TEL}">{PHONE}</a><a href="tel:{MTEL}">{MOBILE}</a></div><div><h3>Email</h3><a href="mailto:{EMAIL}">{EMAIL}</a><span>Smouha, Alexandria</span></div></div>"""}

write_site(Path(__file__).parent, C, CSS, [
  ("index.html","Alex for Import & Export | Grain, feed and chemicals, Alexandria","Home",HOME),
  ("products.html","Products | Alex for Import & Export","Products",PRODUCTS),
  ("about.html","About | Alex for Import & Export","About",ABOUT),
  ("contact.html","Send an inquiry | Alex for Import & Export","Contact",CONTACT)],
  fonts="family=Sora:wght@400;500;600;700&family=IBM+Plex+Sans+Arabic:wght@500;600&family=Martian+Mono:wght@400;500;600")
