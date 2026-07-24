"""Compounder offline dashboard — a self-contained local web app.

Zero third-party dependencies (standard library only). It:
  - lists and renders the research reports in investing/reports/
  - runs the offline valuation tools (market cap, owner earnings, DCF, reverse DCF,
    margin of safety, Graham number, quality score, Benford) from a browser form

Everything runs locally on 127.0.0.1 — no network, no data leaves the machine.

Run from the repo root:  python3 -m investing.app.dashboard
"""

from __future__ import annotations

import html
import os
import re
import threading
import webbrowser
from decimal import Decimal
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs, quote, urlparse

from investing.tools import (
    benford_anomaly_report,
    dcf_value,
    graham_number,
    margin_of_safety,
    market_cap,
    owner_earnings,
    quality_score,
    reverse_dcf_growth,
)

REPO_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
REPORTS_DIR = os.path.join(REPO_ROOT, "investing", "reports")

# --------------------------------------------------------------------------- #
# Minimal, dependency-free Markdown -> HTML (handles the subset our reports use)
# --------------------------------------------------------------------------- #


def _inline(text: str) -> str:
    text = html.escape(text)
    text = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return text


def md_to_html(md: str) -> str:
    lines = md.split("\n")
    out: list[str] = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]

        # fenced code block
        if line.strip().startswith("```"):
            i += 1
            buf = []
            while i < n and not lines[i].strip().startswith("```"):
                buf.append(html.escape(lines[i]))
                i += 1
            i += 1  # skip closing fence
            out.append('<pre class="codeblock">' + "\n".join(buf) + "</pre>")
            continue

        # table: a | row followed by a |---| separator
        if "|" in line and i + 1 < n and re.match(r"^\s*\|?[\s:|-]+\|[\s:|-]*$", lines[i + 1]):
            header = [c.strip() for c in line.strip().strip("|").split("|")]
            i += 2  # skip header + separator
            rows = []
            while i < n and "|" in lines[i] and lines[i].strip():
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            thead = "".join(f"<th>{_inline(c)}</th>" for c in header)
            tbody = ""
            for r in rows:
                tbody += "<tr>" + "".join(f"<td>{_inline(c)}</td>" for c in r) + "</tr>"
            out.append(f"<table><thead><tr>{thead}</tr></thead><tbody>{tbody}</tbody></table>")
            continue

        # heading
        m = re.match(r"^(#{1,6})\s+(.*)$", line)
        if m:
            lvl = len(m.group(1))
            out.append(f"<h{lvl}>{_inline(m.group(2))}</h{lvl}>")
            i += 1
            continue

        # horizontal rule
        if re.match(r"^\s*([-*_])\1\1+\s*$", line):
            out.append("<hr>")
            i += 1
            continue

        # blockquote
        if line.startswith(">"):
            buf = []
            while i < n and lines[i].startswith(">"):
                buf.append(_inline(lines[i].lstrip("> ").rstrip()))
                i += 1
            out.append("<blockquote>" + "<br>".join(buf) + "</blockquote>")
            continue

        # lists
        if re.match(r"^\s*[-*]\s+", line):
            buf = []
            while i < n and re.match(r"^\s*[-*]\s+", lines[i]):
                buf.append("<li>" + _inline(re.sub(r"^\s*[-*]\s+", "", lines[i])) + "</li>")
                i += 1
            out.append("<ul>" + "".join(buf) + "</ul>")
            continue
        if re.match(r"^\s*\d+\.\s+", line):
            buf = []
            while i < n and re.match(r"^\s*\d+\.\s+", lines[i]):
                buf.append("<li>" + _inline(re.sub(r"^\s*\d+\.\s+", "", lines[i])) + "</li>")
                i += 1
            out.append("<ol>" + "".join(buf) + "</ol>")
            continue

        # blank line
        if not line.strip():
            i += 1
            continue

        # paragraph (gather until blank)
        buf = [line]
        i += 1
        while i < n and lines[i].strip() and not re.match(r"^(#{1,6}\s|\s*[-*]\s|\s*\d+\.\s|>|```)", lines[i]) and "|" not in lines[i]:
            buf.append(lines[i])
            i += 1
        out.append("<p>" + "<br>".join(_inline(b) for b in buf) + "</p>")

    return "\n".join(out)


