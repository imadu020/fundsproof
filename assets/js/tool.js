/* FundsProof — proof-of-funds calculator + seasoning planner.
   Pure logic exported for headless tests; DOM wiring in the browser only.
   Figures checked 5 Dec 2026: Germany BAfoG-linked rate, IRCC table
   (1 Sep 2026), UK HC 584 rates (30 Nov 2026), France Decree 2026-526,
   Australia LIN 19/198 amounts, Irish Immigration guidance. */
(function () {
  "use strict";

  var DEST = {
    germany: { name: "Germany", cur: "EUR", sym: "€", monthly: 992, capMonths: 12,
      season: { kind: "blocked", days: 0 } },
    canada: { name: "Canada", cur: "CAD", sym: "$",
      table: { 1: 23448, 2: 29192, 3: 35888, 4: 43572, 5: 49419, 6: 55736, 7: 62054 }, extraPer: 6318,
      season: { kind: "statements", months: 4 } },
    uk: { name: "United Kingdom", cur: "GBP", sym: "£",
      tiers: { london: { label: "London", monthly: 1570, depMonthly: 845 },
               outside: { label: "Outside London", monthly: 1203, depMonthly: 680 } },
      capMonths: 9, season: { kind: "uk28", days: 28 } },
    france: { name: "France", cur: "EUR", sym: "€", monthly: 877.50, capMonths: 12,
      season: { kind: "statements", months: 3 } },
    australia: { name: "Australia", cur: "AUD", sym: "$", base: 29710, spouse: 10394,
      child: 4449, school: 13502, travel: 2000, season: { kind: "none", days: 0 } },
    ireland: { name: "Ireland", cur: "EUR", sym: "€", monthly: 1000, capMonths: 12,
      season: { kind: "statements", months: 6 } }
  };

  /* Indicative planning rates (home currency per 1 unit of destination
     currency). Deliberately editable in the UI and labelled as planning
     rates, never as live rates. */
  var RATES = {
    EUR: { PKR: 327, INR: 105.5, BDT: 142, NGN: 1690, USD: 1.16 },
    GBP: { PKR: 376, INR: 121, BDT: 163, NGN: 1940, USD: 1.34 },
    CAD: { PKR: 199, INR: 64, BDT: 86, NGN: 1030, USD: 0.71 },
    AUD: { PKR: 184, INR: 59, BDT: 80, NGN: 950, USD: 0.65 }
  };

  function money(x) { return Math.round(x); }

  function computeFunds(destKey, o) {
    var d = DEST[destKey];
    if (!d) return null;
    var months = Math.max(1, Math.min(48, o.months || 12));
    var spouse = !!o.spouse, children = Math.max(0, o.children || 0);
    var schoolChildren = Math.max(0, Math.min(children, o.schoolChildren || 0));
    var tuition = Math.max(0, o.tuition || 0);
    var lines = [], living = 0, dep = 0;

    if (destKey === "canada") {
      var size = 1 + (spouse ? 1 : 0) + children;
      living = size <= 7 ? d.table[size] : d.table[7] + d.extraPer * (size - 7);
      lines.push(["Living costs — family of " + size + " (IRCC table, first year)", living]);
    } else if (destKey === "uk") {
      var tier = d.tiers[o.tier === "outside" ? "outside" : "london"];
      var m = Math.min(months, d.capMonths);
      living = tier.monthly * m;
      lines.push(["Your living costs — " + tier.label + ", " + m + " month" + (m > 1 ? "s" : "") + " at £" + tier.monthly, living]);
      var depCount = (spouse ? 1 : 0) + children;
      if (depCount > 0) {
        dep = tier.depMonthly * m * depCount;
        lines.push(["Dependants — " + depCount + " × £" + tier.depMonthly + " × " + m + " months", dep]);
      }
    } else if (destKey === "australia") {
      var frac = Math.min(months, 12) / 12;
      living = d.base * frac;
      lines.push(["Your living costs — 12-month figure A$29,710" + (months < 12 ? ", pro-rata for " + months + " months" : ""), money(living)]);
      if (spouse) { dep += d.spouse * frac; lines.push(["Partner living costs", money(d.spouse * frac)]); }
      if (children > 0) { dep += d.child * children * frac; lines.push(["Children — " + children + " × A$" + d.child, money(d.child * children * frac)]); }
      if (schoolChildren > 0) { dep += d.school * schoolChildren * frac; lines.push(["School costs — " + schoolChildren + " × A$" + d.school, money(d.school * schoolChildren * frac)]); }
      var people = 1 + (spouse ? 1 : 0) + children;
      dep += d.travel * people;
      lines.push(["Travel costs — " + people + " × A$2,000 (the figure Home Affairs uses in its examples)", d.travel * people]);
    } else {
      var mm = Math.min(months, d.capMonths);
      living = d.monthly * mm;
      lines.push(["Living costs — " + mm + " month" + (mm > 1 ? "s" : "") + " at " + d.sym + d.monthly, living]);
      if (spouse || children > 0) {
        lines.push(["Dependants", 0]);
      }
    }
    if (tuition > 0) lines.push(["First-year tuition (the amount you entered)", tuition]);
    var total = money(living) + money(dep) + tuition;
    if (destKey === "germany" || destKey === "france" || destKey === "ireland") {
      if (spouse || children > 0) total = money(living) + tuition; // dependant line is guidance-only
    }
    return { dest: d, lines: lines, total: total, months: months };
  }

  function addDays(iso, days) {
    var t = new Date(iso + "T00:00:00Z"); t.setUTCDate(t.getUTCDate() + days);
    return t.toISOString().slice(0, 10);
  }
  function addMonths(iso, months) {
    var t = new Date(iso + "T00:00:00Z"); t.setUTCMonth(t.getUTCMonth() + months);
    return t.toISOString().slice(0, 10);
  }
  function fmt(iso) {
    var t = new Date(iso + "T00:00:00Z");
    return t.toLocaleDateString("en-GB", { day: "numeric", month: "long", year: "numeric", timeZone: "UTC" });
  }

  function seasoning(destKey, applyISO) {
    var d = DEST[destKey];
    if (!d || !applyISO) return null;
    var s = d.season;
    if (s.kind === "uk28") {
      return { kind: s.kind, headline: "Money in by " + fmt(addDays(applyISO, -28)),
        text: "The UK rule: the full amount must sit in the account for 28 days in a row, and the closing balance on your statement must be dated within 31 days before you apply (between " + fmt(addDays(applyISO, -31)) + " and " + fmt(applyISO) + "). One dip below the amount restarts the 28 days." };
    }
    if (s.kind === "statements") {
      return { kind: s.kind, headline: "Statements must reach back to " + fmt(addMonths(applyISO, -s.months)),
        text: d.name + " looks at your last " + s.months + " months of bank statements. The money story must already be visible from " + fmt(addMonths(applyISO, -s.months)) + " — a large unexplained deposit inside that window is the classic refusal trigger, so any big deposit needs a paper trail (sale deed, gift deed, loan letter)." };
    }
    if (s.kind === "blocked") {
      return { kind: s.kind, headline: "No seasoning rule — but the money moves first",
        text: "Germany has no 28-day rule. Instead the full blocked amount (€11,904) must be paid into the blocked account and the blocking confirmation issued before your visa appointment. Work backwards from the appointment, not the course start: provider setup plus the international transfer takes days to weeks." };
    }
    return { kind: "none", headline: "No fixed holding period",
      text: d.name + " sets no fixed number of days the money must sit in the account. Officers instead judge genuine access and the source of the funds — money that appears the week before, with no explanation, invites exactly the questions you do not want." };
  }

  var api = { DEST: DEST, RATES: RATES, computeFunds: computeFunds, seasoning: seasoning, fmt: fmt, addDays: addDays, addMonths: addMonths };
  if (typeof module !== "undefined" && module.exports) { module.exports = api; return; }

  function el(id) { return document.getElementById(id); }
  function fmtMoney(sym, x) { return sym + Math.round(x).toLocaleString("en-US"); }

  function renderCalc() {
    var dest = el("fp-dest").value;
    var o = {
      months: parseInt(el("fp-months").value, 10) || 12,
      tier: el("fp-tier") ? el("fp-tier").value : "london",
      spouse: el("fp-spouse").checked,
      children: parseInt(el("fp-children").value, 10) || 0,
      schoolChildren: parseInt(el("fp-school").value, 10) || 0,
      tuition: parseFloat(el("fp-tuition").value) || 0
    };
    var r = computeFunds(dest, o);
    var out = el("fp-result");
    if (!r) { out.innerHTML = ""; return; }
    var html = '<table class="data"><tbody>';
    r.lines.forEach(function (l) {
      if (l[1] === 0 && l[0] === "Dependants") {
        html += "<tr><td>Dependants</td><td>See the note below — this destination proves dependant money its own way</td></tr>";
      } else {
        html += "<tr><td>" + l[0] + "</td><td><strong>" + fmtMoney(r.dest.sym, l[1]) + "</strong></td></tr>";
      }
    });
    html += "</tbody></table>";
    html += '<p class="big-figure">Total to show: ' + fmtMoney(r.dest.sym, r.total) + "</p>";
    var home = el("fp-home").value;
    var rate = parseFloat(el("fp-rate").value) || 0;
    if (rate > 0) {
      html += '<p class="big-figure">≈ ' + home + " " + Math.round(r.total * rate).toLocaleString("en-US") + "</p>";
      html += '<p class="small">Converted at the planning rate you set (1 ' + r.dest.cur + " = " + rate + " " + home + "). Planning rate only — check today\u2019s real rate before you rely on the figure.</p>";
    }
    if (dest === "germany") html += '<p class="small">Germany proves the first year only: €992 a month, €11,904 for 12 months. A longer course is re-proven at residence-permit renewal. A spouse joining you needs their own livelihood proof on top — embassies commonly look for a further €992 a month equivalent; confirm the exact ask with your German mission.</p>';
    if (dest === "france") html += '<p class="small">France: €877.50 a month since 1 August 2026 (47% of the gross SMIC — the figure now moves with the minimum wage). Family members are not covered by the student figure; a spouse normally comes on their own status.</p>';
    if (dest === "ireland") html += '<p class="small">Ireland: €12,000 a year for living costs, on top of tuition, evidenced with six months of bank statements.</p>';
    if (dest === "canada") html += '<p class="small">Canada: IRCC figures from 1 September 2026, for all provinces except Quebec (Quebec sets its own amounts). Tuition and travel come on top of the living figure.</p>';
    if (dest === "australia") html += '<p class="small">Australia: amounts in force since 10 May 2024. Note that since 2 October 2026 most students can no longer include family members at all — see the Family Rights Atlas link in the footer topics. First-year course fees come on top.</p>';
    html += '<p class="fine-note">Figures checked 5 December 2026 against official sources. This is a planning calculator, not immigration advice — your visa office\u2019s figure on the day you apply is the one that counts.</p>';
    out.innerHTML = html;
  }

  function renderSeason() {
    var dest = el("fs-dest").value;
    var date = el("fs-date").value;
    var out = el("fs-result");
    var r = seasoning(dest, date);
    if (!r) { out.innerHTML = '<p class="small">Pick a destination and your planned application date.</p>'; return; }
    out.innerHTML = '<div class="route-banner route-apostille">' + r.headline + "</div><p>" + r.text + "</p>";
  }

  function syncDest() {
    var dest = el("fp-dest").value;
    var d = DEST[dest];
    el("fp-tier-row").style.display = dest === "uk" ? "" : "none";
    el("fp-school-row").style.display = dest === "australia" ? "" : "none";
    var home = el("fp-home").value;
    el("fp-rate").value = (RATES[d.cur] && RATES[d.cur][home]) || "";
    el("fp-rate-label").textContent = "Planning rate: 1 " + d.cur + " = ";
    renderCalc();
  }

  document.addEventListener("DOMContentLoaded", function () {
    if (el("fp-dest")) {
      ["fp-dest", "fp-months", "fp-tier", "fp-children", "fp-school", "fp-tuition", "fp-home", "fp-rate"].forEach(function (id) {
        el(id).addEventListener("input", id === "fp-dest" || id === "fp-home" ? syncDest : renderCalc);
        el(id).addEventListener("change", id === "fp-dest" || id === "fp-home" ? syncDest : renderCalc);
      });
      el("fp-spouse").addEventListener("change", renderCalc);
      syncDest();
    }
    if (el("fs-dest")) {
      var today = new Date(); today.setUTCDate(today.getUTCDate() + 60);
      el("fs-date").value = today.toISOString().slice(0, 10);
      ["fs-dest", "fs-date"].forEach(function (id) {
        el(id).addEventListener("input", renderSeason);
        el(id).addEventListener("change", renderSeason);
      });
      renderSeason();
    }
  });
})();
