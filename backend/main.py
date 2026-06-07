"""
Healthcare Market Segmentation AI Agent — FastAPI Backend
Python 3.11 | FastAPI | SQLite | Azure OpenAI (optional)
"""

from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse, FileResponse, HTMLResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
from typing import Optional
import os, io, datetime

from data import MARKETS, SEGMENTS, MARKET_DATA, THRESHOLDS

# ── Optional OpenAI ──────────────────────────────────────────────────────────
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
OPENAI_MODEL   = os.getenv("OPENAI_MODEL", "gpt-4.5")
USE_AI         = bool(OPENAI_API_KEY)

if USE_AI:
    try:
        from openai import OpenAI
        ai_client = OpenAI(api_key=OPENAI_API_KEY)
        print(f"✅  OpenAI connected (model: {OPENAI_MODEL})")
    except Exception as e:
        USE_AI = False
        print(f"⚠️  OpenAI unavailable: {e} — running in offline mode")
else:
    print("ℹ️  No OPENAI_API_KEY found — running in offline mode")

# ── In-memory chat store (replace with PostgreSQL for production) ─────────────
chat_history: list[dict] = []
research_log: list[dict] = []

# ── App ────────────────────────────────────────────────────────────────────────
app = FastAPI(title="Healthcare Market Segmentation AI Agent", version="1.0.0")

BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIST = BASE_DIR / "frontend" / "dist"
FRONTEND_INDEX = FRONTEND_DIST / "index.html"

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

if (FRONTEND_DIST / "assets").is_dir():
    app.mount("/assets", StaticFiles(directory=FRONTEND_DIST / "assets"), name="assets")

# ── Pydantic models ───────────────────────────────────────────────────────────
class ChatRequest(BaseModel):
    message: str
    market: Optional[str] = None
    segment: Optional[str] = None
    session_id: Optional[str] = "default"

class ResearchRequest(BaseModel):
    market: str
    segment: str

# ── Root — helpful redirect ───────────────────────────────────────────────────
@app.get("/", include_in_schema=False)
def root():
    if FRONTEND_INDEX.exists():
        return FileResponse(FRONTEND_INDEX)

    return HTMLResponse("""
    <!doctype html><html><head><meta charset=utf-8>
    <title>Unilabs Market Segmentation Agent — Backend</title>
    <style>body{font-family:system-ui,sans-serif;background:#1F3864;display:flex;align-items:center;
    justify-content:center;height:100vh;margin:0}
    .card{background:#fff;border-radius:20px;padding:40px 48px;max-width:460px;text-align:center;box-shadow:0 20px 60px rgba(0,0,0,.3)}
    h2{color:#1F3864;margin:0 0 8px}p{color:#64748b;margin:0 0 24px;font-size:14px}
    .btn{display:inline-block;background:#1D9E75;color:#fff;padding:12px 28px;border-radius:12px;
    text-decoration:none;font-weight:600;font-size:15px;transition:background .15s}
    .btn:hover{background:#157A5A}
    .api{margin-top:16px;font-size:12px;color:#94a3b8}
    .api a{color:#1F3864;text-decoration:none;font-weight:500}
    </style></head><body>
    <div class="card">
      <h2>✅ Backend is running</h2>
      <p>The FastAPI backend is healthy.<br>Open the React frontend to use the agent.</p>
      <a href="http://localhost:5173" class="btn">Open Agent UI →</a>
      <p class="api">API docs: <a href="/docs">/docs</a> &nbsp;|&nbsp; Health: <a href="/api/health">/api/health</a></p>
    </div></body></html>""")

# ── Health ────────────────────────────────────────────────────────────────────
@app.get("/api/health")
def health():
    return {
        "status": "ok",
        "openai": "connected" if USE_AI else "offline",
        "azure_openai": "connected" if USE_AI else "offline",
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "markets_available": list(MARKETS.keys()),
        "segments_available": list(SEGMENTS.keys()),
    }

# ── Markets & Segments ────────────────────────────────────────────────────────
@app.get("/api/markets")
def get_markets():
    result = []
    for code, info in MARKETS.items():
        available_segs = [s for s in SEGMENTS if code in MARKET_DATA and s in MARKET_DATA[code]]
        result.append({**info, "code": code, "segments": available_segs})
    return result

