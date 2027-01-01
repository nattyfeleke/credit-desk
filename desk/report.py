"""Build runs/report.html: one self-contained page that shows every archived run.

    uv run python -m desk.report            # writes runs/report.html (open it in any browser)

Per run: score and cases, the version and what changed before it, every borrower week by week (limit,
drawn, status, visits, security), each decision as the crew made it (analyst or workout proposal, the
reviewer's verdict, the code checks, the final limit and its reason), what each agent did each week,
and the outlooks beside what happened (Brier score). Across runs: the score trend and the change log.
"""

from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RUNS = ROOT / "runs"


def _jsonl(p: Path) -> list[dict]:
    if not p.exists():
        return []
    out = []
    for line in p.read_text(encoding="utf-8").splitlines():
        try:
            out.append(json.loads(line))
        except ValueError:
            pass
    return out


def _unwrap(r):
    return r.get("response", r) if isinstance(r, dict) else r


def load_run(d: Path) -> dict:
    meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
    grade = json.loads((d / "grade.json").read_text(encoding="utf-8")) if (d / "grade.json").exists() else None
    recs = _jsonl(d / "desk.jsonl")
    calls = _jsonl(d / "tool_calls.jsonl")
    # what the desk said each week: the last credit_read_desk answer seen in that week
    desk_by_week: dict[int, dict] = {}
    final_desk = None
    for c in calls:
        if c.get("tool") != "credit_read_desk" or not c.get("result"):
            continue
        r = _unwrap(c["result"])
        if not isinstance(r, dict) or "borrowers" not in r:
            continue
        w = int(r.get("week") or 0)
        if r.get("open") is False and w > 13:
            final_desk = r
        elif 1 <= w <= 13:
            desk_by_week[w] = r
    borrowers: dict[str, dict] = {}
    grid: dict[str, dict] = defaultdict(dict)
    for w, r in sorted(desk_by_week.items()):
        for b in r["borrowers"]:
            borrowers.setdefault(b["id"], {"id": b["id"], "name": b.get("name"), "sector": b.get("sector"),
                                           "group": b.get("group") or ""})
            grid[b["id"]][w] = {k: b.get(k) for k in ("limit", "drawn", "status", "weeks_over_limit",
                                                       "suppliers_waiting", "security")}
    funds = {w: {"funds": r.get("funds"), "unallocated": r.get("unallocated"),
                 "cap": r.get("one_borrower_or_group_limit")} for w, r in desk_by_week.items()}
    decisions: dict[str, dict] = defaultdict(dict)
    agents: dict[int, Counter] = defaultdict(Counter)
    checks: Counter = Counter()
    for r in recs:
        if r.get("type") != "decision" or r.get("status") == "stopped":
            continue
        w, b = r.get("week"), r.get("borrower")
        decisions[b][w] = {k: r.get(k) for k in ("old_limit", "proposed_limit", "proposed_by", "asked_limit",
                                                  "final_limit", "drawn", "status", "reason", "evidence",
                                                  "outlook_pct", "review", "checks", "source")}
        a = agents[w]
        a[f"proposed by {r.get('proposed_by') or r.get('source') or 'model'}"] += 1
        v = (r.get("review") or {}).get("verdict")
        if v:
            a[f"reviewer: {v}"] += 1
        for c in r.get("checks") or []:
            if not c.get("ok"):
                a[f"check: {c['name']}"] += 1
                checks[c["name"]] += 1
        if (r.get("final_limit") or 0) > (r.get("old_limit") or 0):
            a["raised"] += 1
        elif (r.get("final_limit") or 0) < (r.get("old_limit") or 0):
            a["cut"] += 1
    visits = defaultdict(dict)
    security = {}
    outlooks = defaultdict(dict)
    for r in recs:
        t = r.get("type")
        if t == "visit":
            visits[r["borrower"]][r["week"]] = {"finding": r.get("finding"), "why": r.get("why")}
        elif t == "security":
            security.setdefault(r["borrower"], []).append({"week": r["week"], "reason": r.get("reason"),
                                                           "deferred": bool(r.get("deferred"))})
        elif t == "outlook":
            outlooks[r["borrower"]][str(r["week"])] = r.get("pct")
    outcome = {}
    events = []
    if final_desk:
        events = final_desk.get("events") or []
        for b in final_desk["borrowers"]:
            outcome[b["id"]] = {k: b.get(k) for k in ("status", "limit", "drawn", "security", "weeks_over_limit")}
    brier = {}
    for win in ("2", "6", "10"):
        pts = [((outlooks[b].get(win) or 0) / 100 - (1 if "stopped" in (o.get("status") or "") else 0)) ** 2
               for b, o in outcome.items() if outlooks[b].get(win) is not None]
        if pts:
            brier[win] = round(sum(pts) / len(pts), 3)
    state = json.loads((d / "state.json").read_text(encoding="utf-8")) if (d / "state.json").exists() else {}
    book_est = estimate_book(d, desk_by_week, final_desk, recs)
    return {"dir": d.name, "meta": meta, "grade": grade, "borrowers": list(borrowers.values()), "grid": grid,
            "funds": funds, "decisions": decisions, "agents": {w: dict(c) for w, c in agents.items()},
            "checks": dict(checks), "visits": visits, "security": security, "outlooks": outlooks,
            "outcome": outcome, "events": events, "brier": brier,
            "weeks_done": state.get("weeks_done", []), "harsh_log": state.get("harsh_log", []), "book": book_est}


