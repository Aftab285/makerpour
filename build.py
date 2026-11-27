import json, os, datetime
SITE = "https://www.makerpour.com"   # change if you buy a different domain
NAME = "MakerPour"
OUT = os.path.dirname(os.path.abspath(__file__))
TODAY = datetime.date.today().isoformat()

NAV = [("index.html", "Home"), ("epoxy-resin-calculator.html", "Resin"), ("candle-wax-calculator.html", "Candles"),
       ("concrete-mold-calculator.html", "Concrete"), ("about.html", "About")]

def page(fn, title, desc, body, faq=None, schema_type="WebPage"):
    nav = "".join(f'<a href="/{h if h!="index.html" else ""}">{t}</a>' for h, t in NAV)
    url = SITE + "/" + ("" if fn == "index.html" else fn)
    ld = [{"@context": "https://schema.org", "@type": schema_type, "name": title, "description": desc, "url": url}]
    if faq:
        ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
        body += "<h2>Frequently asked questions</h2>" + "".join(f"<h3>{q}</h3><p>{a}</p>" for q, a in faq)
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<link rel="stylesheet" href="/css/style.css">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🫗</text></svg>">
<!-- AdSense: after approval, paste your AdSense <script> tag here (see LAUNCH-PLAN.md) -->
<script type="application/ld+json">{json.dumps(ld if len(ld) > 1 else ld[0])}</script>
</head>
<body>
<header class="site"><div class="wrap"><a class="logo" href="/">Maker<span>Pour</span></a><nav>{nav}</nav></div></header>
<main><div class="wrap">
{body}
</div></main>
<footer><div class="wrap">
<p><a href="/about.html">About</a><a href="/contact.html">Contact</a><a href="/privacy-policy.html">Privacy Policy</a><a href="/terms.html">Terms</a></p>
<p>© {datetime.date.today().year} {NAME}. Free calculators for resin, candle and concrete makers. Results are estimates — always check your product's datasheet.</p>
</div></footer>
<script src="/js/calc.js" defer></script>
</body>
</html>"""
    open(os.path.join(OUT, fn), "w").write(html)
    return url

def crumbs(t): return f'<p class="crumbs"><a href="/">Home</a> › {t}</p>'
def field(id, label, val="", typ="number", extra="", attrs=""):
    return f'<div {attrs}><label for="{id}">{label}</label><input id="{id}" type="{typ}" step="any" min="0" value="{val}" {extra}></div>'
def select(id, label, opts, attrs="", data=""):
    o = "".join(f'<option value="{v}">{t}</option>' for v, t in opts)
    return f'<div {attrs}><label for="{id}">{label}</label><select id="{id}" {data}>{o}</select></div>'
AD = '<div class="ad-slot"><!-- ad slot --></div>'

urls = []

# ---------------- HOME ----------------
urls.append(page("index.html", "MakerPour — Free Resin, Candle & Concrete Calculators",
 "Free calculators for makers: how much epoxy resin, candle wax, fragrance oil or concrete you need, plus a candle pricing calculator for sellers.",
 f"""<h1>Know exactly how much to pour.</h1>