@app.get("/api/segments")
def get_segments():
    return [{"key": k, **v} for k, v in SEGMENTS.items()]

# ── Research ───────────────────────────────────────────────────────────────────
@app.post("/api/research")
def trigger_research(req: ResearchRequest):
    market, segment = req.market.upper(), req.segment.lower()
    if market not in MARKET_DATA or segment not in MARKET_DATA.get(market, {}):
        raise HTTPException(404, f"No data for {market} / {segment}")

    data = MARKET_DATA[market][segment]
    universe = sum(sum(row) for row in data["matrix"])  # derive from matrix
    entry = {
        "market": market,
        "segment": segment,
        "fetched_at": datetime.datetime.utcnow().isoformat(),
        "universe": universe,
        "ivd_market_usd_m": data["ivd_market_usd_m"],
        "sources": data["sources"],
        "key_stats": data["key_stats"],
        "thresholds": THRESHOLDS.get(segment, {}),
        "market_info": MARKETS[market],
        "segment_info": SEGMENTS[segment],
    }
    research_log.append(entry)
    return entry

@app.get("/api/research/{market}/{segment}")
def get_research(market: str, segment: str):
    market, segment = market.upper(), segment.lower()
    if market not in MARKET_DATA or segment not in MARKET_DATA.get(market, {}):
        raise HTTPException(404, f"No data for {market} / {segment}")
    data = MARKET_DATA[market][segment]
    universe = sum(sum(row) for row in data["matrix"])
    return {
        "market": market, "segment": segment,
        "universe": universe,
        "ivd_market_usd_m": data["ivd_market_usd_m"],
        "sources": data["sources"],
        "key_stats": data["key_stats"],
        "thresholds": THRESHOLDS.get(segment, {}),
        "market_info": MARKETS[market],
        "segment_info": SEGMENTS[segment],
    }

# ── Matrix ─────────────────────────────────────────────────────────────────────
@app.get("/api/matrix/{market}/{segment}")
def get_matrix(market: str, segment: str):
    market, segment = market.upper(), segment.lower()
    if market not in MARKET_DATA or segment not in MARKET_DATA.get(market, {}):
        raise HTTPException(404, f"No data for {market} / {segment}")

    data = MARKET_DATA[market][segment]
    universe = sum(sum(row) for row in data["matrix"])  # derive from matrix
    thresholds = THRESHOLDS.get(segment, {})
    rows = ["HIGH", "MEDIUM", "LOW", "VERY_LOW", "NO_REVENUE"]
    cols = ["High Potential", "Medium Potential", "Low Potential", "Unknown"]

    matrix_out = []
    for ri, row_key in enumerate(rows):
        row_data = []
        for ci, col_label in enumerate(cols):
            val = data["matrix"][ri][ci]
            is_protect = [ri, ci] in data["protect"]
            is_atrisk  = [ri, ci] in data["at_risk"]
            row_data.append({
                "value": val,
                "zone": "protect" if is_protect else ("at_risk" if is_atrisk else "neutral"),
                "row": row_key,
                "col": col_label,
                "threshold": thresholds.get(row_key, ""),
            })
        row_total = sum(data["matrix"][ri])
        matrix_out.append({
            "row_key": row_key,
            "threshold": thresholds.get(row_key, ""),
            "cells": row_data,
            "row_total": row_total,
        })

    col_totals = [sum(data["matrix"][ri][ci] for ri in range(5)) for ci in range(4)]
    return {
        "market": market,
        "segment": segment,
        "market_info": MARKETS[market],
        "segment_info": SEGMENTS[segment],
        "universe": universe,
        "matrix": matrix_out,
        "col_totals": col_totals,
        "grand_total": data["universe"],
        "protect_count": data["protect_count"],
        "at_risk_count": data["at_risk_count"],
        "col_labels": cols,
        "thresholds": thresholds,
    }