# --------------------------------------------------------------------------- #
# Page chrome
# --------------------------------------------------------------------------- #

CSS = """
:root { color-scheme: light dark; --bg:#f6f7f8; --card:#fff; --fg:#16211c; --muted:#5c6b63;
  --accent:#0e9d63; --accentdark:#0b5e3e; --border:#e2e6e3; --code:#f0f2f1; }
@media (prefers-color-scheme: dark) { :root { --bg:#0e1512; --card:#151d19; --fg:#e6ede9;
  --muted:#93a49a; --accent:#2fce8f; --accentdark:#0e9d63; --border:#233029; --code:#101815; } }
* { box-sizing:border-box; } body { margin:0; background:var(--bg); color:var(--fg);
  font:15px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif; }
header { background:linear-gradient(135deg,var(--accentdark),var(--accent)); color:#fff;
  padding:18px 24px; display:flex; align-items:center; gap:14px; }
header .logo { width:34px;height:34px;border-radius:9px;background:rgba(255,255,255,.16);
  display:flex;align-items:center;justify-content:center;font-weight:800; }
header h1 { font-size:19px; margin:0; font-weight:700; letter-spacing:.2px; }
header .tag { opacity:.85; font-size:13px; margin-left:auto; }
nav { display:flex; gap:6px; padding:10px 24px; background:var(--card); border-bottom:1px solid var(--border); position:sticky; top:0; z-index:5;}
nav a { text-decoration:none; color:var(--fg); padding:6px 12px; border-radius:8px; font-weight:600; font-size:14px;}
nav a:hover { background:var(--code); }
.wrap { max-width:1000px; margin:0 auto; padding:26px 24px 60px; }
.card { background:var(--card); border:1px solid var(--border); border-radius:14px; padding:20px 22px; margin:0 0 18px; }
.grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(300px,1fr)); gap:14px; }
.reportlink { display:block; padding:14px 16px; border:1px solid var(--border); border-radius:12px;
  background:var(--card); text-decoration:none; color:var(--fg); transition:.12s; }
.reportlink:hover { border-color:var(--accent); transform:translateY(-1px); }
.reportlink .t { font-weight:700; } .reportlink .d { color:var(--muted); font-size:13px; margin-top:3px;}
.badge { display:inline-block; font-size:11px; font-weight:700; padding:2px 8px; border-radius:20px;
  background:var(--code); color:var(--muted); margin-left:6px; }
h1,h2,h3 { line-height:1.25; } .content h1{font-size:26px;} .content h2{font-size:20px;margin-top:26px;}
.content h3{font-size:16px;} .content table{border-collapse:collapse;width:100%;margin:14px 0;font-size:13.5px;}
.content th,.content td{border:1px solid var(--border);padding:7px 10px;text-align:left;vertical-align:top;}
.content th{background:var(--code);} .content pre.codeblock{background:var(--code);padding:14px;border-radius:10px;
  overflow-x:auto;font-family:ui-monospace,SFMono-Regular,Menlo,monospace;font-size:12.5px;}
.content code{background:var(--code);padding:1px 5px;border-radius:5px;font-family:ui-monospace,Menlo,monospace;font-size:12.5px;}
.content blockquote{border-left:3px solid var(--accent);margin:12px 0;padding:2px 14px;color:var(--muted);}
.content a{color:var(--accent);} .content hr{border:none;border-top:1px solid var(--border);margin:22px 0;}
form.tool label{display:block;font-size:13px;font-weight:600;margin:8px 0 3px;color:var(--muted);}
form.tool input,form.tool textarea{width:100%;padding:8px 10px;border:1px solid var(--border);border-radius:8px;
  background:var(--bg);color:var(--fg);font:inherit;}
.row{display:grid;grid-template-columns:repeat(auto-fit,minmax(120px,1fr));gap:10px;}
button{margin-top:12px;background:var(--accent);color:#fff;border:0;padding:9px 18px;border-radius:9px;
  font-weight:700;cursor:pointer;font-size:14px;} button:hover{background:var(--accentdark);}
.result{margin-top:14px;padding:12px 14px;border-radius:10px;background:var(--code);font-family:ui-monospace,Menlo,monospace;
  font-size:13px;white-space:pre-wrap;} .result.big{font-size:15px;font-weight:700;}
.err{color:#c0392b;} .muted{color:var(--muted);} .toolcard h3{margin:0 0 2px;} .toolcard p.h{color:var(--muted);font-size:13px;margin:0 0 6px;}
footer{color:var(--muted);font-size:12px;text-align:center;padding:24px;}
"""


