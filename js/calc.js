/* MakerPour calculators — all math runs in the browser, nothing is sent anywhere. */
(function () {
  const $ = (id) => document.getElementById(id);
  const num = (id) => parseFloat(($(id) || {}).value) || 0;
  const f = (n, d = 1) => (isFinite(n) ? n.toLocaleString(undefined, { maximumFractionDigits: d, minimumFractionDigits: 0 }) : "–");
  const show = (html) => { const r = $("result"); r.innerHTML = html; r.classList.add("show"); };
  const rows = (pairs) => "<table>" + pairs.map(([a, b]) => `<tr><td>${a}</td><td>${b}</td></tr>`).join("") + "</table>";

  const IN3_PER_FLOZ = 1.80469; // US fl oz
  const IN3_PER_GAL = 231;
  const CM3_PER_IN3 = 16.3871;

  const calcs = {
    /* ---------- Epoxy resin volume ---------- */
    epoxy() {
      const unit = $("unit").value; // in | cm
      const shape = $("shape").value;
      const L = num("len"), W = num("wid"), D = num("dep"), dia = num("dia");
      const fill = (num("fill") || 100) / 100;
      const waste = num("waste") / 100;
      let vol; // in unit^3
      if (shape === "rect") vol = L * W * D * fill;
      else vol = Math.PI * Math.pow(dia / 2, 2) * D;
      let in3 = unit === "in" ? vol : vol / CM3_PER_IN3;
      in3 *= 1 + waste;
      if (in3 <= 0) return show("Enter your dimensions above.");
      const floz = in3 / IN3_PER_FLOZ, gal = in3 / IN3_PER_GAL, liters = (in3 * CM3_PER_IN3) / 1000;
      const ratio = $("ratio").value.split(":").map(Number);
      const parts = ratio[0] + ratio[1];
      const resin = floz * ratio[0] / parts, hard = floz * ratio[1] / parts;
      const kg = liters * 1.1; // typical mixed epoxy density ~1.1 g/ml
      show(`<div>Total mixed epoxy needed</div><div class="big">${f(gal, 2)} US gal · ${f(liters, 2)} L</div>` +
        rows([
          ["Fluid ounces (US)", f(floz, 0) + " fl oz"],
          ["Resin (Part A, " + ratio.join(":") + " by volume)", f(resin, 0) + " fl oz"],
          ["Hardener (Part B)", f(hard, 0) + " fl oz"],
          ["Approx. weight (density 1.1)", f(kg, 2) + " kg / " + f(kg * 2.2046, 1) + " lb"],
          ["Includes waste allowance", f(waste * 100, 0) + "%"],
        ]) + `<p class="note">Deep-pour epoxy usually has a maximum layer depth (often 1–2 in). If your depth is greater, plan several pours and check your brand's datasheet.</p>`);
    },

    /* ---------- Resin mixing ratio ---------- */
    ratio() {
      const total = num("total");
      const a = num("ra"), b = num("rb");
      if (total <= 0 || a <= 0 || b <= 0) return show("Enter a total amount and both ratio parts.");
      const u = $("runit").value;
      const pa = total * a / (a + b), pb = total * b / (a + b);
      show(`<div>For ${f(total, 2)} ${u} of mixed resin at ${a}:${b}</div><div class="big">${f(pa, 2)} ${u} resin + ${f(pb, 2)} ${u} hardener</div>` +
        `<p class="note">Important: a ratio "by volume" and "by weight" are different for most epoxies. Use the ratio type your bottle states, and measure the same way (cups for volume, a scale for weight).</p>`);
    },

    /* ---------- Candle wax & fragrance ---------- */
    candle() {
      const vol = num("cvol"), vu = $("cvunit").value;
      const qty = num("cqty") || 1;
      const dens = num("cdens") || 0.86;
      const fo = num("cfo") / 100;
      const method = $("cmethod").value;
      if (vol <= 0) return show("Enter your container's volume.");
      // water weight in grams (1 ml water = 1 g; 1 fl oz = 29.5735 ml)
      const waterG = vu === "floz" ? vol * 29.5735 : vol;
      const fillG = waterG * dens; // total fill weight (wax + oil)
      let waxG, oilG;
      if (method === "wax") { waxG = fillG / (1 + fo); oilG = waxG * fo; }
      else { oilG = fillG * fo; waxG = fillG - oilG; }
      const oz = (g) => f(g / 28.3495, 2) + " oz";
      show(`<div>For ${qty} candle${qty > 1 ? "s" : ""}</div><div class="big">${f(waxG * qty, 0)} g wax + ${f(oilG * qty, 0)} g fragrance</div>` +
        rows([
          ["Wax per candle", f(waxG, 1) + " g (" + oz(waxG) + ")"],
          ["Fragrance oil per candle", f(oilG, 1) + " g (" + oz(oilG) + ")"],
          ["Total wax for batch", f(waxG * qty / 1000, 2) + " kg (" + f(waxG * qty / 453.592, 2) + " lb)"],
          ["Total fragrance for batch", f(oilG * qty, 0) + " g (" + oz(oilG * qty) + ")"],
        ]) + `<p class="note">Always check the maximum fragrance load on your wax's datasheet. More oil than the wax can hold causes sweating and poor burning, not a stronger scent.</p>`);
    },

    /* ---------- Candle pricing ---------- */
    pricing() {
      const waxLb = num("pwaxprice"), waxG = num("pwaxg");
      const foOz = num("pfoprice"), foG = num("pfog");
      const jar = num("pjar"), wick = num("pwick"), label = num("plabel"), pack = num("ppack");
      const mins = num("pmins"), rate = num("prate");
      const fee = num("pfee") / 100, markup = num("pmarkup") || 2;
      const waxCost = waxLb / 453.592 * waxG;
      const foCost = foOz / 28.3495 * foG;
      const materials = waxCost + foCost + jar + wick + label + pack;
      const labor = mins / 60 * rate;
      const cost = materials + labor;
      const wholesale = cost * markup;
      const retail = wholesale * 2;
      const net = retail * (1 - fee) - cost;
      if (cost <= 0) return show("Enter your costs above.");
      const m = (n) => "$" + f(n, 2);
      show(`<div>Suggested retail price</div><div class="big">${m(retail)}</div>` +
        rows([
          ["Wax", m(waxCost)], ["Fragrance oil", m(foCost)],
          ["Jar, wick, label, packaging", m(jar + wick + label + pack)],
          ["Materials total", m(materials)], ["Labor", m(labor)],
          ["Total cost per candle", m(cost)],
          ["Wholesale price (cost × " + markup + ")", m(wholesale)],
          ["Retail price (wholesale × 2)", m(retail)],
          ["Your profit per retail sale after " + f(fee * 100, 1) + "% fees", m(net)],
        ]));
    },

    /* ---------- Concrete / mold ---------- */
    concrete() {
      const unit = $("munit").value, shape = $("mshape").value;
      const a = num("ma"), b = num("mb"), h = num("mh"), wall = num("mwall");
      const qty = num("mqty") || 1;
      let outer, inner = 0; // unit^3
      if (shape === "rect") {
        outer = a * b * h;
        if (wall > 0 && a > 2 * wall && b > 2 * wall && h > wall) inner = (a - 2 * wall) * (b - 2 * wall) * (h - wall);
      } else {
        outer = Math.PI * Math.pow(a / 2, 2) * h;
        if (wall > 0 && a > 2 * wall && h > wall) inner = Math.PI * Math.pow(a / 2 - wall, 2) * (h - wall);
      }
      let v = (outer - inner) * qty;
      const in3 = unit === "in" ? v : v / CM3_PER_IN3;
      if (in3 <= 0) return show("Enter your mold dimensions.");
      const ft3 = in3 / 1728 * 1.1; // +10% waste
      const liters = ft3 * 28.3168;
      const bags = (yieldFt3) => { const x = ft3 / yieldFt3; const n = Math.max(1, Math.ceil(x)); return n + " bag" + (n > 1 ? "s" : "") + " (uses " + (x).toFixed(1) + ")"; };
      show(`<div>Concrete needed (including 10% extra)</div><div class="big">${f(ft3, 3)} ft³ · ${f(liters, 1)} L</div>` +
        rows([
          ["Approx. weight of mix", f(ft3 * 133, 1) + " lb / " + f(ft3 * 133 * 0.4536, 1) + " kg"],
          ["80 lb bags (≈0.60 ft³ each)", bags(0.6)],
          ["60 lb bags (≈0.45 ft³ each)", bags(0.45)],
          ["40 lb bags (≈0.30 ft³ each)", bags(0.3)],
        ]) + `<p class="note">Bag yields are typical figures for standard concrete mix; check the yield printed on your bag. Wear gloves and a dust mask — wet cement is alkaline and can burn skin.</p>`);
    },
  };

  document.addEventListener("DOMContentLoaded", () => {
    const form = document.querySelector("[data-calc]");
    if (!form) return;
    const run = calcs[form.dataset.calc];
    form.addEventListener("submit", (e) => { e.preventDefault(); run(); });
    const shapeSel = form.querySelector("[data-shape]");
    if (shapeSel) {
      const toggle = () => form.querySelectorAll("[data-for]").forEach((el) => {
        el.style.display = el.dataset.for.split(" ").includes(shapeSel.value) ? "" : "none";
      });
      shapeSel.addEventListener("change", toggle); toggle();
    }
  });
})();