# ── Chat ───────────────────────────────────────────────────────────────────────
def build_context(market: str, segment: str) -> str:
    """Build a rich system context string from the real data."""
    m, s = market.upper(), segment.lower()
    if m not in MARKET_DATA or s not in MARKET_DATA.get(m, {}):
        return "No market data loaded."
    data = MARKET_DATA[m][s]
    minfo = MARKETS.get(m, {})
    sinfo = SEGMENTS.get(s, {})
    threshs = THRESHOLDS.get(s, {})
    rows = ["HIGH", "MEDIUM", "LOW", "VERY_LOW", "NO_REVENUE"]
    mat = data["matrix"]
    lines = [
        f"Market: {minfo.get('name', m)} ({m}) | Segment: {sinfo.get('label', s)}",
        f"Total universe: {data['universe']:,}",
        f"IVD market size: USD {data['ivd_market_usd_m']}M",
        f"Accounts to PROTECT: {data['protect_count']:,}",
        f"Accounts AT-RISK: {data['at_risk_count']:,}",
        "",
        "Segmentation matrix (Historical Revenue × Growth Potential):",
        "           | High Pot | Med Pot | Low Pot | Unknown | TOTAL",
    ]
    for ri, rk in enumerate(rows):
        row_total = sum(mat[ri])
        thresh = threshs.get(rk, rk)
        vals = " | ".join(f"{mat[ri][ci]:>8,}" for ci in range(4))
        lines.append(f"{thresh:<22} | {vals} | {row_total:>7,}")
    lines.append("")
    lines.append("Key statistics:")
    for stat in data.get("key_stats", []):
        lines.append(f"  - {stat['label']}: {stat['value']}")
    lines.append("")
    lines.append("Data sources:")
    for src in data.get("sources", []):
        lines.append(f"  - {src['name']}")
    return "\n".join(lines)