<p class="lead">Free, fast calculators for resin artists, candle makers and concrete crafters. Measure your mold, get your amounts, and stop wasting expensive materials.</p>
<div class="cards">
<a class="card" href="/epoxy-resin-calculator.html"><b>Epoxy Resin Calculator</b><span>River tables, deep pours, coasters, tumblers and round molds — in gallons, ounces and liters.</span></a>
<a class="card" href="/resin-mixing-ratio-calculator.html"><b>Resin Mixing Ratio Calculator</b><span>Split any amount into Part A and Part B for 1:1, 2:1, 3:1 or a custom ratio.</span></a>
<a class="card" href="/candle-wax-calculator.html"><b>Candle Wax &amp; Fragrance Calculator</b><span>Turn any jar size into the exact wax and fragrance oil for one candle or a full batch.</span></a>
<a class="card" href="/candle-pricing-calculator.html"><b>Candle Pricing Calculator</b><span>Selling on Etsy or at markets? Work out true cost, wholesale and retail price.</span></a>
<a class="card" href="/concrete-mold-calculator.html"><b>Concrete Planter &amp; Mold Calculator</b><span>Concrete for planters, bowls and DIY molds — volume plus how many bags to buy.</span></a>
</div>
<h2>Why makers use MakerPour</h2>
<p>Running out of resin halfway through a pour ruins a project. Buying three times what you need wastes money. Every MakerPour calculator is built around the measurements you actually have in front of you — a ruler, a measuring jug, a kitchen scale — and gives you answers in both US and metric units.</p>
<p>Everything runs in your browser. There's no sign-up, no email gate and nothing to download.</p>
<h2>Quick rules of thumb</h2>
<table class="data"><tr><th>Question</th><th>Quick answer</th></tr>
<tr><td>Cubic inches in a US gallon</td><td>231 in³</td></tr>
<tr><td>Cubic inches in a US fluid ounce</td><td>≈ 1.805 in³</td></tr>
<tr><td>Wax weight for a jar (soy)</td><td>Water weight × ≈ 0.86</td></tr>
<tr><td>Typical fragrance load</td><td>6–10% of wax weight (check your wax)</td></tr>
<tr><td>80 lb bag of concrete</td><td>≈ 0.60 ft³ when mixed</td></tr></table>
""", schema_type="WebSite"))

# ---------------- EPOXY ----------------
urls.append(page("epoxy-resin-calculator.html", "Epoxy Resin Calculator — How Much Resin Do I Need? (River Table & Molds)",
 "Free epoxy resin calculator. Enter length, width and depth to see how much resin you need in gallons, fl oz and liters, split into resin and hardener.",
 crumbs("Epoxy Resin Calculator") + f"""<h1>Epoxy Resin Calculator</h1>
