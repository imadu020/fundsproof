/* FundsProof test suite — run: node tests/tool.test.js
   Part 1: the 15 figure assertions against the existing verified figures
   (formulas frozen — these must pass unchanged).
   Part 2: Wave C (Beyond-Winners §31) — seasoning timeline + statement
   checklist consume ONLY the engine's own stored outputs, verbatim. */
"use strict";
const fs = require("fs");
const path = require("path");
const api = require(path.join(__dirname, "..", "assets", "js", "tool.js"));

let pass = 0, fail = 0;
function eq(actual, expected, name) {
  if (actual === expected) { pass++; }
  else { fail++; console.log("FAIL: " + name + " — got " + JSON.stringify(actual) + ", expected " + JSON.stringify(expected)); }
}
function ok(cond, name) { eq(!!cond, true, name); }
function includes(hay, needle, name) { ok(typeof hay === "string" && hay.indexOf(needle) !== -1, name + " (missing substring: " + needle + ")"); }

/* ---- Part 1: 15 frozen figure assertions (verified figures, 5 Dec 2026) ---- */
const cf = api.computeFunds;
eq(cf("germany", { months: 12 }).total, 11904, "Germany 12mo blocked total €11,904");
eq(cf("canada", { months: 12 }).total, 23448, "Canada family of 1 CAD 23,448");
eq(cf("canada", { months: 12, spouse: true, children: 2 }).total, 43572, "Canada family of 4 CAD 43,572");
eq(cf("canada", { months: 12, spouse: true, children: 5 }).total, 62054, "Canada family of 7 CAD 62,054");
eq(cf("uk", { months: 9, tier: "london" }).total, 14130, "UK London 9mo £14,130");
eq(cf("uk", { months: 9, tier: "outside" }).total, 10827, "UK outside London 9mo £10,827");
eq(cf("uk", { months: 9, tier: "london", spouse: true }).total, 21735, "UK London 9mo + dependant £21,735");
eq(cf("france", { months: 12 }).total, 10530, "France 12mo €10,530");
eq(cf("ireland", { months: 12 }).total, 10000, "Ireland 12mo \u20ac10,000 (official figure, corrected 11 Dec 2026)");
eq(cf("netherlands", { months: 12 }).total, 13569, "Netherlands 12mo €13,569");
eq(cf("spain", { months: 12 }).total, 7200, "Spain 12mo €7,200");
eq(cf("italy", { months: 12 }).total, 10180, "Italy 12mo €10,180 (rounded from €10,179.85)");
eq(cf("australia", { months: 12 }).total, 31710, "Australia 12mo A$31,710 (living + travel)");
eq(cf("sweden", { months: 12 }).total, 127872, "Sweden 12mo SEK 127,872");
eq(cf("newzealand", { months: 12 }).total, 20000, "New Zealand 12mo NZ$20,000");

/* ---- Part 2a: timeline for a seeded plan — engine's own dates, verbatim, in order ---- */
function seededSeason(dest, applyISO) {
  const sr = api.seasoning(dest, applyISO);
  return { applyISO: applyISO, kind: sr.kind, headline: sr.headline, text: sr.text, dates: sr.dates };
}
const ukSeason = seededSeason("uk", "2027-03-01");
eq(ukSeason.dates.deposit, "2027-02-01", "UK deposit date is the engine's own addDays(apply,-28)");
eq(ukSeason.dates.seasoned, "2027-03-01", "UK seasoned date is the engine's own application date");
eq(ukSeason.dates.statement, "2027-03-01", "UK statement date is the engine's own application date");
const tmUK = api.timelineModel(ukSeason, "2027-02-15");
ok(tmUK !== null, "UK timeline model exists");
eq(tmUK.points.length, 3, "timeline has exactly three points");
eq(tmUK.points[0].iso, ukSeason.dates.deposit, "point 1 carries the stored deposit date verbatim");
eq(tmUK.points[1].iso, ukSeason.dates.seasoned, "point 2 carries the stored seasoned date verbatim");
eq(tmUK.points[2].iso, ukSeason.dates.statement, "point 3 carries the stored statement date verbatim");
ok(tmUK.points[0].iso <= tmUK.points[1].iso && tmUK.points[1].iso <= tmUK.points[2].iso,
  "three dates sit in the engine's own order (deposit → seasoned → statement)");

const caSeason = seededSeason("canada", "2027-06-15");
eq(caSeason.dates.deposit, "2026-12-15", "Canada deposit date is the engine's own addMonths(apply,-6)");
eq(caSeason.dates.statement, "2027-06-15", "Canada statement date is the engine's own application date");
const tmCA = api.timelineModel(caSeason, "2027-04-16");
ok(tmCA.points[0].iso <= tmCA.points[1].iso && tmCA.points[1].iso <= tmCA.points[2].iso,
  "Canada dates in engine order");