def smart_fallback(message: str, market: str, segment: str) -> str:
    """Rule-based intelligent chat when Azure OpenAI is not available."""
    msg_lower = message.lower()
    m, s = market.upper() if market else "", segment.lower() if segment else ""

    if not m or not s or m not in MARKET_DATA or s not in MARKET_DATA.get(m, {}):
        return (
            "Please select a market and segment first using the Research panel, "
            "then I can answer questions about the segmentation data. "
            "I can help you understand account counts, revenue tiers, protect/at-risk zones, "
            "and data sources."
        )

    data = MARKET_DATA[m][s]
    minfo = MARKETS[m]
    sinfo = SEGMENTS[s]
    threshs = THRESHOLDS.get(s, {})
    rows = ["HIGH", "MEDIUM", "LOW", "VERY_LOW", "NO_REVENUE"]
    mat = data["matrix"]

    # Universe / total
    if any(w in msg_lower for w in ["total", "universe", "how many", "how large", "size of"]):
        return (
            f"The **{sinfo['label']}** universe in **{minfo['name']}** contains "
            f"**{data['universe']:,}** accounts in scope for Unilabs commercial engagement. "
            f"Of these, **{data['protect_count']:,}** are prioritised as *protect* accounts "
            f"(teal zones) and **{data['at_risk_count']:,}** are flagged as *at-risk* (amber zones). "
            f"The remaining accounts are low-priority or no-revenue."
        )

    # Protect zone
    if any(w in msg_lower for w in ["protect", "teal", "priority", "key account"]):
        pct = round(data["protect_count"] / data["universe"] * 100, 1)
        return (
            f"In **{minfo['name']}**, there are **{data['protect_count']:,}** *protect* accounts "
            f"({pct}% of the universe). These are the HIGH-revenue tier (all potential columns) "
            f"and the top MEDIUM-tier accounts with High or Medium potential. "
            f"These accounts generate the majority of current Unilabs revenue and should receive "
            f"the most frequent field visits — typically 3–6 touchpoints per year depending on "
            f"account size."
        )

    # At-risk zone
    if any(w in msg_lower for w in ["at risk", "at-risk", "amber", "risk", "churn"]):
        return (
            f"There are **{data['at_risk_count']:,}** at-risk accounts in the "
            f"**{minfo['name']} {sinfo['label']}** segment. These are accounts in the LOW "
            f"revenue tier with Medium or Low potential, and MEDIUM-tier accounts with Low "
            f"or Unknown potential. They represent a churn risk if engagement drops. "
            f"A targeted recovery programme with 2–3 visits per year is recommended."
        )

    # HIGH tier
    if "high" in msg_lower and any(w in msg_lower for w in ["tier", "revenue", "segment", "row"]):
        row_total = sum(mat[0])
        thresh = threshs.get("HIGH", "≥ high threshold")
        return (
            f"The **HIGH** revenue tier ({thresh}) in **{minfo['name']}** contains "
            f"**{row_total:,}** {sinfo['label'].lower()}. Breakdown by potential: "
            f"High potential: {mat[0][0]:,} | Medium potential: {mat[0][1]:,} | "
            f"Low potential: {mat[0][2]:,} | Unknown: {mat[0][3]:,}. "
            f"All HIGH-tier accounts are in the *protect* zone and should be managed as A-accounts."
        )

    # IVD market
    if any(w in msg_lower for w in ["ivd", "market size", "market value", "diagnostic"]):
        return (
            f"The **{minfo['name']}** IVD (In Vitro Diagnostics) market is estimated at "
            f"**USD {data['ivd_market_usd_m']}M** (2024/2025). "
            f"Hospital and reference laboratories account for approximately 51% of this market. "
            f"The segment is growing at a CAGR of approximately 3–5% driven by point-of-care "
            f"testing adoption, ageing populations, and expanding chronic disease management."
        )

    # Sources
    if any(w in msg_lower for w in ["source", "data", "where", "reference", "verified"]):
        src_list = "\n".join(f"  • {s['name']}" for s in data["sources"])
        return (
            f"The **{minfo['name']} {sinfo['label']}** segmentation is based on the following "
            f"verified public sources:\n{src_list}\n\n"
            f"Data was fetched and normalised in May/June 2026. All sources are official government "
            f"registries, statutory health authorities, or established market research providers."
        )

    # No revenue
    if any(w in msg_lower for w in ["no revenue", "prospect", "new", "target"]):
        row_total = sum(mat[4])
        return (
            f"There are **{row_total:,}** accounts in the **NO REVENUE** tier for "
            f"**{minfo['name']} {sinfo['label']}** — these are prospects with no current "
            f"Unilabs lab supply relationship. "
            f"The highest-priority prospects are those in the High and Medium potential columns "
            f"({mat[4][0]:,} and {mat[4][1]:,} accounts respectively). "
            f"These should be targeted via outreach campaigns after protect accounts are secured."
        )

    # Comparison or ranking
    if any(w in msg_lower for w in ["compare", "vs", "versus", "rank", "best", "largest"]):
        return (
            f"Across the supported markets, here is a quick comparison for the **{sinfo['label']}** segment:\n"
            + "\n".join(
                f"  • **{MARKETS[mc]['name']}** ({mc}): {MARKET_DATA[mc][s]['universe']:,} accounts | "
                f"Protect: {MARKET_DATA[mc][s]['protect_count']:,} | IVD: USD {MARKET_DATA[mc][s]['ivd_market_usd_m']}M"
                for mc in MARKET_DATA if s in MARKET_DATA[mc]
            )
        )

    # Key stats
    if any(w in msg_lower for w in ["stat", "fact", "key", "insight", "summary"]):
        stats = "\n".join(f"  • {st['label']}: **{st['value']}**" for st in data.get("key_stats", []))
        return f"Key statistics for **{minfo['name']} {sinfo['label']}**:\n{stats}"

    # Default helpful response
    return (
        f"I can help you analyse the **{minfo['name']} {sinfo['label']}** segmentation. "
        f"Try asking me about:\n"
        f"  • Total universe size\n"
        f"  • Protect and at-risk account counts\n"
        f"  • HIGH / MEDIUM / LOW revenue tier breakdowns\n"
        f"  • IVD market size\n"
        f"  • Data sources\n"
        f"  • No-revenue prospects\n"
        f"  • Comparison across markets"
    )