<p class="lead">Find out exactly how much epoxy to buy for a river table, deep pour, bar top, coaster or round mold — with the resin and hardener split worked out for you.</p>
<form class="calc" data-calc="epoxy"><div class="grid">
{select("shape","Project shape",[("rect","Rectangle / river table / bar top"),("round","Round mold / cylinder")],data='data-shape')}
{select("unit","Units",[("in","Inches"),("cm","Centimeters")])}
{field("len","Length","48",attrs='data-for="rect"')}
{field("wid","Width","24",attrs='data-for="rect"')}
{field("dia","Diameter","6",attrs='data-for="round"')}
{field("dep","Depth / pour thickness","1.5")}
{field("fill","% of area filled with resin","35",attrs='data-for="rect"')}
{select("ratio","Mix ratio (by volume)",[("1:1","1:1 (most coating & art resins)"),("2:1","2:1 (many deep-pour resins)"),("3:1","3:1"),("4:1","4:1")])}
{field("waste","Waste allowance %","10")}
</div><button type="submit">Calculate resin</button><div id="result" class="result" aria-live="polite"></div></form>
{AD}
<h2>How the epoxy calculation works</h2>
<p>Epoxy is bought by volume, so the job is to find the volume of the space you're filling. For a rectangle that's <strong>length × width × depth</strong>. For a round mold it's <strong>π × radius² × depth</strong>.</p>
<p>A river table is mostly wood, so only part of the footprint is resin. The "% of area filled" field handles this: if your river channel takes up about a third of a 48 × 24 in slab, enter 33–35%. For a full flood coat or a bar top, enter 100%.</p>
<p>The result in cubic inches is converted using <strong>231 in³ per US gallon</strong> and <strong>1.805 in³ per US fluid ounce</strong>. A 10% waste allowance covers resin left in mixing cups, on stir sticks and soaked into the wood — raw or spalted wood can drink much more, so seal-coat it first.</p>
<h2>Example: a 48 × 24 in river coffee table</h2>
<p>River channel covering 35% of the slab, poured 1.5 in deep: 48 × 24 × 1.5 × 0.35 = 604.8 in³. Add 10% waste and you get about 665 in³ — roughly <strong>2.9 US gallons (≈ 10.9 L)</strong>. On a 2:1 deep-pour resin, that's about 245 fl oz of resin and 123 fl oz of hardener.</p>
<h2>Deep pour vs table-top epoxy</h2>
<table class="data"><tr><th></th><th>Deep-pour / casting</th><th>Table-top / coating</th></tr>
<tr><td>Typical max layer</td><td>1–2 in or more per pour</td><td>About 1/8 in per coat</td></tr>
<tr><td>Typical ratio</td><td>Often 2:1 or 3:1</td><td>Usually 1:1</td></tr>
<tr><td>Cure time</td><td>Slow (days)</td><td>Faster (hours to a day)</td></tr>
<tr><td>Best for</td><td>River tables, thick castings</td><td>Bar tops, coasters, seal coats</td></tr></table>
<p>Pouring a coating resin too thick can overheat and crack — it can even smoke. If your depth is more than your resin allows, split the job into several pours.</p>
<h2>Tips to avoid running short</h2>
<ul><li>Measure the deepest point of the river, not the average — wood edges are rarely flat.</li>
<li>Seal porous wood with a thin coat first so the main pour doesn't sink in.</li>
<li>Do a leak test of your mold form with water before you mix any resin.</li>
<li>Buy one kit size up. Leftover resin keeps; a half-finished pour doesn't.</li></ul>
""", faq=[
 ("How much epoxy do I need for a river table?", "Multiply the river channel's length, width and depth in inches, then divide by 231 to get US gallons. Add about 10% for waste. A typical 48 × 24 in coffee table with a 1.5 in deep river covering a third of the top needs roughly 2.5–3 gallons."),
 ("How many ounces of resin do I need for a coaster?", "A 4 in round coaster 1/4 in thick holds about 3.14 in³, or roughly 1.7 fl oz of mixed resin. Make a few extra ounces so you're not scraping the cup."),
 ("Is resin measured by weight or volume?", "Both are used. Each brand states its ratio either by volume or by weight, and the two are not interchangeable for most epoxies. Use exactly the method on your bottle."),
 ("How many cubic inches are in a gallon of epoxy?", "One US gallon is 231 cubic inches, or about 3.785 liters.")]))

# ---------------- RATIO ----------------
urls.append(page("resin-mixing-ratio-calculator.html", "Resin Mixing Ratio Calculator — 1:1, 2:1, 3:1 Part A & B",
 "Split any amount of epoxy or UV resin into Part A and Part B. Works for 1:1, 2:1, 3:1 and custom ratios in ml, oz or grams.",
 crumbs("Resin Mixing Ratio Calculator") + f"""<h1>Resin Mixing Ratio Calculator</h1>