def page(title: str, body: str, active: str = "") -> bytes:
    def navlink(href, label, key):
        cls = ' style="background:var(--code)"' if key == active else ""
        return f'<a href="{href}"{cls}>{label}</a>'

    doc = f"""<!doctype html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)} · Compounder</title><style>{CSS}</style></head><body>
<header><div class="logo">C</div><h1>Compounder</h1>
<span class="tag">offline value-investing research · runs locally</span></header>
<nav>{navlink('/','Reports','reports')}{navlink('/tools','Valuation tools','tools')}{navlink('/about','About','about')}</nav>
<div class="wrap">{body}</div>
<footer>Runs entirely on your machine · not investment advice</footer></body></html>"""
    return doc.encode("utf-8")


# --------------------------------------------------------------------------- #
# Views
# --------------------------------------------------------------------------- #

_TITLES = {
    "NVDA-deep-dive": ("NVIDIA — deep dive", "deep-dive"),
    "BRK.B-deep-dive": ("Berkshire Hathaway — deep dive", "deep-dive"),
    "GOOGL-deep-dive": ("Alphabet — deep dive", "deep-dive"),
    "COST-deep-dive": ("Costco — deep dive", "deep-dive"),
    "COPPER-vehicles": ("Copper — investment vehicles", "vehicles"),
    "URANIUM-vehicles": ("Uranium — investment vehicles", "vehicles"),
    "URANIUM-redteam": ("Uranium — red-team", "red-team"),
}


def list_reports():
    if not os.path.isdir(REPORTS_DIR):
        return []
    items = []
    for fn in sorted(os.listdir(REPORTS_DIR)):
        if not fn.endswith(".md"):
            continue
        stem = re.sub(r"-20\d\d-\d\d-\d\d$", "", fn[:-3])
        title, badge = _TITLES.get(stem, (stem.replace("-", " "), "report"))
        items.append((fn, title, badge))
    return items


def view_home() -> bytes:
    reports = list_reports()
    if reports:
        cards = "".join(
            f'<a class="reportlink" href="/report?name={quote(fn)}"><span class="t">{html.escape(title)}'
            f'</span><span class="badge">{html.escape(badge)}</span><span class="d">{html.escape(fn)}</span></a>'
            for fn, title, badge in reports
        )
        body = f'<div class="card"><h2 style="margin-top:0">Research reports</h2>' \
               f'<p class="muted">Generated with the Compounder framework. Click to read.</p>' \
               f'<div class="grid">{cards}</div></div>'
    else:
        body = '<div class="card"><h2>No reports yet</h2><p class="muted">Run a deep-dive skill to ' \
               'produce reports into <code>investing/reports/</code>, then refresh.</p></div>'
    return page("Reports", body, "reports")


def view_report(name: str) -> bytes:
    safe = os.path.basename(name)
    path = os.path.join(REPORTS_DIR, safe)
    if not safe.endswith(".md") or not os.path.isfile(path):
        return page("Not found", '<div class="card"><h2>Report not found</h2>'
                    '<p><a href="/">← back to reports</a></p></div>', "reports")
    with open(path, "r", encoding="utf-8") as f:
        md = f.read()
    body = f'<p><a href="/">← all reports</a></p><div class="card content">{md_to_html(md)}</div>'
    return page(safe, body, "reports")


def _fmt(d) -> str:
    if isinstance(d, Decimal):
        d = d.normalize()
        s = f"{d:,.4f}".rstrip("0").rstrip(".")
        return s if s else "0"
    return str(d)


def _pct(d) -> str:
    return f"{float(d) * 100:.2f}%"


def _g(q, key, default=""):
    v = q.get(key, [default])
    return v[0] if v else default