@app.post("/api/chat")
def chat(req: ChatRequest):
    market = (req.market or "").upper()
    segment = (req.segment or "").lower()
    user_msg = req.message.strip()

    if not user_msg:
        raise HTTPException(400, "Empty message")

    # Build context
    context = build_context(market, segment)

    if USE_AI:
        try:
            system_prompt = (
                "You are a healthcare market segmentation analyst at Unilabs. "
                "You have deep expertise in IVD (In Vitro Diagnostics) commercial strategy, "
                "European healthcare systems, and provider segmentation. "
                "Answer questions concisely and accurately using the data provided. "
                "Use markdown formatting. Always cite specific numbers from the data.\n\n"
                f"CURRENT MARKET DATA:\n{context}"
            )
            response = ai_client.chat.completions.create(
                model=OPENAI_MODEL,
                messages=[
                    {"role": "system", "content": system_prompt},
                    *[{"role": m["role"], "content": m["content"]} for m in chat_history[-10:]],
                    {"role": "user", "content": user_msg},
                ],
                max_tokens=1024,
                temperature=0.3,
            )
            answer = response.choices[0].message.content
        except Exception as e:
            answer = smart_fallback(user_msg, market, segment)
    else:
        answer = smart_fallback(user_msg, market, segment)

    chat_history.append({"role": "user", "content": user_msg,
                          "market": market, "segment": segment,
                          "timestamp": datetime.datetime.utcnow().isoformat()})
    chat_history.append({"role": "assistant", "content": answer,
                          "timestamp": datetime.datetime.utcnow().isoformat()})

    return {
        "message": answer,
        "openai_used": USE_AI,
        "market": market,
        "segment": segment,
    }

@app.get("/api/chat/history")
def get_chat_history(limit: int = 50):
    return chat_history[-limit:]

@app.delete("/api/chat/history")
def clear_chat():
    chat_history.clear()
    return {"status": "cleared"}