<p class="lead">Know your total, know your ratio — get exact amounts of resin (Part A) and hardener (Part B).</p>
<form class="calc" data-calc="ratio"><div class="grid">
{field("total","Total mixed amount you need","500")}
{select("runit","Unit",[("ml","ml"),("fl oz","fl oz"),("g","grams"),("oz (weight)","oz (weight)")])}
{field("ra","Part A (resin)","2")}
{field("rb","Part B (hardener)","1")}
</div><button type="submit">Split my resin</button><div id="result" class="result" aria-live="polite"></div></form>
{AD}
<h2>How mixing ratios work</h2>
<p>A ratio like 2:1 means two parts resin for every one part hardener — three parts in total. So Part A is 2/3 of the total and Part B is 1/3. For 500 ml at 2:1 that's about 333 ml of resin and 167 ml of hardener.</p>
<p>Epoxy cures by chemical reaction, not by drying. If the ratio is off, some molecules have nothing to react with and the piece stays soft, sticky or cloudy — no amount of waiting fixes it. That's why accurate measuring matters more than almost anything else in resin work.</p>
<h2>Volume vs weight</h2>
<p>Resin and hardener usually have different densities. A brand that says "2:1 by volume" might be closer to 100:44 by weight. Never convert one to the other unless the manufacturer gives both numbers. If you use a scale, use the weight ratio from the datasheet.</p>
<h2>Mixing tips</h2>
<ul><li>Mix slowly for the full time on the label (often 3–5 minutes), scraping the sides and bottom.</li>
<li>For bigger batches, pour into a second clean cup and mix again — this catches unmixed resin stuck to the first cup's walls.</li>
<li>Work at room temperature (about 70–80°F / 21–27°C). Cold resin is thick and traps bubbles.</li>
<li>Wear nitrile gloves and work with ventilation.</li></ul>
""", faq=[
 ("What happens if I add too much hardener?", "Extra hardener doesn't make resin cure harder or faster. It usually leaves the piece tacky, bendy or cloudy because the excess has nothing to react with."),
 ("Can I change a 2:1 resin to 1:1?", "No. The ratio is fixed by the chemistry of that product. Use the ratio printed on your kit."),
 ("How do I calculate a 1:1 ratio?", "Divide the total in half. For 200 ml at 1:1, use 100 ml resin and 100 ml hardener.")]))

# ---------------- CANDLE ----------------
urls.append(page("candle-wax-calculator.html", "Candle Wax & Fragrance Oil Calculator — How Much Wax Per Jar?",
 "Work out how much wax and fragrance oil you need for any candle jar or tin. Soy, paraffin, coconut and beeswax, single candle or full batch.",
 crumbs("Candle Wax Calculator") + f"""<h1>Candle Wax &amp; Fragrance Oil Calculator</h1>
<p class="lead">Enter how much your container holds and get the exact wax and fragrance oil for one candle or a whole batch.</p>
<form class="calc" data-calc="candle"><div class="grid">
{field("cvol","Container volume (filled to where wax will reach)","8")}
{select("cvunit","Volume unit",[("floz","US fl oz"),("ml","ml")])}
{field("cqty","Number of candles","12")}
<div><label for="cdens">Wax type</label><select id="cdens"><option value="0.86">Soy wax (≈0.86)</option><option value="0.86">Paraffin (≈0.86)</option><option value="0.9">Coconut blend (≈0.90)</option><option value="0.96">Beeswax (≈0.96)</option></select></div>
{field("cfo","Fragrance load %","8")}
{select("cmethod","Fragrance % is calculated",[("wax","as % of wax weight (most US suppliers)"),("total","as % of total candle weight (most UK/EU suppliers)")])}
</div><button type="submit">Calculate wax &amp; oil</button><div id="result" class="result" aria-live="polite"></div></form>
{AD}
<h2>How to measure your container</h2>
<p>The easiest method: put your empty jar on a kitchen scale, zero it, and fill with water to where you want the wax to stop (usually about 1/2 in below the rim). The water's weight in grams equals its volume in ml. Convert to fluid ounces if you like — 1 fl oz is 29.57 ml.</p>
<h2>Why wax weighs less than water</h2>
<p>Wax is less dense than water, so a jar that holds 8 oz of water holds only about 6.9 oz of wax. Candle makers use a multiplier of roughly <strong>0.86</strong> for soy and paraffin. This calculator uses that multiplier, then splits the total into wax and fragrance oil.</p>
<h2>Two ways to calculate fragrance load</h2>
<p>This trips up a lot of new makers. US suppliers usually mean <strong>percentage of wax weight</strong>: 8% of 200 g wax = 16 g oil, total 216 g. Many UK and EU suppliers mean <strong>percentage of the total candle</strong>: an 8% candle weighing 216 g has 17.3 g oil. The difference is small at low loads but adds up across a batch, so pick the method your wax's datasheet uses.</p>
<h2>Typical fragrance loads</h2>
<table class="data"><tr><th>Wax</th><th>Common range</th><th>Notes</th></tr>
<tr><td>Container soy</td><td>6–10%</td><td>Many soy waxes max out at 10–12%</td></tr>
<tr><td>Paraffin</td><td>6–10%</td><td>Strong hot throw, holds oil well</td></tr>
<tr><td>Coconut blends</td><td>8–12%</td><td>Creamy, often take higher loads</td></tr>
<tr><td>Beeswax</td><td>3–6%</td><td>Natural scent; holds less oil</td></tr></table>
<p>Always follow the maximum on your specific wax's technical data sheet. Over the max, oil can sweat out of the candle and become a fire risk.</p>
<h2>Example</h2>
<p>Twelve 8 oz jars of soy at 8% (of wax): each jar holds 236.6 g of water → about 203 g of fill. That's ≈ 188 g wax and 15 g fragrance per candle, or about 2.26 kg (5 lb) of wax and 180 g (6.4 oz) of fragrance oil for the batch.</p>
""", faq=[
 ("How much wax do I need for an 8 oz candle?", "An 8 fl oz jar holds roughly 6.9 oz (about 195–205 g) of soy wax including fragrance. Buy about 0.45 lb of wax per 8 oz jar to allow for spills."),
 ("How much fragrance oil per pound of wax?", "At a 6% load that's about 1 oz of fragrance oil per pound of wax; at 10% it's about 1.6 oz."),
 ("When do I add fragrance oil to wax?", "Most soy waxes recommend adding fragrance at around 185°F (85°C) and stirring gently for about two minutes, but follow your wax supplier's temperature."),
 ("Does more fragrance oil make a candle smell stronger?", "Only up to a point. Past the wax's maximum, the oil can't bind and you get sweating, sooting and a weaker hot throw.")]))

# ---------------- PRICING ----------------
urls.append(page("candle-pricing-calculator.html", "Candle Pricing Calculator — Cost, Wholesale & Retail Price",
 "Free candle pricing calculator for Etsy and market sellers. Add wax, fragrance, jars, labor and fees to find your real cost, wholesale and retail price.",
 crumbs("Candle Pricing Calculator") + f"""<h1>Candle Pricing Calculator</h1>