/* ---- Part 2b: today-marker position maths on seeded dates ---- */
eq(tmUK.todayPct, 50, "today at the span midpoint (2027-02-15 of 02-01→03-01) sits at 50%");
eq(api.timelineModel(ukSeason, "2027-02-01").todayPct, 0, "today on the deposit date sits at 0%");
eq(api.timelineModel(ukSeason, "2027-03-01").todayPct, 100, "today on the statement date sits at 100%");
eq(api.timelineModel(ukSeason, "2026-06-01").todayPct, 0, "today before the span clamps to 0%");
eq(api.timelineModel(ukSeason, "2028-06-01").todayPct, 100, "today after the span clamps to 100%");
eq(tmUK.points[0].pct, 0, "deposit point at 0%");
eq(tmUK.points[2].pct, 100, "statement point at 100%");

/* Kinds with no engine dates produce no timeline — nothing is invented. */
eq(api.timelineModel(seededSeason("germany", "2027-06-15"), "2027-01-01"), null, "Germany (blocked) yields no timeline");
eq(api.timelineModel(seededSeason("spain", "2027-06-15"), "2027-01-01"), null, "Spain (no holding period) yields no timeline");
eq(api.timelineModel(null, "2027-01-01"), null, "plan without a saved season yields no timeline");

/* ---- Part 2c: statement checklist matches the plan's stored lines/outputs ---- */
const ukPlan = (function () {
  const r = cf("uk", { months: 9, tier: "london" });
  return { dest: "uk", destName: r.dest.name, sym: r.dest.sym, cur: r.dest.cur,
    lines: r.lines, total: r.total, season: ukSeason };
})();
const items = api.statementChecklist(ukPlan);
eq(items.length, 3, "statement checklist has three items");
includes(items[0], api.fmt(ukSeason.dates.deposit), "item 1 carries the stored window-start date verbatim");
includes(items[0], api.fmt(ukSeason.dates.statement), "item 1 carries the stored window-end date verbatim");
includes(items[1], api.fmtMoneyStr(ukPlan.sym, ukPlan.total), "item 2 carries the plan's own total verbatim");
includes(items[1], ukPlan.lines[0][0], "item 2 carries the plan's stored first line verbatim");
includes(items[2], "name matches", "item 3 is the account-holder name check");

/* Fallback wording stays on stored outputs when no dates exist. */
const dePlan = (function () {
  const r = cf("germany", { months: 12 });
  const s = seededSeason("germany", "2027-06-15");
  return { dest: "germany", destName: r.dest.name, sym: r.dest.sym, cur: r.dest.cur,
    lines: r.lines, total: r.total, season: s };
})();
includes(api.statementChecklist(dePlan)[0], dePlan.season.headline, "no-date plan item 1 carries the engine headline verbatim");

/* ---- Part 2d: built page carries the new save field ---- */
const home = fs.readFileSync(path.join(__dirname, "..", "index.html"), "utf8");
includes(home, 'id="fp-apply-date"', "homepage carries the planned-application-date field");
includes(home, 'data-slot="page-mid"', "Wave 4 page-mid ad slot still present");