def run_tool(tool: str, q: dict):
    """Return (result_html, is_big) or (error_html, False)."""
    try:
        if tool == "market-cap":
            mc = market_cap(_g(q, "price"), str(int(float(_g(q, "shares")))))
            return f"Market cap = {_fmt(mc)}  (${float(mc):,.0f})", True
        if tool == "owner-earnings":
            oe = owner_earnings(_g(q, "ni"), _g(q, "da"), _g(q, "maint_capex"), _g(q, "wc_change", "0"))
            return f"Owner earnings = {_fmt(oe)}", True
        if tool == "dcf":
            v = dcf_value(_g(q, "cf"), _g(q, "growth"), _g(q, "discount"), int(_g(q, "years")), _g(q, "terminal", "0.025"))
            return f"Intrinsic value (PV of cash flows) = {_fmt(v)}", True
        if tool == "reverse-dcf":
            g = reverse_dcf_growth(_g(q, "price"), _g(q, "cf"), _g(q, "discount"), int(_g(q, "years")), _g(q, "terminal", "0.025"))
            return f"Growth the current price implies = {_pct(g)} per year", True
        if tool == "mos":
            m = margin_of_safety(_g(q, "intrinsic"), _g(q, "price"))
            return f"Margin of safety = {_pct(m)}", True
        if tool == "graham":
            v = graham_number(_g(q, "eps"), _g(q, "bvps"))
            return f"Graham number = {_fmt(v)}", True
        if tool == "quality":
            metrics = {}
            for k in ("roic", "gross_margin", "net_margin", "revenue_cagr_5y", "debt_to_equity", "interest_coverage", "fcf_positive_years"):
                val = _g(q, k)
                if val != "":
                    metrics[k] = val
            res = quality_score(metrics)
            lines = [f"Score: {_fmt(res['score'])} / 100   Grade: {res['grade']}", ""]
            for k, v in res["breakdown"].items():
                lines.append(f"  {k:20s} {_fmt(v)}")
            return "\n".join(lines), False
        if tool == "benford":
            raw = _g(q, "values")
            vals = [float(x) for x in re.split(r"[\s,]+", raw) if x.strip()]
            r = benford_anomaly_report(vals)
            return (f"n = {r['n']}    MAD = {r['mad']:.5f}    chi-square = {r['chi_square']:.2f}\n"
                    f"Assessment: {r['assessment']}"), False
    except Exception as e:  # noqa: BLE001 — surface any input error to the user
        return f'<span class="err">Error: {html.escape(str(e))}</span>', False
    return '<span class="err">Unknown tool</span>', False


TOOLS = [
    ("market-cap", "Market cap", "Price × diluted shares (Decimal-exact).",
     [("price", "Price per share", "text"), ("shares", "Shares outstanding", "text")]),
    ("owner-earnings", "Owner earnings", "Net income + D&A − maintenance capex − ΔWC.",
     [("ni", "Net income", "text"), ("da", "D&A", "text"), ("maint_capex", "Maintenance capex", "text"), ("wc_change", "Δ working capital", "text")]),
    ("dcf", "DCF value", "Two-stage discounted cash flow.",
     [("cf", "Base cash flow", "text"), ("growth", "Growth (0.08=8%)", "text"), ("discount", "Discount rate", "text"), ("years", "Years", "text"), ("terminal", "Terminal growth", "text")]),
    ("reverse-dcf", "Reverse DCF", "What growth does the price imply?",
     [("price", "Price / market cap", "text"), ("cf", "Base cash flow", "text"), ("discount", "Discount rate", "text"), ("years", "Years", "text"), ("terminal", "Terminal growth", "text")]),
    ("mos", "Margin of safety", "(intrinsic − price) / intrinsic.",
     [("intrinsic", "Intrinsic value", "text"), ("price", "Price", "text")]),
    ("graham", "Graham number", "√(22.5 × EPS × book value/share).",
     [("eps", "EPS", "text"), ("bvps", "Book value / share", "text")]),
    ("quality", "Quality score", "Transparent 0–100 business-quality score.",
     [("roic", "ROIC (0.20)", "text"), ("gross_margin", "Gross margin", "text"), ("net_margin", "Net margin", "text"), ("revenue_cagr_5y", "Rev CAGR 5y", "text"), ("debt_to_equity", "Debt/equity", "text"), ("interest_coverage", "Interest cover", "text"), ("fcf_positive_years", "FCF+ yrs (0-5)", "text")]),
    ("benford", "Benford screen", "First-digit anomaly test (≥50 numbers).",
     [("values", "Numbers (space/comma/newline separated)", "textarea")]),
]