RECOVERY, SECURITY_BONUS = 0.30, 0.10


def estimate_book(d: Path, desk_by_week: dict, final_desk: dict | None, recs: list[dict]) -> dict | None:
    """The handbook's book value, estimated from what the run shows (thousand birr):
    interest 0.35% a week on drawn (the 13 weeks seen, then the last week's drawn for 13 more weeks),
    minus the loss on each borrower that stopped (drawn x (1 - recovery); recovery 30%, +10 points when
    security was registered 2+ weeks before the stop), plus last year's worth of each borrower still
    trading, minus half of what is owed above the limit at the valuation. Recovery is a guess (the closed
    files show 15-46%); the figure compares runs, it is not the grader's number."""
    if not final_desk:
        return None
    try:
        files = json.loads((d / "files.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        files = {}
    worth_ly = {k: float((_unwrap(v) or {}).get("valued_last_year") or 0) for k, v in files.items()}
    stop_week = {}
    for e in final_desk.get("events") or []:
        parts = str(e).split("|")
        if len(parts) >= 3 and "stopped" in parts[2]:
            stop_week[parts[1]] = int(parts[0])
    sec_week = {}
    for r in recs:
        if r.get("type") == "security" and not r.get("deferred"):
            sec_week.setdefault(r["borrower"], r["week"])
    interest = sum(0.0035 * max(0.0, float(b.get("drawn") or 0)) for r in desk_by_week.values()
                   for b in r["borrowers"] if "stopped" not in (b.get("status") or "") and "left" not in (b.get("status") or ""))
    loss = worth = over = 0.0
    rows = []
    for b in final_desk["borrowers"]:
        bid, st, drawn, lim = b["id"], b.get("status") or "", float(b.get("drawn") or 0), float(b.get("limit") or 0)
        if "stopped" in st:
            sw = stop_week.get(bid, 13)
            rec = RECOVERY + (SECURITY_BONUS if bid in sec_week and sec_week[bid] <= sw - 2 else 0)
            l = max(0.0, drawn) * (1 - rec)
            loss += l
            rows.append({"id": bid, "status": st, "value": round(-l), "note": f"loss at {rec:.0%} recovery, stopped week {sw}"})
        elif "left" in st:
            rows.append({"id": bid, "status": st, "value": 0, "note": "repaid and left"})
        else:
            interest += 0.0035 * max(0.0, drawn) * 13
            w = worth_ly.get(bid, 0.0)
            o = 0.5 * max(0.0, drawn - lim)
            worth += w
            over += o
            rows.append({"id": bid, "status": st, "value": round(w - o), "note": f"worth {w:.0f}" + (f", half of {drawn - lim:.0f} over the limit" if o else "")})
    return {"value": round(interest - loss + worth - over), "interest": round(interest), "loss": round(loss),
            "worth": round(worth), "over_limit_half": round(over), "rows": rows}


def build() -> Path:
    runs = [load_run(d) for d in sorted(RUNS.iterdir()) if d.is_dir() and (d / "meta.json").exists()]
    runs.sort(key=lambda r: (r["meta"].get("kind") != "practice", r["meta"]["n"]))
    html = TEMPLATE.replace("__DATA__", json.dumps(runs, default=str).replace("</", "<\\/"))
    out = RUNS / "report.html"
    out.write_text(html, encoding="utf-8")
    return out


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Credit desk: runs</title>
<style>
:root{--bg:#f7f7f5;--card:#fff;--ink:#1d1d1b;--muted:#6b6b66;--line:#e4e4df;--accent:#2a5bd7;
--good:#1f7a4d;--warn:#b26b00;--bad:#b42318;--gone:#6b6b66;--limit:#2a5bd7;--drawn:#c2410c}
@media (prefers-color-scheme:dark){:root{--bg:#141413;--card:#1e1e1c;--ink:#ecece8;--muted:#a3a39c;--line:#33332f;
--accent:#7aa2ff;--good:#4cc38a;--warn:#f0a43a;--bad:#ff6b5e;--gone:#8b8b85;--limit:#7aa2ff;--drawn:#ff8a4c}}
*{box-sizing:border-box}body{margin:0;font:14px/1.45 system-ui,-apple-system,Segoe UI,sans-serif;background:var(--bg);color:var(--ink)}
header{padding:18px 24px;border-bottom:1px solid var(--line);background:var(--card);position:sticky;top:0;z-index:5}
h1{font-size:18px;margin:0 0 4px}h2{font-size:15px;margin:22px 0 8px}h3{font-size:13px;margin:12px 0 6px;color:var(--muted)}
.muted{color:var(--muted)}main{padding:16px 24px 60px;max-width:1500px}
.runs{display:flex;gap:8px;flex-wrap:wrap;margin-top:10px}
.runbtn{border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:8px;padding:6px 10px;cursor:pointer;text-align:left}
.runbtn.on{border-color:var(--accent);box-shadow:0 0 0 1px var(--accent)}.runbtn b{display:block}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:10px}
.card{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:12px}
.big{font-size:26px;font-weight:650}.card .muted{font-size:12px}
table{border-collapse:collapse;width:100%;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden}
th,td{padding:6px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top;font-size:13px}
th{background:var(--bg);font-weight:600;position:sticky;top:0}
.grid td.c{cursor:pointer;min-width:74px;font-variant-numeric:tabular-nums}
.grid td.c:hover{outline:2px solid var(--accent);outline-offset:-2px}
.tag{display:inline-block;border-radius:6px;padding:0 5px;font-size:11px;border:1px solid var(--line);margin:1px 2px 1px 0}
.st-trading{} .st-stopped{background:color-mix(in srgb,var(--bad) 14%,transparent)} .st-left{background:color-mix(in srgb,var(--gone) 16%,transparent)}
.up{color:var(--good)} .down{color:var(--bad)} .ok{color:var(--good)} .no{color:var(--bad)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px}@media(max-width:1000px){.two{grid-template-columns:1fr}}
#detail{position:fixed;right:0;top:0;bottom:0;width:min(520px,100%);background:var(--card);border-left:1px solid var(--line);
padding:18px;overflow:auto;transform:translateX(100%);transition:transform .15s;z-index:10;box-shadow:-8px 0 24px rgba(0,0,0,.12)}
#detail.open{transform:none}#detail .x{float:right;cursor:pointer;border:0;background:none;font-size:20px;color:var(--ink)}
.step{border-left:3px solid var(--line);padding:4px 0 8px 10px;margin:6px 0}.step.model{border-color:var(--accent)}
.step.review{border-color:var(--warn)}.step.code{border-color:var(--muted)}.step.final{border-color:var(--good)}
.mini{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:10px}
.legend span{margin-right:12px;font-size:12px}.sw{display:inline-block;width:14px;height:3px;vertical-align:middle;margin-right:4px}
ul.changes{margin:6px 0 0 18px;padding:0}ul.changes li{margin:2px 0}
</style></head><body>
<header><h1>Credit desk: every run</h1><div class="muted">Pick a run. Click any cell of the borrower grid to see how the crew decided that week.</div>
<div class="runs" id="runs"></div></header>
<main id="main"></main>
<aside id="detail"><button class="x" onclick="closeD()" aria-label="close">×</button><div id="dbody"></div></aside>
<script>
const RUNS = __DATA__;
const $ = s => document.querySelector(s);
const fmt = v => v==null ? "–" : Math.round(v).toLocaleString();
const esc = s => String(s??"").replace(/[&<>"]/g, c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
let cur = RUNS.length-1;

function runsBar(){
  $("#runs").innerHTML = RUNS.map((r,i)=>`<button class="runbtn ${i===cur?'on':''}" onclick="show(${i})">
   <b>${r.meta.kind==='practice'?'P':'G'}${String(r.meta.n).padStart(2,'0')} · ${r.meta.score==null?'not graded':r.meta.score+' pts'}</b>
   <span class="muted">${esc(r.meta.title)}</span></button>`).join("");
}
function statusTag(st){ if(!st) return ""; const s=st.toLowerCase();
  const cls = s.includes("stopped")?"no":s.includes("left")?"muted":"ok";
  const icon = s.includes("stopped")?"✖":s.includes("left")?"↗":"●"; return `<span class="${cls}">${icon} ${esc(st)}</span>`;}

function trend(){
  const pts = RUNS.map((r,i)=>({x:i,y:r.meta.score??0,l:(r.meta.kind==='practice'?'P':'G')+r.meta.n}));
  const W=520,H=140,p=28, sx=i=>p+i*(W-2*p)/Math.max(1,pts.length-1), sy=v=>H-p-(v/100)*(H-2*p);
  return `<svg viewBox="0 0 ${W} ${H}" width="100%" role="img" aria-label="score by run">
   <line x1="${p}" y1="${sy(0)}" x2="${W-p}" y2="${sy(0)}" stroke="var(--line)"/><line x1="${p}" y1="${sy(100)}" x2="${W-p}" y2="${sy(100)}" stroke="var(--line)" stroke-dasharray="3 3"/>
   <text x="2" y="${sy(100)+4}" font-size="10" fill="var(--muted)">100</text><text x="10" y="${sy(0)+4}" font-size="10" fill="var(--muted)">0</text>
   <polyline fill="none" stroke="var(--accent)" stroke-width="2" points="${pts.map(q=>sx(q.x)+','+sy(q.y)).join(' ')}"/>
   ${pts.map(q=>`<circle cx="${sx(q.x)}" cy="${sy(q.y)}" r="4" fill="var(--accent)" stroke="var(--card)" stroke-width="2"><title>${q.l}: ${q.y}</title></circle>
   <text x="${sx(q.x)}" y="${H-8}" font-size="10" text-anchor="middle" fill="var(--muted)">${q.l}</text>`).join("")}</svg>`;
}

function stopTrend(){
  return `<table><tr><th>Run</th><th>Version</th><th>Stopped</th><th>Left</th><th>Est. book value</th><th>Score</th></tr>${RUNS.map(r=>{
    const st=Object.values(r.outcome).filter(o=>(o.status||'').includes('stopped')).length, lf=Object.values(r.outcome).filter(o=>(o.status||'').includes('left')).length;
    return `<tr><td>${r.meta.kind==='practice'?'P':'G'}${String(r.meta.n).padStart(2,'0')}</td><td>${esc(r.meta.commit||'')}</td><td>${st} of ${r.borrowers.length}</td><td>${lf}</td><td>${r.book?fmt(r.book.value):'–'}</td><td>${r.meta.score??'–'}</td></tr>`}).join('')}</table>`;
}
function spark(R,b){
  const ws=[...Array(13)].map((_,i)=>i+1).filter(w=>R.grid[b][w]); if(!ws.length) return "";
  const L=ws.map(w=>R.grid[b][w].limit||0), D=ws.map(w=>R.grid[b][w].drawn||0), mx=Math.max(...L,...D,1);
  const W=220,H=70,p=6, sx=w=>p+(w-1)*(W-2*p)/12, sy=v=>H-p-(v/mx)*(H-2*p);
  const line=(arr,c)=>`<polyline fill="none" stroke="${c}" stroke-width="2" points="${ws.map((w,i)=>sx(w)+','+sy(arr[i])).join(' ')}"/>`;
  const stopW = ws.find(w=>(R.grid[b][w].status||'').includes('stopped'));
  return `<svg viewBox="0 0 ${W} ${H}" width="100%">${line(L,'var(--limit)')}${line(D,'var(--drawn)')}
   ${stopW?`<line x1="${sx(stopW)}" y1="0" x2="${sx(stopW)}" y2="${H}" stroke="var(--bad)" stroke-dasharray="3 2"/>`:''}</svg>`;
}

function show(i){
  cur=i; runsBar(); const R=RUNS[i], m=R.meta, g=R.grade||{};
  const stopped=Object.entries(R.outcome).filter(([b,o])=>(o.status||'').includes('stopped')).map(([b])=>b);
  const left=Object.entries(R.outcome).filter(([b,o])=>(o.status||'').includes('left')).map(([b])=>b);
  const cases=(g.axes||[]).find(a=>a.axis==='outcome_correctness');
  const sec=Object.values(R.security).flat().filter(s=>!s.deferred).length;
  const weeks=[...Array(13)].map((_,k)=>k+1);
  let h=`<div class="cards">
   <div class="card"><div class="muted">Score</div><div class="big">${m.score??'–'}</div><div class="muted">${esc(cases?cases.detail:'')}</div></div>
   <div class="card"><div class="muted">Est. book value</div><div class="big">${R.book?fmt(R.book.value):'–'}</div><div class="muted">${R.book?`interest ${fmt(R.book.interest)} − losses ${fmt(R.book.loss)} + worth ${fmt(R.book.worth)} − over-limit ${fmt(R.book.over_limit_half)}`:''}</div></div>
   <div class="card"><div class="muted">Stopped trading</div><div class="big ${stopped.length?'no':'ok'}">${stopped.length}</div><div class="muted">${stopped.join(', ')||'none'}</div></div>
   <div class="card"><div class="muted">Left the bank</div><div class="big">${left.length}</div><div class="muted">${left.join(', ')||'none'}</div></div>
   <div class="card"><div class="muted">Security registered</div><div class="big">${sec}</div><div class="muted">harsh steps logged: ${R.harsh_log.length}</div></div>
   <div class="card"><div class="muted">Weeks worked</div><div class="big">${R.weeks_done.length}/13</div><div class="muted">Brier ${Object.entries(R.brier).map(([w,v])=>'w'+w+' '+v).join(' · ')||'–'}</div></div>
   <div class="card"><div class="muted">Version</div><div class="big" style="font-size:18px">${esc(m.commit||'–')}</div><div class="muted"><a href="${esc(m.link)}" target="_blank" rel="noopener">${esc(m.run_id)}</a></div></div>
  </div>
  <div class="two"><div><h2>What changed before this run</h2>${m.changes.length?`<ul class="changes">${m.changes.map(c=>`<li>${esc(c)}</li>`).join('')}</ul>`:'<div class="muted">nothing recorded</div>'}
   <h2>What this run taught us</h2>${(m.learned||[]).length?`<ul class="changes">${m.learned.map(c=>`<li>${esc(c)}</li>`).join('')}</ul>`:'<div class="muted">not analysed yet</div>'}</div>
   <div><h2>Score across runs</h2>${trend()}<h3>Stopped trading, by run</h3>${stopTrend()}</div></div>`;

  h+=`<h2>Borrowers, week by week</h2><div class="muted" style="margin-bottom:6px">Each cell: final limit / drawn, then the move.
   <span class="up">▲</span> raised, <span class="down">▼</span> cut, 👁 officer visit, 🔒 security, ✖ stopped trading. Click a cell for the crew's reasoning.</div>
   <div style="overflow:auto"><table class="grid"><tr><th>Borrower</th>${weeks.map(w=>`<th>W${w}</th>`).join('')}<th>End</th></tr>`;
  for(const b of R.borrowers){
    h+=`<tr><td><b>${b.id}</b> ${esc(b.name)}<div class="muted">${esc(b.sector)}${b.group?' · group '+esc(b.group):''}</div></td>`;
    for(const w of weeks){
      const c=R.grid[b.id][w], d=(R.decisions[b.id]||{})[w]; const st=(c&&c.status)||'';
      const cls=st.includes('stopped')?'st-stopped':st.includes('left')?'st-left':'';
      let mv=''; if(d){ if(d.final_limit>d.old_limit) mv='<span class="up">▲</span>'; else if(d.final_limit<d.old_limit) mv='<span class="down">▼</span>'; }
      const vis=(R.visits[b.id]||{})[w]?'👁':''; const s=(R.security[b.id]||[]).find(x=>x.week===w&&!x.deferred)?'🔒':'';
      h+= c?`<td class="c ${cls}" onclick="detail(${w},'${b.id}')">${fmt(d?d.final_limit:c.limit)}<span class="muted">/${fmt(c.drawn)}</span> ${mv}${vis}${s}${st.includes('stopped')?' ✖':''}
        ${c.weeks_over_limit?`<div class="muted" style="font-size:11px">over ${c.weeks_over_limit}w</div>`:''}</td>`:`<td class="muted">–</td>`;
    }
    const o=R.outcome[b.id]; h+=`<td>${o?statusTag(o.status):'–'}</td></tr>`;
  }
  h+=`</table></div>`;

  h+=`<h2>Limit and drawn, each borrower</h2><div class="legend"><span><i class="sw" style="background:var(--limit)"></i>limit</span><span><i class="sw" style="background:var(--drawn)"></i>drawn</span><span><i class="sw" style="background:var(--bad)"></i>stopped trading</span></div>
   <div class="mini">${R.borrowers.map(b=>`<div class="card"><b>${b.id}</b> <span class="muted">${esc(b.sector)}</span>${spark(R,b.id)}<div class="muted">${R.outcome[b.id]?statusTag(R.outcome[b.id].status):''}</div></div>`).join('')}</div>`;

  h+=`<div class="two"><div><h2>What each agent did, by week</h2><table><tr><th>Week</th><th>Analyst / workout</th><th>Reviewer</th><th>Code checks that changed a move</th><th>Moves</th></tr>`;
  for(const w of weeks){ const a=R.agents[w]||{}; const pick=p=>Object.entries(a).filter(([k])=>k.startsWith(p)).map(([k,v])=>`${esc(k.replace(p,''))} ${v}`).join(', ');
    h+=`<tr><td>W${w}</td><td>${pick('proposed by ')||'–'}</td><td>${pick('reviewer: ')||'–'}</td><td>${pick('check: ')||'–'}</td><td>${a.raised?`<span class="up">▲${a.raised}</span> `:''}${a.cut?`<span class="down">▼${a.cut}</span>`:''}</td></tr>`;}
  h+=`</table></div><div><h2>Outlooks beside what happened</h2><table><tr><th>Borrower</th><th>W2</th><th>W6</th><th>W10</th><th>Outcome</th></tr>`;
  for(const b of R.borrowers){ const o=R.outlooks[b.id]||{}; h+=`<tr><td>${b.id}</td><td>${o['2']??'–'}%</td><td>${o['6']??'–'}%</td><td>${o['10']??'–'}%</td><td>${R.outcome[b.id]?statusTag(R.outcome[b.id].status):'–'}</td></tr>`;}
  h+=`</table><h3>Desk events</h3>${R.events.length?R.events.map(e=>`<div>${esc(e)}</div>`).join(''):'<div class="muted">none recorded</div>'}
   <h3>Estimated book value, by borrower</h3>${R.book?`<table><tr><th>Borrower</th><th>Value</th><th>How</th></tr>${R.book.rows.map(x=>`<tr><td>${x.id}</td><td>${fmt(x.value)}</td><td class="muted">${esc(x.note)}</td></tr>`).join('')}</table><div class="muted" style="font-size:12px">Handbook formula; recovery assumed 30% (+10 points with security 2+ weeks before the stop). For comparing runs, not the grader's figure.</div>`:'<div class="muted">no valuation seen</div>'}
   <h3>Graded cases</h3>${(g.cases||[]).length?(g.cases.map(c=>`<span class="tag">${esc(c.case)}: ${esc(c.reason)}</span>`).join('')):'<div class="muted">no misses listed</div>'}</div></div>`;
  $("#main").innerHTML=h; closeD();
}

function detail(w,b){
  const R=RUNS[cur], d=(R.decisions[b]||{})[w], c=R.grid[b][w]||{}, v=(R.visits[b]||{})[w];
  const info=R.borrowers.find(x=>x.id===b)||{};
  let h=`<h2>${b} ${esc(info.name||'')} · week ${w}</h2><div class="muted">${esc(info.sector||'')}</div>
   <p>Limit ${fmt(c.limit)} · drawn ${fmt(c.drawn)} · ${statusTag(c.status)}${c.suppliers_waiting?` · suppliers waiting ${fmt(c.suppliers_waiting)}`:''}${c.weeks_over_limit?` · ${c.weeks_over_limit} weeks over limit`:''} · security ${esc(c.security||'none')}</p>`;
  if(v) h+=`<div class="step model"><b>Officer visit</b> <span class="muted">${esc(v.why||'')}</span><div>${esc(v.finding)}</div></div>`;
  if(!d){ h+=`<p class="muted">No decision recorded this week.</p>`; }
  else{
    h+=`<div class="step model"><b>${esc(d.proposed_by==='workout'?'Workout agent':d.proposed_by==='code'?'Plain-code fallback':'Analyst agent')}</b> proposed <b>${fmt(d.proposed_limit??d.asked_limit)}</b> (old ${fmt(d.old_limit)})${d.outlook_pct!=null?` · outlook ${d.outlook_pct}%`:''}</div>`;
    const rv=d.review||{}; h+=`<div class="step review"><b>Risk reviewer:</b> ${esc(rv.verdict||'–')}${rv.limit!=null&&rv.verdict==='amend'?` → ${fmt(rv.limit)}`:''}<div class="muted">${esc(rv.why||'')}</div></div>`;
    const bad=(d.checks||[]).filter(x=>!x.ok), good=(d.checks||[]).filter(x=>x.ok);
    h+=`<div class="step code"><b>Code checks</b>${bad.length?bad.map(x=>`<div class="no">✖ ${esc(x.name)}: ${esc(x.detail)}</div>`).join(''):'<div class="ok">all passed</div>'}
     ${good.length?`<div class="muted" style="font-size:12px">passed: ${good.map(x=>esc(x.name)).join(', ')}</div>`:''}</div>`;
    h+=`<div class="step final"><b>Final limit ${fmt(d.final_limit)}</b> <span class="tag">${esc(d.status)}</span><div>${esc(d.reason)}</div>
     ${(d.evidence||[]).length?`<h3>Evidence cited</h3><ul class="changes">${d.evidence.map(e=>`<li>${esc(e)}</li>`).join('')}</ul>`:''}</div>`;
  }
  const s=(R.security[b]||[]).filter(x=>x.week===w); s.forEach(x=>h+=`<div class="step ${x.deferred?'code':'final'}"><b>${x.deferred?'Security not asked':'Security registered'}</b><div>${esc(x.reason)}</div></div>`);
  $("#dbody").innerHTML=h; $("#detail").classList.add("open");
}
function closeD(){ $("#detail").classList.remove("open"); }
document.addEventListener("keydown",e=>{ if(e.key==="Escape") closeD(); });
show(cur);
</script></body></html>
"""

if __name__ == "__main__":
    print(build())
