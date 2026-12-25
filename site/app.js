import { planCuts, compareStock } from "../glass-cut-planner/planner.js";
import { createLedger } from "../gate-ledger/ledger.js";
import { createOutbox } from "../gate-ledger/outbox.js";
import { createGuard } from "../sender-guard/guard.js";
import { createFakeApi } from "../sender-guard/fake-api.js";

const $ = (id) => document.getElementById(id);
const el = (tag, props = {}, ...children) => {
  const node = Object.assign(document.createElement(tag), props);
  node.append(...children);
  return node;
};
const plural = (n, one, many = `${one}s`) => `${n} ${n === 1 ? one : many}`;

/* ---------- cut planner ---------- */
const PANES = [
  { id: "Shower door", w: 760, h: 2000, qty: 6, tint: "blue" },
  { id: "Fixed panel", w: 900, h: 2100, qty: 5, tint: "green" },
  { id: "Railing", w: 1200, h: 1050, qty: 8, tint: "bronze" },
  { id: "Shelf", w: 600, h: 300, qty: 12, tint: "grey" },
];
const STOCK = [
  { id: "3660 × 2440", w: 3660, h: 2440, on: true },
  { id: "3300 × 2140", w: 3300, h: 2140, on: false },
  { id: "2440 × 1830", w: 2440, h: 1830, on: false },
];
const TRIM = 20;

function sheetSvg({ stock, placements, cuts }) {
  const tint = Object.fromEntries(PANES.map((p) => [p.id, p.tint]));
  const panes = placements.map((p) => {
    const size = Math.min(p.w / 7, p.h / 3, 150);
    const label = size > 60 ? `<text x="${p.x + p.w / 2}" y="${p.y + p.h / 2 + size / 3}" text-anchor="middle" style="font-size:${size}px">${p.w} × ${p.h}</text>` : "";
    return `<rect x="${p.x}" y="${p.y}" width="${p.w}" height="${p.h}" style="fill:var(--${tint[p.id]});stroke:var(--ink);stroke-width:8"/>${label}`;
  });
  const lines = cuts.map((c, i) => `<path class="score" pathLength="1" style="animation-delay:${i * 45}ms" d="M${c.x1} ${c.y1}L${c.x2} ${c.y2}"/>`);
  return `<svg viewBox="-8 -8 ${stock.w + 16} ${stock.h + 16}" role="img" aria-label="Sheet ${stock.id} with ${placements.length} panes"><rect width="${stock.w}" height="${stock.h}" style="fill:var(--paper);stroke:var(--ink);stroke-width:10"/>${panes.join("")}${lines.join("")}</svg>`;
}

function showCuts() {
  const panes = PANES.filter((p) => p.qty);
  const stock = STOCK.filter((s) => s.on);
  $("ranking").hidden = true;
  if (!panes.length || !stock.length) {
    $("cut-result").textContent = panes.length ? "Pick at least one sheet size." : "Add a pane to start cutting.";
    $("sheets").replaceChildren();
    return;
  }
  try {
    const { sheets, totals } = planCuts({ panes, stock, trim: TRIM });
    $("cut-result").innerHTML = `<strong>${(totals.yield * 100).toFixed(1)}% of the glass is used</strong> ${plural(totals.panes, "pane")} from ${plural(totals.sheets, "sheet")} with ${plural(totals.cuts, "cut")}`;
    $("sheets").innerHTML = sheets
      .map((s) => `<figure>${sheetSvg(s)}<figcaption>${s.stock.id}, ${(s.yield * 100).toFixed(0)}% used</figcaption></figure>`)
      .join("");
  } catch (error) {
    $("cut-result").textContent = `${error.message} Add a larger sheet.`;
    $("sheets").replaceChildren();
  }
}