# ── Export (Excel) ─────────────────────────────────────────────────────────────
@app.get("/api/export/{market}/{segment}")
def export_excel(market: str, segment: str):
    market, segment = market.upper(), segment.lower()
    if market not in MARKET_DATA or segment not in MARKET_DATA.get(market, {}):
        raise HTTPException(404, f"No data for {market} / {segment}")

    try:
        import openpyxl
        from openpyxl.styles import PatternFill, Font, Alignment, Border, Side
    except ImportError:
        raise HTTPException(500, "openpyxl not installed. Run: pip install openpyxl")

    data  = MARKET_DATA[market][segment]
    minfo = MARKETS[market]
    sinfo = SEGMENTS[segment]
    threshs = THRESHOLDS.get(segment, {})

    wb = openpyxl.Workbook()

    def fill(hex_): return PatternFill("solid", fgColor=hex_)
    def font_(bold=False, sz=10, color="000000", italic=False):
        return Font(bold=bold, size=sz, color=color, italic=italic, name="Calibri")
    def align_(h="center", v="center", wrap=True):
        return Alignment(horizontal=h, vertical=v, wrap_text=wrap)
    def thin_border():
        s = Side(style="thin", color="BFBFBF")
        return Border(left=s, right=s, top=s, bottom=s)

    NAVY, TEAL, AMBER = "1F3864", "1D9E75", "EF9F27"
    L_TEAL, L_AMBER, L_GREY = "E8F5F0", "FEF3DC", "F2F2F2"

    # Sheet 1: Matrix
    ws = wb.active
    ws.title = "Segmentation Matrix"
    ws.column_dimensions["A"].width = 32
    for col in "BCDEF":
        ws.column_dimensions[col].width = 14

    ws.merge_cells("A1:F1")
    ws["A1"] = f"{minfo['name']} — {sinfo['label']} Segmentation Matrix (2026)"
    ws["A1"].font = font_(bold=True, sz=14, color="FFFFFF")
    ws["A1"].fill = fill(NAVY)
    ws["A1"].alignment = align_()
    ws.row_dimensions[1].height = 28

    ws.merge_cells("A2:F2")
    ws["A2"] = f"Universe: {data['universe']:,} | Protect: {data['protect_count']:,} | At-Risk: {data['at_risk_count']:,} | IVD Market: USD {data['ivd_market_usd_m']}M"
    ws["A2"].font = font_(sz=9, italic=True, color="595959")
    ws["A2"].alignment = align_(h="left")

    cols_lbl = ["High Potential", "Medium Potential", "Low Potential", "Unknown", "ROW TOTAL"]
    for ci, lbl in enumerate(["Historical Revenue"] + cols_lbl, 1):
        c = ws.cell(row=4, column=ci, value=lbl)
        c.font = font_(bold=True, color="FFFFFF")
        c.fill = fill(NAVY)
        c.alignment = align_()
        c.border = thin_border()
    ws.row_dimensions[4].height = 22

    rows_key = ["HIGH", "MEDIUM", "LOW", "VERY_LOW", "NO_REVENUE"]
    for ri, rk in enumerate(rows_key):
        row = 5 + ri
        thresh = threshs.get(rk, rk)
        c0 = ws.cell(row=row, column=1, value=f"{rk.replace('_',' ')}\n({thresh})")
        c0.font = font_(bold=True, sz=9)
        c0.fill = fill("D9D9D9" if rk == "NO_REVENUE" else L_GREY)
        c0.alignment = align_(h="left")
        c0.border = thin_border()
        ws.row_dimensions[row].height = 32

        for ci in range(4):
            val = data["matrix"][ri][ci]
            is_p = [ri, ci] in data["protect"]
            is_a = [ri, ci] in data["at_risk"]
            c = ws.cell(row=row, column=ci+2, value=val)
            c.fill = fill(L_TEAL if is_p else (L_AMBER if is_a else ("F2F2F2" if rk=="NO_REVENUE" else "FFFFFF")))
            c.font = font_(bold=is_p, sz=11)
            c.alignment = align_()
            c.border = thin_border()

        row_total = sum(data["matrix"][ri])
        ct = ws.cell(row=row, column=6, value=row_total)
        ct.font = font_(bold=True)
        ct.fill = fill("D9D9D9")
        ct.alignment = align_()
        ct.border = thin_border()

    # Column totals row
    col_row = 10
    ws.cell(row=col_row, column=1, value="COLUMN TOTAL").font = font_(bold=True, color="FFFFFF")
    ws.cell(row=col_row, column=1).fill = fill(NAVY)
    ws.cell(row=col_row, column=1).alignment = align_(h="left")
    ws.cell(row=col_row, column=1).border = thin_border()
    for ci in range(4):
        ct_val = sum(data["matrix"][ri][ci] for ri in range(5))
        c = ws.cell(row=col_row, column=ci+2, value=ct_val)
        c.font = font_(bold=True, color="FFFFFF")
        c.fill = fill(NAVY)
        c.alignment = align_()
        c.border = thin_border()
    ws.cell(row=col_row, column=6, value=data["universe"]).font = font_(bold=True, color="FFFFFF")
    ws.cell(row=col_row, column=6).fill = fill(NAVY)
    ws.cell(row=col_row, column=6).alignment = align_()
    ws.cell(row=col_row, column=6).border = thin_border()

    # Sheet 2: Sources
    ws2 = wb.create_sheet("Data Sources")
    ws2.column_dimensions["A"].width = 40
    ws2.column_dimensions["B"].width = 60
    ws2.merge_cells("A1:B1")
    ws2["A1"] = "Data Sources"
    ws2["A1"].font = font_(bold=True, sz=13, color="FFFFFF")
    ws2["A1"].fill = fill(NAVY)
    ws2["A1"].alignment = align_()
    for ri, src in enumerate(data["sources"], 3):
        ws2.cell(row=ri, column=1, value=src["name"]).font = font_(sz=10)
        ws2.cell(row=ri, column=2, value=src["url"]).font = font_(sz=10, color="1F3864")
        ws2.cell(row=ri, column=1).border = thin_border()
        ws2.cell(row=ri, column=2).border = thin_border()

    # Stream to response
    buf = io.BytesIO()
    wb.save(buf)
    buf.seek(0)
    filename = f"NL_Segmentation_{market}_{segment}_{datetime.date.today()}.xlsx"
    return StreamingResponse(
        buf,
        media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )

@app.get("/{full_path:path}", include_in_schema=False)
def serve_frontend(full_path: str):
    if full_path.startswith("api/"):
        raise HTTPException(404, "API endpoint not found")

    requested_file = FRONTEND_DIST / full_path
    if requested_file.is_file():
        return FileResponse(requested_file)

    if FRONTEND_INDEX.exists():
        return FileResponse(FRONTEND_INDEX)

    return root()

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", "8000"))
    uvicorn.run("main:app", host="0.0.0.0", port=port, reload=True)