/* ---- Part 3: Phase 2 (8 Dec 2026) ---- */
const sfGap = api.shortfall(11904, 5000);
eq(sfGap.gap, 6904, "shortfall gap: 11904 - 5000 = 6904 exactly");
eq(sfGap.surplus, 0, "shortfall gap case has no surplus");
eq(sfGap.have, 5000, "shortfall returns the have amount");
const sfSur = api.shortfall(11904, 15000);
eq(sfSur.gap, 0, "surplus case has no gap");
eq(sfSur.surplus, 3096, "surplus: 15000 - 11904 = 3096 exactly");
eq(sfSur.pct, 100, "surplus bar caps at 100%");
eq(api.shortfall(11904, ""), null, "empty have hides the shortfall feature");
eq(api.shortfall(11904, null), null, "null have hides the shortfall feature");
eq(api.shortfall(11904, undefined), null, "undefined have hides the shortfall feature");
eq(api.QUEBEC_SINGLE, 24617, "Quebec single-person MIFI figure CAD 24,617");
includes(api.QUEBEC_NOTE, "24,617", "Quebec note carries the MIFI figure");
includes(api.QUEBEC_NOTE, "MIFI", "Quebec note names MIFI");
const savedPlan = { dest: "germany", total: 11904 };
const currentPlan = { dest: "france", total: 10530 };
eq(api.resolveDownloadPlan(savedPlan, currentPlan), savedPlan, "download uses the SAVED plan when one exists");
eq(api.resolveDownloadPlan(null, currentPlan), currentPlan, "download falls back to current figures when no plan saved");
eq(api.isSavedDownload(savedPlan, currentPlan), true, "saved download is flagged as saved");
eq(api.isSavedDownload(null, currentPlan), false, "unsaved download is flagged as current figures");
includes(api.seasoning("canada", "2027-06-15").text, "6 months", "Canada seasoning text says 6 months");
const caPage = fs.readFileSync(path.join(__dirname, "..", "canada-proof-of-funds", "index.html"), "utf8");
includes(caPage, "CAD 24,617", "Canada page carries the Quebec MIFI row");
includes(caPage, "six months of statements", "Canada page uses the 6-month statement window");
includes(home, 'id="fp-have"', "homepage carries the funds-you-already-have input");
includes(home, 'id="fp-apply-hint"', "homepage carries the apply-date feedback line");
includes(fs.readFileSync(path.join(__dirname, "..", "assets", "js", "tool.js"), "utf8"), "CAD 24,617", "calculator source carries the Quebec MIFI note");
const dePage = fs.readFileSync(path.join(__dirname, "..", "germany-blocked-account", "index.html"), "utf8");
includes(dePage, "Expatrio", "Germany page names Expatrio provider fee");
includes(dePage, "277.80", "Germany page carries the Fintiba first-year fee");
const priv = fs.readFileSync(path.join(__dirname, "..", "privacy", "index.html"), "utf8");
includes(priv, "G-2K72PP1KNB", "privacy page discloses Google Analytics ID");
includes(priv, "localStorage", "privacy page discloses localStorage plan storage");
includes(priv, "sponsored tab", "privacy page discloses the sponsored tab on first download");

/* ---- Part 4: 11 Dec 2026 enhancement + SEO pass ---- */
eq(cf("ireland", { months: 6 }).total, 4998, "Ireland 6mo = 6 x \u20ac833 = \u20ac4,998");
eq(cf("ireland", { months: 8 }).total, 6664, "Ireland 8mo = 8 x \u20ac833 = \u20ac6,664 (lesser of monthly sum and \u20ac6,665 cap) — capped at \u20ac6,665");
eq(cf("ireland", { months: 9 }).total, 10000, "Ireland 9mo (over 8) = \u20ac10,000 academic year");
const us1 = api.i20Gap(48000, 10000, 30000);
eq(us1.need, 38000, "I-20 need: 48000 - 10000 funding = 38000");
eq(us1.gap, 8000, "I-20 gap: 38000 - 30000 available = 8000");
eq(api.i20Gap(48000, 0, 50000).surplus, 2000, "I-20 surplus: 50000 - 48000 = 2000");
eq(api.i20Gap(48000, 60000, null).need, 0, "school funding capped at I-20 total");
eq(api.i20Gap(48000, 0, null).gap, null, "no available figure hides the gap");
const ckIE = api.buildChecklist({ dest: "ireland", amount: "\u20ac10,000", sponsor: true, largeDeposit: true });
ok(ckIE.some(t => t.indexOf("6 months") !== -1), "Ireland checklist carries the 6-month window");
ok(ckIE.some(t => t.indexOf("\u20ac10,000") !== -1), "checklist carries the visitor's own amount");
ok(ckIE.some(t => t.indexOf("Sponsor") !== -1), "sponsor toggle adds sponsor documents");
ok(ckIE.some(t => t.indexOf("large or irregular") !== -1), "large-deposit toggle adds the paper trail");
ok(ckIE.some(t => t.indexOf("Never edit") !== -1), "checklist carries the never-alter warning");
const ckUK = api.buildChecklist({ dest: "uk" });
ok(ckUK.some(t => t.indexOf("28 consecutive days") !== -1), "UK checklist carries the 28-day rule");
ok(!ckUK.some(t => t.indexOf("Sponsor's signed") !== -1), "no sponsor items when toggle off");
const iePage = fs.readFileSync(path.join(__dirname, "..", "ireland-study-funds", "index.html"), "utf8");
includes(iePage, "\u20ac10,000", "Ireland page carries the official figure");
const usPage = fs.readFileSync(path.join(__dirname, "..", "usa-f1-proof-of-funds", "index.html"), "utf8");
includes(usPage, 'id="us-total"', "USA page carries the I-20 calculator");
const ckPage = fs.readFileSync(path.join(__dirname, "..", "bank-statement-checklist", "index.html"), "utf8");
includes(ckPage, 'id="ck-download"', "checklist page carries the download button");
ok(home.indexOf("\u20ac12,000 a year for living costs") === -1, "homepage no longer shows the wrong Ireland figure");

console.log(pass + " passed, " + fail + " failed");
process.exit(fail ? 1 : 0);