for (const pane of PANES) {
  const out = el("output", { textContent: pane.qty });
  const change = (by) => () => {
    pane.qty = Math.max(0, Math.min(30, pane.qty + by));
    out.textContent = pane.qty;
    showCuts();
  };
  $("panes").append(
    el("div", { className: "row" },
      el("div", {}, el("b", { textContent: pane.id }), el("small", { textContent: `${pane.w} × ${pane.h}` })),
      el("div", { className: "step" },
        el("button", { type: "button", textContent: "−", ariaLabel: `One fewer ${pane.id}`, onclick: change(-1) }), out,
        el("button", { type: "button", textContent: "+", ariaLabel: `One more ${pane.id}`, onclick: change(1) }))),
  );
}
const boxes = STOCK.map((size) => {
  const box = el("input", { type: "checkbox", checked: size.on, onchange: () => { size.on = box.checked; showCuts(); } });
  $("stock").append(el("label", {}, box, size.id));
  return box;
});

$("best").onclick = () => {
  const options = [];
  for (let mask = 1; mask < 1 << STOCK.length; mask++) {
    const stock = STOCK.filter((_, i) => mask & (1 << i));
    options.push({ name: stock.map((s) => s.id).join(" and "), stock });
  }
  const panes = PANES.filter((p) => p.qty);
  if (!panes.length) return showCuts();
  // Best yield first. When two lists tie, stocking fewer sizes wins.
  const ranked = compareStock({ panes, options, trim: TRIM }).filter((o) => o.plan)
    .sort((a, b) => b.plan.totals.yield - a.plan.totals.yield || a.sizes - b.sizes);
  const winner = options.find((o) => o.name === ranked[0].name);
  STOCK.forEach((s, i) => (boxes[i].checked = s.on = winner.stock.includes(s)));
  showCuts();
  $("ranking").replaceChildren(...ranked.map((o) => {
    const used = `${(o.plan.totals.yield * 100).toFixed(1)}%`;
    const bar = el("i"); bar.style.setProperty("--v", used);
    return el("li", {}, el("span", { textContent: o.name }), el("span", { textContent: used }), bar);
  }));
  $("ranking").hidden = false;
};
showCuts();

/* ---------- gate ledger ---------- */
const WORKERS = ["Asha", "Imran", "Joseph", "Meena", "Ravi", "Sunil"].map((name, i) => ({ id: `W${i + 1}`, name }));
const guardUser = { id: "gate-1", role: "guard" };
const ledger = createLedger({ workers: WORKERS });
let resends = 0;
const net = () => document.querySelector("input[name=net]:checked").value;
const outbox = createOutbox({
  makeId: () => `${Date.now()}-${Math.random().toString(36).slice(2)}`,
  onChange: () => showGate(),
  send: async (batch) => {
    await new Promise((r) => setTimeout(r, 350));
    const fault = net();
    if (fault === "request") throw new Error("lost on the way there");
    const results = ledger.record(batch, guardUser);
    resends += results.filter((r) => r.status === "already_saved").length;
    if (fault === "answer") throw new Error("lost on the way back");
    return results;
  },
});
const inside = new Map();
const nameButtons = new Map(WORKERS.map((w) => {
  const button = el("button", { type: "button", onclick: () => {
    const direction = inside.get(w.id) ? "out" : "in";
    inside.set(w.id, direction === "in");
    outbox.tap({ workerId: w.id, direction, at: Date.now() });
    outbox.flush();
  } });
  $("names").append(button);
  return [w.id, button];
}));

let taps = 0;
function showGate() {
  const waiting = outbox.waiting();
  const saved = ledger.events();
  taps = waiting.length + outbox.done().length;
  for (const w of WORKERS) {
    const button = nameButtons.get(w.id);
    button.className = waiting.some((x) => x.workerId === w.id) ? "held" : "";
    button.replaceChildren(w.name, el("small", { textContent: inside.get(w.id) ? "Inside" : "Tap to enter" }));
  }
  $("waiting").textContent = waiting.length ? `${waiting.length} waiting to be confirmed` : taps ? "Everything is confirmed" : "Tap a name";
  $("phone-state").textContent = net() === "good" ? "Online" : "Poor signal";
  $("gate-count").innerHTML = `<strong>${plural(taps, "tap")}, ${plural(saved.length, "entry", "entries")} in the ledger.</strong>`;
  $("log").innerHTML = saved.slice(-6).reverse()
    .map((e) => `<tr><td>${e.id}</td><td>${WORKERS.find((w) => w.id === e.workerId).name}</td><td>${e.direction === "in" ? "In" : "Out"}</td><td>${new Date(e.at).toLocaleTimeString([], { hour: "2-digit", minute: "2-digit", second: "2-digit" })}</td></tr>`)
    .join("") || `<tr><td colspan="4">No entries yet. Tap a name on the phone.</td></tr>`;
  $("resends").textContent = resends ? `The phone re-sent saved entries ${plural(resends, "time")}. The ledger recognised each one and saved nothing new.` : "";
}
document.querySelectorAll("input[name=net]").forEach((n) => (n.onchange = () => { showGate(); outbox.flush(); }));
setInterval(() => { if (outbox.waiting().length) outbox.flush(); }, 1500);
showGate();

