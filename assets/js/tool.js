/* FundsProof — proof-of-funds calculator + seasoning planner.
   Pure logic exported for headless tests; DOM wiring in the browser only.
   Figures checked 5 Dec 2026: Germany BAfoG-linked rate, IRCC table
   (1 Sep 2026), UK HC 584 rates (30 Nov 2026), France Decree 2026-526,
   Australia LIN 19/198 amounts, Irish Immigration guidance, IND study
   amounts 2026, MAECI Italy €10,179.85 (AY 2026/27–2027/28), INZ NZ$20,000,
   Migrationsverket SEK 10,656/mo (2026), Spain 100% IPREM (€600/mo). */
(function () {
  "use strict";

  var DEST = {
    germany: { name: "Germany", cur: "EUR", sym: "€", monthly: 992, capMonths: 12,
      season: { kind: "blocked", days: 0 } },
    canada: { name: "Canada", cur: "CAD", sym: "$",
      table: { 1: 23448, 2: 29192, 3: 35888, 4: 43572, 5: 49419, 6: 55736, 7: 62054 }, extraPer: 6318,
      season: { kind: "statements", months: 6 } },
    uk: { name: "United Kingdom", cur: "GBP", sym: "£",
      tiers: { london: { label: "London", monthly: 1570, depMonthly: 845 },
               outside: { label: "Outside London", monthly: 1203, depMonthly: 680 } },
      capMonths: 9, season: { kind: "uk28", days: 28 } },
    france: { name: "France", cur: "EUR", sym: "€", monthly: 877.50, capMonths: 12,
      season: { kind: "statements", months: 3 } },
    australia: { name: "Australia", cur: "AUD", sym: "$", base: 29710, spouse: 10394,
      child: 4449, school: 13502, travel: 2000, season: { kind: "none", days: 0 } },
    ireland: { name: "Ireland", cur: "EUR", sym: "€", capMonths: 12,
      season: { kind: "statements", months: 6 } },
    netherlands: { name: "Netherlands", cur: "EUR", sym: "€", monthly: 1130.77, capMonths: 12,
      season: { kind: "none", days: 0 } },
    spain: { name: "Spain", cur: "EUR", sym: "€", monthly: 600, capMonths: 12,
      firstDepMonthly: 450, extraDepMonthly: 300,
      season: { kind: "none", days: 0 } },
    italy: { name: "Italy", cur: "EUR", sym: "€", annual: 10179.85, capMonths: 12,
      season: { kind: "none", days: 0 } },
    newzealand: { name: "New Zealand", cur: "NZD", sym: "NZ$", annual: 20000, capMonths: 12,
      season: { kind: "none", days: 0 } },
    sweden: { name: "Sweden", cur: "SEK", sym: "kr", monthly: 10656,
      spouseMonthly: 4440, childMonthly: 2664,
      season: { kind: "none", days: 0 } }
  };

  /* Indicative planning rates (home currency per 1 unit of destination
     currency). Deliberately editable in the UI and labelled as planning
     rates, never as live rates. */
  var RATES = {
    EUR: { PKR: 327, INR: 105.5, BDT: 142, NGN: 1690, USD: 1.16 },
    GBP: { PKR: 376, INR: 121, BDT: 163, NGN: 1940, USD: 1.34 },
    CAD: { PKR: 199, INR: 64, BDT: 86, NGN: 1030, USD: 0.71 },
    AUD: { PKR: 184, INR: 59, BDT: 80, NGN: 950, USD: 0.65 },
    /* NZD and SEK rows derived 5 Dec 2026 from the ExchangeRate-API open
       endpoint (open.er-api.com, USD base, updated 5 Dec 2026 00:02 UTC)
       cross rates, rounded. Same editable-planning-rate status as above. */
    NZD: { PKR: 149, INR: 50, BDT: 67, NGN: 737, USD: 0.54 },
    SEK: { PKR: 26.6, INR: 9, BDT: 12, NGN: 132, USD: 0.096 }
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
      var deposit = Math.max(0, o.deposit || 0);
      if (deposit > 0) {
        var ded = Math.min(deposit, 1570);
        dep -= ded;
        lines.push(["Less accommodation deposit paid to your university (deduction capped at £1,570)", -ded]);
      }
    } else if (destKey === "spain") {
      var sm = Math.min(months, d.capMonths);
      living = d.monthly * sm;
      lines.push(["Living costs — " + sm + " month" + (sm > 1 ? "s" : "") + " at €600 (100% of IPREM)", living]);
      var sDeps = (spouse ? 1 : 0) + children;
      if (sDeps > 0) {
        dep = d.firstDepMonthly * sm + d.extraDepMonthly * sm * (sDeps - 1);
        lines.push(["Family members — first at €450/month (75% of IPREM), each further at €300/month (50%)", dep]);
      }
    } else if (destKey === "sweden") {
      living = d.monthly * months;
      lines.push(["Living costs — " + months + " month" + (months > 1 ? "s" : "") + " at SEK 10,656 (2026 maintenance requirement, full permit period)", living]);
      if (spouse) { dep += d.spouseMonthly * months; lines.push(["Spouse / partner — SEK 4,440 × " + months + " months", d.spouseMonthly * months]); }
      if (children > 0) { dep += d.childMonthly * children * months; lines.push(["Children — " + children + " × SEK 2,664 × " + months + " months", d.childMonthly * children * months]); }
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
    } else if (destKey === "ireland") {
      /* Irish Immigration (checked 11 Dec 2026): courses over 8 months need
         immediate access to at least €10,000 for the academic year; courses
         of 8 months or less need €833/month or €6,665 in total, whichever
         is the lesser. */
      if (months <= 8) {
        living = Math.min(833 * months, 6665);
        lines.push(["Living costs \u2014 " + months + " month" + (months > 1 ? "s" : "") + " at \u20ac833 (capped at \u20ac6,665 for courses of 8 months or less)", living]);
      } else {
        living = 10000;
        lines.push(["Living costs \u2014 \u20ac10,000 for the academic year (course over 8 months)", living]);
      }
      if (spouse || children > 0) lines.push(["Dependants", 0]);
    } else if (d.annual) {
      var am = Math.min(months, d.capMonths);
      living = d.annual * am / 12;
      lines.push(["Living costs — annual figure " + d.sym + d.annual.toLocaleString("en-US") + (am < 12 ? ", pro-rata for " + am + " months" : " (12 months)"), money(living)]);
      if (spouse || children > 0) {
        lines.push(["Dependants", 0]);
      }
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
        text: "The UK rule: the full amount must sit in the account for 28 days in a row, and the closing balance on your statement must be dated within 31 days before you apply (between " + fmt(addDays(applyISO, -31)) + " and " + fmt(applyISO) + "). One dip below the amount restarts the 28 days.",
        dates: { apply: applyISO, deposit: addDays(applyISO, -28), seasoned: applyISO,
          statement: applyISO, windowStart: addDays(applyISO, -31) } };
    }
    if (s.kind === "statements") {
      return { kind: s.kind, headline: "Statements must reach back to " + fmt(addMonths(applyISO, -s.months)),
        text: d.name + " looks at your last " + s.months + " months of bank statements. The money story must already be visible from " + fmt(addMonths(applyISO, -s.months)) + " — a large unexplained deposit inside that window is the classic refusal trigger, so any big deposit needs a paper trail (sale deed, gift deed, loan letter).",
        dates: { apply: applyISO, deposit: addMonths(applyISO, -s.months), seasoned: applyISO,
          statement: applyISO } };
    }
    if (s.kind === "blocked") {
      return { kind: s.kind, headline: "No seasoning rule — but the money moves first",
        text: "Germany has no 28-day rule. Instead the full blocked amount (€11,904) must be paid into the blocked account and the blocking confirmation issued before your visa appointment. Work backwards from the appointment, not the course start: provider setup plus the international transfer takes days to weeks.",
        dates: { apply: applyISO, deposit: null, seasoned: null, statement: null } };
    }
    return { kind: "none", headline: "No fixed holding period",
      text: d.name + " sets no fixed number of days the money must sit in the account. Officers instead judge genuine access and the source of the funds — money that appears the week before, with no explanation, invites exactly the questions you do not want.",
      dates: { apply: applyISO, deposit: null, seasoned: null, statement: null } };
  }

  function fmtMoneyStr(sym, x) { return sym + Math.round(x).toLocaleString("en-US"); }

  function dayMs(iso) { var t = Date.parse(iso + "T00:00:00Z"); return isNaN(t) ? null : t; }

  /* Presentation model for the seasoning timeline. Consumes ONLY the date
     outputs seasoning() itself produced and stored with the plan — no date
     is computed here; this function only positions stored dates (and the
     visitor's own "today") along the stored span. */
  function timelineModel(season, todayISO) {
    if (!season || !season.dates || !season.dates.deposit || !season.dates.statement) return null;
    var start = dayMs(season.dates.deposit), end = dayMs(season.dates.statement);
    if (start === null || end === null || end < start) return null;
    function pct(iso) {
      var t = dayMs(iso);
      if (t === null) return null;
      if (end === start) return 100;
      var p = (t - start) / (end - start) * 100;
      return Math.max(0, Math.min(100, Math.round(p * 10) / 10));
    }
    var labels = season.kind === "uk28"
      ? { deposit: "Money in by", seasoned: "Seasoning complete — 28 days held", statement: "Statement ready — apply by" }
      : { deposit: "Money story visible from", seasoned: "Seasoning complete — statement window covered", statement: "Statements ready — apply by" };
    return {
      points: [
        { key: "deposit", label: labels.deposit, iso: season.dates.deposit, pct: pct(season.dates.deposit) },
        { key: "seasoned", label: labels.seasoned, iso: season.dates.seasoned, pct: pct(season.dates.seasoned) },
        { key: "statement", label: labels.statement, iso: season.dates.statement, pct: pct(season.dates.statement) }
      ],
      todayISO: todayISO || null,
      todayPct: todayISO ? pct(todayISO) : null
    };
  }

  /* Statement checklist built from the saved plan's own stored outputs:
     the seasoning window dates seasoning() produced, the plan's own total
     and its first stored line. No figure or date is created here. */
  function statementChecklist(p) {
    var items = [];
    if (p.season && p.season.dates && p.season.dates.deposit && p.season.dates.statement) {
      items.push("Bank statement covers the full seasoning window — " + fmt(p.season.dates.deposit) + " to " + fmt(p.season.dates.statement));
    } else if (p.season && p.season.headline) {
      items.push("Bank statement covers the full seasoning window for " + p.destName + " — " + p.season.headline);
    } else {
      items.push("Bank statement covers the full seasoning window for " + p.destName + " — run the seasoning planner to get your dates");
    }
    var firstLine = p.lines && p.lines.length ? p.lines[0][0] : "";
    items.push("Balance never dropped below " + fmtMoneyStr(p.sym, p.total) + " on any day in the window — the total to show on this plan" + (firstLine ? ", covering: " + firstLine : ""));
    items.push("Account holder name matches the name on the visa application");
    return items;
  }


  function shortfall(total, have) {
    if (have === null || have === undefined || have === "" || isNaN(Number(have))) return null;
    var h = Math.max(0, Number(have));
    return { have: h, need: total, gap: Math.max(0, total - h), surplus: Math.max(0, h - total), pct: total > 0 ? Math.max(0, Math.min(100, h / total * 100)) : 100 };
  }
  var QUEBEC_SINGLE = 24617;
  var QUEBEC_NOTE = "Quebec: Quebec uses its own amounts through MIFI — CAD 24,617 for one person from 1 January 2026. Dependant amounts differ from the IRCC table; check the official Quebec source.";
  function resolveDownloadPlan(saved, current) { return saved || current; }
  function isSavedDownload(saved, current) { return !!saved; }
  /* USA F-1: no national figure \u2014 the I-20 first-year total, minus
     documented school funding, is the amount to show as ready funds. */
  function i20Gap(i20Total, schoolFunding, available) {
    var total = Math.max(0, Number(i20Total) || 0);
    var funding = Math.min(total, Math.max(0, Number(schoolFunding) || 0));
    var need = total - funding;
    var have = (available === null || available === undefined || available === "" || isNaN(Number(available))) ? null : Math.max(0, Number(available));
    return { total: total, funding: funding, need: need, have: have,
      gap: have === null ? null : Math.max(0, need - have),
      surplus: have === null ? null : Math.max(0, have - need) };
  }

  var STATEMENT_WINDOWS = {
    uk: "28 consecutive days at or above the full amount, with the statement closing-balance date within 31 days before you apply",
    ireland: "the last 6 months, on headed bank paper (internet printouts only if every page is notarised by the bank with an authenticity letter)",
    canada: "the past 6 months, showing where the money came from",
    france: "commonly the last 3 months (consulates set their own lists)",
    germany: "no statement window \u2014 the blocking confirmation for the blocked account is the core proof",
    australia: "no fixed window \u2014 evidence of genuine access and the source of the funds",
    netherlands: "no fixed window \u2014 evidence the IND study norm amount is genuinely available",
    spain: "your consulate's own list (several ask for 6 months, others 3)",
    italy: "no fixed window \u2014 account activity showing lawful, traceable family finances",
    newzealand: "no fixed window \u2014 funds from a source Immigration New Zealand can confirm",
    sweden: "no fixed window \u2014 maintenance covered for the whole permit period",
    usa: "no federal window \u2014 statements matching the first-year total on your Form I-20"
  };
  var CHECKLIST_DESTS = { uk: "United Kingdom", ireland: "Ireland", canada: "Canada", france: "France",
    germany: "Germany", australia: "Australia", netherlands: "Netherlands", spain: "Spain",
    italy: "Italy", newzealand: "New Zealand", sweden: "Sweden", usa: "United States (F-1)" };

  /* Bank-statement checklist from the visitor's own choices. Organises
     genuine documents only \u2014 it never creates or alters a statement. */
  function buildChecklist(o) {
    o = o || {};
    var dest = CHECKLIST_DESTS[o.dest] ? o.dest : "uk";
    var items = [];
    items.push("Genuine bank-issued statement(s) for " + CHECKLIST_DESTS[dest] + " covering: " + STATEMENT_WINDOWS[dest]);
    items.push("Account holder name, account number, bank name and currency visible on every statement");
    if (o.amount) items.push("Balance at or above " + o.amount + " on every day of the required window \u2014 no dips below the line");
    else items.push("Balance at or above your required total on every day of the required window \u2014 no dips below the line (run the FundsProof calculator for your figure)");
    if (o.sponsor) {
      items.push("Sponsor's signed letter: relationship to you, amount of support, and for how long");
      items.push("Proof of relationship (birth/marriage certificate or family registration document)");
      items.push("Sponsor's own bank statements for the same window, plus income proof (employer letter and recent payslips, or business registration and tax documents)");
      items.push("Sponsor's identity document copy");
    }
    if (o.largeDeposit) items.push("Paper trail for every large or irregular deposit: sale deed, gift deed, loan letter or savings record showing where the money came from");
    if (o.loan) items.push("Education loan sanction letter from the bank, stating amount and that it covers tuition/living costs");
    if (o.scholarship) items.push("Scholarship award letter stating amount, duration and what it covers");
    items.push("Certified English translation of any document not in English (or the destination's accepted language)");
    items.push("Never edit, retype or 'fix' a bank statement \u2014 submit only documents your bank itself issued; an altered statement can end the application and future ones");
    return items;
  }

  var api = { DEST: DEST, RATES: RATES, computeFunds: computeFunds, seasoning: seasoning, fmt: fmt, addDays: addDays, addMonths: addMonths, timelineModel: timelineModel, statementChecklist: statementChecklist, fmtMoneyStr: fmtMoneyStr, shortfall: shortfall, QUEBEC_SINGLE: QUEBEC_SINGLE, QUEBEC_NOTE: QUEBEC_NOTE, resolveDownloadPlan: resolveDownloadPlan, isSavedDownload: isSavedDownload, i20Gap: i20Gap, buildChecklist: buildChecklist };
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
      deposit: el("fp-deposit") ? parseFloat(el("fp-deposit").value) || 0 : 0,
      tuition: parseFloat(el("fp-tuition").value) || 0,
      have: el("fp-have") ? parseFloat(el("fp-have").value) : NaN
    };
    var r = computeFunds(dest, o);
    var out = el("fp-result");
    if (!r) { out.innerHTML = ""; return; }
    var html = '<div class="table-wrap"><table class="data"><tbody>';
    r.lines.forEach(function (l) {
      if (l[1] === 0 && l[0] === "Dependants") {
        html += "<tr><td>Dependants</td><td>See the note below — this destination proves dependant money its own way</td></tr>";
      } else {
        html += "<tr><td>" + l[0] + "</td><td><strong>" + fmtMoney(r.dest.sym, l[1]) + "</strong></td></tr>";
      }
    });
    html += "</tbody></table></div>";
    html += '<p class="big-figure">Total to show: ' + fmtMoney(r.dest.sym, r.total) + "</p>";
    html += '<p class="small">Course length used: ' + r.months + ' month' + (r.months > 1 ? 's' : '') + '</p>';
    var sf = shortfall(r.total, o.have);
    if (sf) {
      html += '<div class="have-bar-wrap"><div class="have-bar" style="width:' + sf.pct + '%"></div></div>';
      html += '<p class="small">You have: ' + fmtMoney(r.dest.sym, sf.have) + ' of ' + fmtMoney(r.dest.sym, sf.need) + '</p>';
      if (sf.gap > 0) html += '<p class="big-figure">You still need ' + fmtMoney(r.dest.sym, sf.gap) + ' more</p>';
      else html += '<p class="small">You have ' + fmtMoney(r.dest.sym, sf.surplus) + ' more than the minimum \u2014 keep the buffer; rates move.</p>';
    }
    var home = el("fp-home").value;
    var rate = parseFloat(el("fp-rate").value) || 0;
    if (rate > 0) {
      html += '<p class="big-figure">≈ ' + home + " " + Math.round(r.total * rate).toLocaleString("en-US") + "</p>";
      html += '<p class="small">Converted at the planning rate you set (1 ' + r.dest.cur + " = " + rate + " " + home + "). Planning rate only — check today\u2019s real rate before you rely on the figure.</p>";
    } else {
      html += '<p class="small">Add a planning rate to see the home-currency figure.</p>';
    }
    if (dest === "germany") html += '<p class="small">Opening a blocked account costs provider fees on top of \u20ac11,904 \u2014 e.g. Expatrio \u2248 \u20ac227 and Fintiba \u2248 \u20ac277.80 in the first year (fees checked December 2026; information only, no recommendation). Keep separate arrival cash for the first weeks, because blocked-account payouts start only after arrival and registration.</p>';
    if (dest === "germany") html += '<p class="small">Germany proves the first year only: €992 a month, €11,904 for 12 months. A longer course is re-proven at residence-permit renewal. A spouse joining you needs their own livelihood proof on top — embassies commonly look for a further €992 a month equivalent; confirm the exact ask with your German mission.</p>';
    if (dest === "france") html += '<p class="small">France: €877.50 a month since 1 August 2026 (47% of the gross SMIC — the figure now moves with the minimum wage). Family members are not covered by the student figure; a spouse normally comes on their own status.</p>';
    if (dest === "ireland") html += '<p class="small">Ireland: \u20ac10,000 for the academic year if your course runs over 8 months (\u20ac833 a month, capped at \u20ac6,665, for 8 months or less), on top of tuition, evidenced with six months of bank statements. Family members generally need their own permission \u2014 see the Ireland page.</p>';
    if (dest === "netherlands") html += '<p class="small">Netherlands: the IND study norm for higher education (hbo/university) in 2026 is €1,130.77 a month — €13,569.24 for 12 months. The secondary/vocational (mbo) norm is lower, €928.58 a month. A partner or children need their own separate means on top; the IND publishes financier amounts rather than a simple per-person add-on, so check ind.nl for your family case.</p>';
    if (dest === "spain") html += '<p class="small">Spain: the student figure is 100% of the IPREM — €600 a month in 2026 — with 75% of IPREM (€450) for the first accompanying family member and 50% (€300) for each further one, per the Spanish consulates\u2019 published checklists. Prepaid accommodation for the whole stay can be deducted. Consulates set their own evidence lists; expect recent bank statements.</p>';
    if (dest === "italy" && o.months < 12) html += '<p class="small">Italy publishes an annual amount for the first year of enrolment. If your course is shorter, confirm with your consulate whether a pro-rated amount is accepted before relying on the lower figure.</p>';
    if (dest === "italy") html += '<p class="small">Italy: €10,179.85 a year for university-enrolment visas for the 2026/27 and 2027/28 academic years, per the Italian Foreign Ministry (MAECI). Funds must be lawful and traceable — your own, or family up to the fourth degree of kinship. Other study-visa types use a different table (fixed plus daily amounts), so confirm with your consulate.</p>';
    if (dest === "newzealand") html += '<p class="small">New Zealand: Immigration New Zealand requires NZ$20,000 a year for tertiary study (NZ$1,667 a month for courses under a year), plus tuition and money for outward travel. School-age students (years 1–13) need NZ$17,000 a year. Some applicants are directed to the Funds Transfer Scheme after approval in principle.</p>';
    if (dest === "sweden") html += '<p class="small">Sweden: the Migration Agency maintenance requirement for 2026 applications is SEK 10,656 a month, shown for the whole permit period — unlike most destinations, Sweden does not stop at the first year. Free housing from your institution lowers it by SEK 4,736 a month and free food by SEK 2,960 a month; the calculator uses the standard amounts.</p>';
    if (dest === "canada") html += '<p class="small">Canada: IRCC figures from 1 September 2026, for all provinces except Quebec (Quebec sets its own amounts). Tuition and travel come on top of the living figure. IRCC sets a first-year figure \u2014 a longer course does not raise the amount to show for year one.</p><p class="small"><strong>Studying in Quebec?</strong> Quebec uses its own amounts through MIFI \u2014 CAD 24,617 for one person from 1 January 2026, and dependant amounts differ. See the <a href="https://www.quebec.ca/en/education/study-quebec/required-conditions/costs-studies" target="_blank" rel="noopener">official Quebec source</a>.</p>';
    if (dest === "australia") html += '<p class="small">Australia: amounts in force since 10 May 2024. Note that since 2 October 2026 most students can no longer include family members at all — see the Family Rights Atlas link in the footer topics. First-year course fees come on top.</p>';
    html += '<p class="fine-note">Figures checked 5 December 2026 against official sources. This is a planning calculator, not immigration advice — your visa office\u2019s figure on the day you apply is the one that counts.</p>';
    out.innerHTML = html;
  }

  function renderApplyHint() {
    var hint = el("fp-apply-hint");
    if (!hint) return;
    var dEl = el("fp-apply-date");
    if (!dEl || !dEl.value) { hint.textContent = ""; return; }
    var sr = seasoning(el("fp-dest").value, dEl.value);
    hint.textContent = sr ? ("Money must be in by: " + sr.headline) : "";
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
    if (el("fp-deposit-row")) el("fp-deposit-row").style.display = dest === "uk" ? "" : "none";
    el("fp-school-row").style.display = dest === "australia" ? "" : "none";
    var home = el("fp-home").value;
    el("fp-rate").value = (RATES[d.cur] && RATES[d.cur][home]) || "";
    el("fp-rate-label").textContent = "Planning rate: 1 " + d.cur + " = ";
    renderCalc();
  }

  /* ---- Saved funds plan (device-only, localStorage) ----
     Stores only the user's own inputs and the outputs computeFunds()
     already produced for them — no figure is created or altered here. */
  var PLAN_KEY = "fp_saved_plan_v1";
  var SMARTLINK_URL = "https://araplhn.org/4/ca97e425e17595dd5180cf6df5787025";
  var SMARTLINK_FLAG = "fp_smartlink_shown";

  function currentInputs() {
    return {
      months: parseInt(el("fp-months").value, 10) || 12,
      tier: el("fp-tier") ? el("fp-tier").value : "london",
      spouse: el("fp-spouse").checked,
      children: parseInt(el("fp-children").value, 10) || 0,
      schoolChildren: parseInt(el("fp-school").value, 10) || 0,
      deposit: el("fp-deposit") ? parseFloat(el("fp-deposit").value) || 0 : 0,
      tuition: parseFloat(el("fp-tuition").value) || 0,
      have: el("fp-have") ? parseFloat(el("fp-have").value) : NaN
    };
  }

  function snapshotPlan() {
    var dest = el("fp-dest").value;
    var o = currentInputs();
    var r = computeFunds(dest, o);
    if (!r) return null;
    var home = el("fp-home").value;
    var rate = parseFloat(el("fp-rate").value) || 0;
    /* The seasoning engine's own outputs for the planned application date,
       stored verbatim (headline, text and its own date outputs) — the
       timeline and statement checklist present these, never recompute them. */
    var season = null;
    var applyEl = el("fp-apply-date");
    if (applyEl && applyEl.value) {
      var sr = seasoning(dest, applyEl.value);
      if (sr) season = { applyISO: applyEl.value, kind: sr.kind, headline: sr.headline, text: sr.text, dates: sr.dates };
    }
    return {
      dest: dest, destName: r.dest.name, sym: r.dest.sym, cur: r.dest.cur,
      inputs: { months: o.months, tier: o.tier, spouse: o.spouse, children: o.children,
        schoolChildren: o.schoolChildren, deposit: o.deposit, tuition: o.tuition,
        home: home, rate: rate, have: (o.have === "" || o.have === undefined || isNaN(Number(o.have))) ? null : Number(o.have) },
      lines: r.lines, total: r.total,
      homeTotal: rate > 0 ? Math.round(r.total * rate) : null,
      savedOn: new Date().toISOString().slice(0, 10),
      season: season,
      checks: {},
      stmtChecks: {}
    };
  }

  function loadPlan() {
    try {
      var p = JSON.parse(localStorage.getItem(PLAN_KEY));
      return p && p.lines && typeof p.total === "number" ? p : null;
    } catch (e) { return null; }
  }
  function storePlan(p) { try { localStorage.setItem(PLAN_KEY, JSON.stringify(p)); } catch (e) {} }

  function checklistItems(p) {
    var items = p.lines.map(function (l) {
      if (l[1] === 0 && l[0] === "Dependants") {
        return "Dependants — see the destination note under the calculator for how this destination proves dependant money";
      }
      return l[0] + ": " + fmtMoney(p.sym, l[1]);
    });
    items.push("Total to show: " + fmtMoney(p.sym, p.total));
    items.push("Get your money-in date: run the seasoning planner for " + p.destName);
    return items;
  }

  function renderPlan() {
    var panel = el("fp-plan");
    if (!panel) return;
    var p = loadPlan();
    if (!p) { panel.innerHTML = ""; return; }
    var html = "<h3>Your saved plan — " + p.destName + "</h3>";
    html += '<p class="big-figure">Total to show: ' + fmtMoney(p.sym, p.total) + "</p>";
    if (p.homeTotal) {
      html += '<p class="small">\u2248 ' + p.inputs.home + " " + p.homeTotal.toLocaleString("en-US") +
        " at the planning rate saved with this plan (1 " + p.cur + " = " + p.inputs.rate + " " + p.inputs.home +
        "). Planning rate only \u2014 check today\u2019s real rate before you rely on the figure.</p>";
    }
    if (p.inputs && p.inputs.have !== null && p.inputs.have !== undefined) {
      var psf = shortfall(p.total, p.inputs.have);
      if (psf) {
        html += '<p class="small">You have: ' + fmtMoney(p.sym, psf.have) + '</p>';
        if (psf.gap > 0) html += '<p class="small">You still need ' + fmtMoney(p.sym, psf.gap) + ' more</p>';
        else html += '<p class="small">You have ' + fmtMoney(p.sym, psf.surplus) + ' more than the minimum \u2014 keep the buffer; rates move.</p>';
      }
    }
    html += '<p class="small">Saved on this device on ' + p.savedOn +
      ". Stored only in this browser \u2014 clearing browser data deletes it.</p><ul>";
    checklistItems(p).forEach(function (t, i) {
      html += '<li><label><input type="checkbox" data-check="' + i + '"' + (p.checks[i] ? " checked" : "") +
        "><span>" + t + "</span></label></li>";
    });
    html += "</ul>";
    var todayISO = new Date().toISOString().slice(0, 10);
    var tm = timelineModel(p.season, todayISO);
    if (tm) {
      html += '<h4>Your seasoning timeline</h4><div class="timeline" role="img" aria-label="Seasoning timeline from ' +
        fmt(tm.points[0].iso) + " to " + fmt(tm.points[2].iso) + '">';
      if (tm.todayPct !== null) html += '<div class="timeline-fill" style="width:' + tm.todayPct + '%"></div>';
      tm.points.forEach(function (pt) {
        html += '<span class="tl-point" style="left:' + pt.pct + '%" title="' + pt.label + ": " + fmt(pt.iso) + '"></span>';
      });
      if (tm.todayPct !== null) html += '<span class="tl-today" style="left:' + tm.todayPct + '%"><span>Today</span></span>';
      html += '</div><ul class="tl-dates">';
      tm.points.forEach(function (pt) {
        html += "<li><strong>" + pt.label + ":</strong> " + fmt(pt.iso) + "</li>";
      });
      html += "<li><strong>Today:</strong> " + fmt(todayISO) + "</li></ul>";
    } else if (p.season && p.season.headline) {
      html += '<h4>Your seasoning timeline</h4><p class="small">' + p.season.headline + "</p>";
    }
    if (!p.stmtChecks) p.stmtChecks = {};
    html += "<h4>Statement checklist</h4><ul>";
    statementChecklist(p).forEach(function (t, i) {
      html += '<li><label><input type="checkbox" data-stmt="' + i + '"' + (p.stmtChecks[i] ? " checked" : "") +
        "><span>" + t + "</span></label></li>";
    });
    html += '</ul><p class="small">Guidance only, not immigration or financial advice — the requirements your visa office applies on the day you submit are the ones that count.</p>';
    html += '<div class="plan-actions"><button type="button" class="btn" id="fp-restore">Restore these inputs</button>' +
      '<button type="button" class="btn btn-ghost" id="fp-clear">Delete saved plan</button></div>';
    panel.innerHTML = html;
    panel.querySelectorAll("[data-check]").forEach(function (cb) {
      cb.addEventListener("change", function () {
        var cur = loadPlan();
        if (!cur) return;
        cur.checks[cb.getAttribute("data-check")] = cb.checked;
        storePlan(cur);
      });
    });
    panel.querySelectorAll("[data-stmt]").forEach(function (cb) {
      cb.addEventListener("change", function () {
        var cur = loadPlan();
        if (!cur) return;
        if (!cur.stmtChecks) cur.stmtChecks = {};
        cur.stmtChecks[cb.getAttribute("data-stmt")] = cb.checked;
        storePlan(cur);
      });
    });
    el("fp-restore").addEventListener("click", restorePlan);
    el("fp-clear").addEventListener("click", function () {
      try { localStorage.removeItem(PLAN_KEY); } catch (e) {}
      renderPlan();
    });
  }

  function restorePlan() {
    var p = loadPlan();
    if (!p) return;
    el("fp-dest").value = p.dest;
    el("fp-months").value = p.inputs.months;
    if (el("fp-tier")) el("fp-tier").value = p.inputs.tier || "london";
    el("fp-spouse").checked = !!p.inputs.spouse;
    el("fp-children").value = p.inputs.children;
    if (el("fp-school")) el("fp-school").value = p.inputs.schoolChildren;
    if (el("fp-deposit")) el("fp-deposit").value = p.inputs.deposit;
    el("fp-tuition").value = p.inputs.tuition;
    if (el("fp-have")) el("fp-have").value = (p.inputs.have === null || p.inputs.have === undefined) ? "" : p.inputs.have;
    el("fp-home").value = p.inputs.home || "PKR";
    if (el("fp-apply-date")) el("fp-apply-date").value = p.season && p.season.applyISO ? p.season.applyISO : "";
    syncDest();
    if (p.inputs.rate) { el("fp-rate").value = p.inputs.rate; renderCalc(); }
  }

  function planText(p, isSaved) {
    var out = [isSaved ? "FundsProof \u2014 my saved proof-of-funds plan" : "FundsProof \u2014 current on-screen figures (not a saved plan)", "Destination: " + p.destName, ""];
    p.lines.forEach(function (l) {
      if (l[1] === 0 && l[0] === "Dependants") {
        out.push("Dependants: see the destination note on fundsproof.pages.dev for how this destination proves dependant money");
      } else {
        out.push(l[0] + ": " + fmtMoney(p.sym, l[1]));
      }
    });
    out.push("", "Total to show: " + fmtMoney(p.sym, p.total));
    if (p.inputs && p.inputs.have !== null && p.inputs.have !== undefined) {
      var tsf = shortfall(p.total, p.inputs.have);
      if (tsf) {
        out.push("You have: " + fmtMoney(p.sym, tsf.have));
        if (tsf.gap > 0) out.push("You still need: " + fmtMoney(p.sym, tsf.gap) + " more");
        else out.push("Surplus over the minimum: " + fmtMoney(p.sym, tsf.surplus) + " \u2014 keep the buffer; rates move");
      }
    }
    if (p.homeTotal) {
      out.push("\u2248 " + p.inputs.home + " " + p.homeTotal.toLocaleString("en-US") +
        " at the planning rate in this plan (1 " + p.cur + " = " + p.inputs.rate + " " + p.inputs.home +
        "). Planning rate only \u2014 not a live rate.");
    }
    out.push("", "Next step: run the seasoning planner for your money-in date:",
      "https://fundsproof.pages.dev/seasoning-planner/", "",
      "Planning figures, not immigration advice. Amounts checked on 5 December 2026 against official sources named on fundsproof.pages.dev. The figure your visa office applies on the day you submit is the one that counts.");
    return out.join("\n");
  }

  function downloadPlan() {
    var saved = loadPlan();
    var p = resolveDownloadPlan(saved, snapshotPlan());
    if (!p) return;
    var blob = new Blob([planText(p, !!saved)], { type: "text/plain" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "fundsproof-plan-" + p.dest + ".txt";
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
    /* The footer's Sponsored Smartlink, opened once per session alongside a
       genuine download. The download itself is never touched or gated. */
    try {
      if (!sessionStorage.getItem(SMARTLINK_FLAG)) {
        sessionStorage.setItem(SMARTLINK_FLAG, "1");
        window.open(SMARTLINK_URL, "_blank", "noopener");
      }
    } catch (e) {}
  }

  document.addEventListener("DOMContentLoaded", function () {
    if (el("fp-dest")) {
      if (el("fp-save")) el("fp-save").addEventListener("click", function () {
        var p = snapshotPlan();
        if (p) { storePlan(p); renderPlan(); }
      });
      if (el("fp-download")) el("fp-download").addEventListener("click", downloadPlan);
      renderPlan();
      ["fp-dest", "fp-months", "fp-tier", "fp-children", "fp-school", "fp-tuition", "fp-home", "fp-rate", "fp-deposit", "fp-have"].forEach(function (id) {
        if (!el(id)) return;
        el(id).addEventListener("input", id === "fp-dest" || id === "fp-home" ? syncDest : renderCalc);
        el(id).addEventListener("change", id === "fp-dest" || id === "fp-home" ? syncDest : renderCalc);
      });
      el("fp-spouse").addEventListener("change", renderCalc);
      if (el("fp-apply-date")) { el("fp-apply-date").addEventListener("input", renderApplyHint); el("fp-apply-date").addEventListener("change", renderApplyHint); el("fp-dest").addEventListener("change", renderApplyHint); }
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
    if (el("us-total")) {
      var renderUS = function () {
        var r = i20Gap(parseFloat(el("us-total").value), parseFloat(el("us-funding").value), el("us-have").value === "" ? null : parseFloat(el("us-have").value));
        var html = "";
        if (r.total <= 0) html = '<p class="small">Enter the first-year total printed on your Form I-20 to see the amount you must show.</p>';
        else {
          html += '<p class="big-figure">Ready funds to show: $' + r.need.toLocaleString("en-US") + "</p>";
          html += '<p class="small">I-20 first-year total $' + r.total.toLocaleString("en-US") + " minus documented school funding $" + r.funding.toLocaleString("en-US") + ".</p>";
          if (r.gap !== null && r.gap > 0) html += '<p class="big-figure">You still need $' + r.gap.toLocaleString("en-US") + " more</p>";
          else if (r.surplus !== null) html += '<p class="small">Your available funds cover the I-20 figure with $' + r.surplus.toLocaleString("en-US") + " to spare \u2014 keep the buffer; exchange rates move.</p>";
        }
        el("us-result").innerHTML = html;
      };
      ["us-total", "us-funding", "us-have"].forEach(function (id) {
        el(id).addEventListener("input", renderUS); el(id).addEventListener("change", renderUS);
      });
      renderUS();
    }
    if (el("ck-dest")) {
      var currentChecklist = [];
      var renderChecklist = function () {
        currentChecklist = buildChecklist({
          dest: el("ck-dest").value,
          amount: el("ck-amount").value.trim(),
          sponsor: el("ck-sponsor").checked,
          largeDeposit: el("ck-deposit").checked,
          loan: el("ck-loan").checked,
          scholarship: el("ck-scholarship").checked
        });
        el("ck-result").innerHTML = "<ul>" + currentChecklist.map(function (t) {
          return '<li><label><input type="checkbox"><span>' + t + "</span></label></li>";
        }).join("") + "</ul>";
      };
      ["ck-dest", "ck-amount", "ck-sponsor", "ck-deposit", "ck-loan", "ck-scholarship"].forEach(function (id) {
        el(id).addEventListener("input", renderChecklist); el(id).addEventListener("change", renderChecklist);
      });
      if (el("ck-download")) el("ck-download").addEventListener("click", function () {
        var text = "FundsProof \u2014 my bank-statement checklist\n\n" +
          currentChecklist.map(function (t) { return "[ ] " + t; }).join("\n") +
          "\n\nGuidance only, not immigration advice. Confirm your visa office's own document list before you apply.\nhttps://fundsproof.pages.dev/bank-statement-checklist/\n";
        var blob = new Blob([text], { type: "text/plain" });
        var a = document.createElement("a");
        a.href = URL.createObjectURL(blob);
        a.download = "fundsproof-bank-statement-checklist.txt";
        document.body.appendChild(a); a.click(); a.remove();
        setTimeout(function () { URL.revokeObjectURL(a.href); }, 4000);
      });
      renderChecklist();
    }
  });
})();