def view_tools(q: dict) -> bytes:
    active_tool = _g(q, "tool")
    cards = []
    for key, name, desc, fields in TOOLS:
        inputs = ""
        for fkey, flabel, ftype in fields:
            val = html.escape(_g(q, fkey)) if active_tool == key else ""
            if ftype == "textarea":
                inputs += f'<label>{flabel}</label><textarea name="{fkey}" rows="4">{val}</textarea>'
            else:
                inputs += f'<div><label>{flabel}</label><input name="{fkey}" value="{val}" autocomplete="off"></div>'
        # wrap non-textarea inputs in a responsive row
        if not any(ft == "textarea" for _, _, ft in fields):
            inputs = f'<div class="row">{inputs}</div>'
        result_html = ""
        if active_tool == key:
            res, big = run_tool(key, q)
            result_html = f'<div class="result{" big" if big else ""}">{res}</div>'
        cards.append(
            f'<div class="card toolcard"><h3>{name}</h3><p class="h">{desc}</p>'
            f'<form class="tool" method="get" action="/tools">'
            f'<input type="hidden" name="tool" value="{key}">{inputs}'
            f'<button type="submit">Compute</button></form>{result_html}</div>'
        )
    body = ('<div class="card" style="background:transparent;border:none;padding:0 2px 6px">'
            '<h2 style="margin:0">Valuation tools</h2>'
            '<p class="muted">Exact, offline math (Decimal for money). Percentages as decimals: 0.08 = 8%.</p></div>'
            '<div class="grid">' + "".join(cards) + "</div>")
    return page("Valuation tools", body, "tools")


def view_about() -> bytes:
    body = """<div class="card content">
<h2 style="margin-top:0">About Compounder</h2>
<p>An offline value-investing research org you run with Claude. This dashboard is the local,
no-AI front end: it renders the research reports and runs the exact valuation tools. Everything
here executes on your machine — no network calls, no data leaves the computer.</p>
<p>The <strong>16 AI skills</strong> (deep-dive, research-team, red-team, …) live in
<code>investing/skills/</code> and run inside Claude Code — this dashboard does not need them.</p>
<blockquote>Buy a few wonderful businesses you understand, well below what they are conservatively
worth, and mostly do nothing.</blockquote>
<p class="muted">Not investment advice. The tools are exact; the judgments that feed them are not.</p>
</div>"""
    return page("About", body, "about")


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):  # keep the console quiet
        pass

    def _send(self, body: bytes, status: int = 200):
        self.send_response(status)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        parsed = urlparse(self.path)
        q = parse_qs(parsed.query)
        route = parsed.path
        if route == "/":
            self._send(view_home())
        elif route == "/report":
            self._send(view_report(_g(q, "name")))
        elif route == "/tools":
            self._send(view_tools(q))
        elif route == "/about":
            self._send(view_about())
        else:
            self._send(page("Not found", '<div class="card"><h2>404</h2><p><a href="/">← home</a></p></div>'), 404)


def find_port(start: int = 8765, end: int = 8795) -> int:
    import socket
    for p in range(start, end):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("127.0.0.1", p))
                return p
            except OSError:
                continue
    raise RuntimeError("no free port in range")


def main():
    port = find_port()
    url = f"http://127.0.0.1:{port}"
    server = ThreadingHTTPServer(("127.0.0.1", port), Handler)
    print("=" * 56)
    print("  Compounder dashboard is running.")
    print(f"  Open:  {url}")
    print("  Press Ctrl-C in this window to stop.")
    print("=" * 56)
    threading.Timer(1.0, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping Compounder dashboard. Bye.")
        server.shutdown()


if __name__ == "__main__":
    main()