<p class="lead">Price your candles so every sale makes money — including your time and marketplace fees.</p>
<form class="calc" data-calc="pricing"><div class="grid">
{field("pwaxprice","Wax price per lb ($)","3.5")}
{field("pwaxg","Wax per candle (g)","188")}
{field("pfoprice","Fragrance oil price per oz ($)","2")}
{field("pfog","Fragrance per candle (g)","15")}
{field("pjar","Jar / tin ($)","1.6")}
{field("pwick","Wick ($)","0.15")}
{field("plabel","Label ($)","0.3")}
{field("ppack","Packaging ($)","0.6")}
{field("pmins","Your time per candle (minutes)","10")}
{field("prate","Your hourly rate ($)","18")}
{field("pmarkup","Wholesale markup (× cost)","2")}
{field("pfee","Marketplace & payment fees %","10")}
</div><button type="submit">Calculate price</button><div id="result" class="result" aria-live="polite"></div></form>
{AD}
<h2>The pricing formula most makers use</h2>
<p>A common approach for handmade products is: <strong>cost × 2 = wholesale</strong>, then <strong>wholesale × 2 = retail</strong>. The first doubling covers overhead and gives you profit when you sell to shops; the second gives shops their margin, and you keep the full retail price when you sell directly.</p>
<p>If your retail price looks far above what similar candles sell for, the answer is usually to lower cost (buy wax in bulk, cheaper jars) or to improve the product's value — not to drop your price below cost.</p>
<h2>Costs people forget</h2>
<ul><li><strong>Your time</strong> — pouring, curing checks, labeling, photographing, packing.</li>
<li><strong>Fees</strong> — Etsy and similar platforms charge listing, transaction and payment-processing fees; together these are often around 10% or more of the sale.</li>
<li><strong>Test candles</strong> — every new scent or wick needs test burns.</li>
<li><strong>Breakage and seconds</strong> — frosting, wet spots and sinkholes happen.</li>
<li><strong>Shipping supplies</strong> — boxes, filler, tape.</li></ul>
<h2>Price check</h2>
<p>Look up candles similar to yours in size, wax and packaging on the marketplace you sell on. If your price sits in the middle of that range and the calculator shows a healthy profit, you're in good shape.</p>
""", faq=[
 ("How much does it cost to make a soy candle?", "A typical 8 oz soy candle costs about $3–$5 in materials (wax, fragrance, jar, wick, label) before labor, depending on how much you buy in bulk."),
 ("What is a good profit margin for candles?", "Many handmade sellers aim for retail prices of about four times material cost, which leaves room for labor, fees and a wholesale option."),
 ("Should I include my time in candle pricing?", "Yes. If you don't pay yourself, you can't afford to grow or hire help later, and your prices won't hold up if you start selling wholesale.")]))

# ---------------- CONCRETE ----------------
urls.append(page("concrete-mold-calculator.html", "Concrete Planter & Mold Calculator — How Much Concrete Do I Need?",
 "Calculate concrete for DIY planters, bowls, pots and molds. Enter outer size and wall thickness to get volume, weight and bags of mix.",
 crumbs("Concrete Mold Calculator") + f"""<h1>Concrete Planter &amp; Mold Calculator</h1>