/* ---------- sender guard ---------- */
let guard, api, audience;
function resetSender() {
  api = createFakeApi({ timeouts: 0.12, refusals: 0.12, seed: 21 });
  guard = createGuard({ api, settings: { dailyLimit: 100 } });
  audience = Array.from({ length: 60 }, (_, i) => ({ phone: `90000000${String(i).padStart(2, "0")}`, consent: i % 13 !== 6 }));
  for (const i of [8, 27, 41]) guard.incoming({ phone: audience[i].phone, text: "Stop messages" });
  drawPeople(new Map());
  $("send-note").innerHTML = "<strong>60 people on the list.</strong> Three have asked us to stop. Start with a dry run.";
}
function drawPeople(status) {
  $("people").replaceChildren(...audience.map((p) => el("i", { className: status.get(p.phone) ?? "" })));
}
const short = (phone) => phone.replace(/^91(?=\d{10}$)/, "");
async function runSender(kind) {
  if (kind === "reset") return resetSender();
  const out = await guard.run({ audience, campaign: "spring", template: "opener", limit: 60, live: kind !== "dry", approvedBy: "You" });
  const status = new Map(guard.ledger().map((r) => [short(r.phone), r.status]));
  for (const s of out.skipped) if (["opted out", "no consent on record"].includes(s.why)) status.set(s.phone, "skipped");
  const note = $("send-note");
  if (kind === "dry") {
    drawPeople(status);
    note.innerHTML = `<strong>${out.picked.length ? `${out.picked.length} would be sent.` : "Nobody is left to message."}</strong> ${out.skipped.length} left out. Nothing has gone yet.`;
    return;
  }
  const before = new Map(status);
  for (const row of out.results) before.delete(short(row.phone));
  drawPeople(before);
  const boxes = [...$("people").children];
  const still = matchMedia("(prefers-reduced-motion:reduce)").matches;
  for (const row of out.results) {
    boxes[audience.findIndex((p) => p.phone === short(row.phone))].className = row.status;
    if (!still) await new Promise((r) => setTimeout(r, 28));
  }
  const unclear = guard.review().length;
  note.innerHTML = out.results.length
    ? `<strong>${out.results.filter((r) => r.status === "sent").length} sent.</strong> ${unclear} had no clear answer, so they wait for a person. Now try running it again.`
    : `<strong>Nobody was messaged twice.</strong> All ${status.size} people are already handled, and the ${unclear} unclear ones still wait for a person.`;
}
let busy = false;
document.querySelectorAll("[data-run]").forEach((b) => (b.onclick = async () => {
  if (busy) return;
  busy = true;
  try { await runSender(b.dataset.run); } finally { busy = false; }
}));
resetSender();

/* ---------- systems ---------- */
const CARDS = [
  ["whatsapp", "WhatsApp outreach"], ["gate", "Gate attendance"], ["orders", "Order Studio"], ["documents", "Document centre"],
  ["hiring", "Hiring desk"], ["solar", "Solar plant data"], ["leads", "Lead audit desk"], ["training", "Training academies"],
];
$("cards").innerHTML = CARDS.map(([id, name]) => `<li><a href="https://github.com/MOHAMMED-GHANIM-SIDDIQUI/factory-systems/blob/main/CASE-STUDIES.md#${name.toLowerCase().replace(/ /g, "-")}"><picture><source media="(prefers-color-scheme:dark)" srcset="images/card-${id}-dark.svg"><img src="images/card-${id}-light.svg" width="820" height="460" loading="lazy" alt="${name}: read the case study"></picture></a></li>`).join("");