<p class="lead">For DIY concrete planters, bowls, candle vessels and decor. Enter the outside size and wall thickness — we subtract the hollow inside.</p>
<form class="calc" data-calc="concrete"><div class="grid">
{select("mshape","Shape",[("rect","Square / rectangular"),("round","Round / cylinder")],data='data-shape')}
{select("munit","Units",[("in","Inches"),("cm","Centimeters")])}
{field("ma","Outer length (or diameter)","10")}
{field("mb","Outer width","10",attrs='data-for="rect"')}
{field("mh","Outer height","8")}
{field("mwall","Wall & base thickness (0 = solid)","1")}
{field("mqty","How many pieces","1")}
</div><button type="submit">Calculate concrete</button><div id="result" class="result" aria-live="polite"></div></form>
{AD}
<h2>How it works</h2>
<p>A planter is a box with a smaller box missing from the middle. The calculator finds the outer volume, subtracts the inner cavity (outer size minus two walls, height minus the base), and adds 10% for spillage and the mix left in your bucket. 1 ft³ is 1,728 in³.</p>
<h2>Bag yields</h2>
<table class="data"><tr><th>Bag size</th><th>Approx. mixed volume</th></tr>
<tr><td>80 lb</td><td>0.60 ft³</td></tr><tr><td>60 lb</td><td>0.45 ft³</td></tr><tr><td>40 lb</td><td>0.30 ft³</td></tr></table>
<p>Craft and countertop mixes and cement-only products yield differently; use the figure printed on your bag.</p>
<h2>Tips for smooth concrete crafts</h2>
<ul><li>For small pieces, use a mix without large gravel (sand mix or a craft/countertop mix).</li>
<li>Coat molds with cooking spray or release agent so pieces pop out cleanly.</li>
<li>Tap and vibrate the mold for a minute to bring air bubbles up.</li>
<li>Keep the piece damp and covered while it cures; fast drying causes cracks.</li>
<li>Wear gloves, eye protection and a dust mask — dry cement dust and wet cement are both harsh on skin and lungs.</li></ul>
""", faq=[
 ("How much concrete do I need for a planter?", "A 10 × 10 × 8 in planter with 1 in walls uses about 0.22 ft³ of concrete including waste — less than half of one 80 lb bag."),
 ("How long before I can remove a concrete planter from the mold?", "Small pieces can usually be demolded after 24–48 hours, then left to cure a few more days before planting."),
 ("Can I use cement instead of concrete?", "Cement is an ingredient, not a finished mix. For crafts, use a sand mix, countertop mix or a craft concrete, which already contain cement, sand and sometimes fibers.")]))

# ---------------- TRUST PAGES ----------------
page("about.html", "About MakerPour", "MakerPour builds free calculators for resin artists, candle makers and concrete crafters.",
 """<h1>About MakerPour</h1>
<p>MakerPour is a small independent site making free, accurate calculators for people who pour things: resin artists, woodworkers building river tables, candle makers and concrete crafters.</p>
<p>Every calculator here started from a real question makers ask all the time — <em>how much do I need?</em> — and we show the formula behind each answer so you can check it yourself.</p>
<h2>How we keep calculators accurate</h2>
<p>We use standard unit conversions (231 in³ per US gallon, 29.57 ml per fluid ounce) and widely published industry rules of thumb, and we say clearly when a number is an estimate. Products differ, so always check your manufacturer's datasheet for limits like maximum pour depth or fragrance load.</p>
<p>Found an error or want a new calculator? <a href="/contact.html">Get in touch</a>.</p>""")

page("contact.html", "Contact MakerPour", "Contact MakerPour with questions, corrections or calculator requests.",
 """<h1>Contact</h1>
<p>Questions, corrections or ideas for a new calculator are always welcome.</p>
<p>Email: <a href="mailto:hello@makerpour.com">hello@makerpour.com</a></p>
<p>We usually reply within two business days.</p>""")

page("privacy-policy.html", "Privacy Policy — MakerPour", "MakerPour privacy policy: cookies, advertising and analytics.",
 f"""<h1>Privacy Policy</h1><p>Last updated: {TODAY}</p>
<h2>Calculator data</h2><p>All calculations run in your browser. The numbers you type are not sent to or stored on our servers.</p>
<h2>Cookies and advertising</h2>
<p>We use Google AdSense to show ads. Third-party vendors, including Google, use cookies to serve ads based on your prior visits to this website or other websites. Google's use of advertising cookies enables it and its partners to serve ads to you based on your visit to this site and/or other sites on the Internet.</p>
<p>You may opt out of personalized advertising by visiting <a href="https://www.google.com/settings/ads" rel="nofollow">Google Ads Settings</a>, or opt out of some third-party vendors' use of cookies at <a href="https://www.aboutads.info/choices/" rel="nofollow">aboutads.info</a>. For more information see <a href="https://policies.google.com/technologies/partner-sites" rel="nofollow">how Google uses data when you use partners' sites</a>.</p>
<p>Visitors in the European Economic Area, the UK and Switzerland will be shown a consent message before personalized ads or non-essential cookies are used.</p>
<h2>Analytics</h2><p>We may use privacy-friendly analytics to count page visits. This data is aggregated and not used to identify you.</p>
<h2>Children</h2><p>This site is not directed to children under 13.</p>
<h2>Contact</h2><p>Questions about this policy: <a href="mailto:hello@makerpour.com">hello@makerpour.com</a>.</p>""")

page("terms.html", "Terms of Use — MakerPour", "Terms of use for MakerPour calculators.",
 f"""<h1>Terms of Use</h1><p>Last updated: {TODAY}</p>
<p>MakerPour calculators give estimates for planning purposes only. Material properties vary by brand and conditions. Always follow the manufacturer's instructions and safety data sheets for resin, wax, fragrance oils and cement products.</p>
<p>We aren't liable for wasted materials, damage or injury arising from use of these estimates. By using the site you accept these terms.</p>
<p>All content and code on this site is © MakerPour unless stated otherwise.</p>""")

# ---------------- SEO FILES ----------------
open(f"{OUT}/robots.txt","w").write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
allurls = urls + [SITE + "/" + p for p in ["about.html","contact.html","privacy-policy.html","terms.html"]]
open(f"{OUT}/sitemap.xml","w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
  "".join(f"  <url><loc>{u}</loc><lastmod>{TODAY}</lastmod></url>\n" for u in allurls) + "</urlset>\n")
open(f"{OUT}/ads.txt","w").write("# After AdSense approval replace this line with:\n# google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0\n")
open(f"{OUT}/404.html","w").write(open(f"{OUT}/about.html").read().replace("<h1>About MakerPour</h1>","<h1>Page not found</h1><p><a href='/'>Back to all calculators</a></p><hr>"))
print("built", len(allurls), "pages")
