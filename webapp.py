"""
Lightweight web dashboard for the autoresearch project.

autoresearch itself is a CLI-only LLM training setup with no web component.
This dashboard gives the project a browsable face: it surfaces the project
overview, the progress teaser image, the live training hyperparameters parsed
straight out of train.py, and any experiment results found on disk.

It deliberately uses only the Python standard library so it runs without the
heavy CUDA/torch dependency stack (and without a GPU).

Usage:
    python3 webapp.py [--host HOST] [--port PORT]
"""

import argparse
import html
import json
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def parse_hyperparameters():
    """Pull the UPPER_CASE = value config constants out of train.py.

    We read them statically (no import) so the dashboard never needs torch.
    """
    train = ROOT / "train.py"
    if not train.exists():
        return []
    text = train.read_text()
    # Only the hyperparameter block, between the two known headers.
    block = text
    start = text.find("# Hyperparameters")
    end = text.find("# Setup:")
    if start != -1 and end != -1:
        block = text[start:end]
    params = []
    pattern = re.compile(r"^([A-Z][A-Z0-9_]+)\s*=\s*([^#\n]+?)\s*(?:#\s*(.*))?$", re.M)
    for name, value, comment in pattern.findall(block):
        params.append({"name": name, "value": value.strip(), "comment": (comment or "").strip()})
    return params


def find_results():
    """Look for any experiment result/log files the agent may have produced."""
    candidates = []
    for pattern in ("results*.json", "*results*.jsonl", "experiments*.json", "log*.json"):
        candidates.extend(ROOT.glob(pattern))
    rows = []
    for path in sorted(set(candidates)):
        try:
            raw = path.read_text().strip()
            if path.suffix == ".jsonl":
                for line in raw.splitlines():
                    if line.strip():
                        rows.append((path.name, json.loads(line)))
            else:
                rows.append((path.name, json.loads(raw)))
        except Exception as e:  # noqa: BLE001 - dashboard should never crash on bad data
            rows.append((path.name, {"error": str(e)}))
    return rows


def read_intro():
    """First couple of paragraphs of the README for the overview card."""
    readme = ROOT / "README.md"
    if not readme.exists():
        return "autoresearch", ""
    lines = readme.read_text().splitlines()
    title = "autoresearch"
    body = []
    for line in lines:
        if line.startswith("# ") and title == "autoresearch":
            title = line[2:].strip()
            continue
        if line.startswith("## How it works"):
            break
        body.append(line)
    return title, "\n".join(body).strip()


PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · dashboard</title>
<style>
  :root {{ color-scheme: dark; }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
    background: #0b0e14; color: #d6deeb; line-height: 1.6;
  }}
  header {{
    padding: 2.5rem 1.5rem; text-align: center;
    background: radial-gradient(1200px 400px at 50% -10%, #1b2740, #0b0e14);
    border-bottom: 1px solid #1c2433;
  }}
  header h1 {{ margin: 0; font-size: 2.2rem; letter-spacing: -0.02em; }}
  header p {{ max-width: 760px; margin: 1rem auto 0; color: #9fb3c8; font-family: system-ui, sans-serif; }}
  .wrap {{ max-width: 1000px; margin: 0 auto; padding: 1.5rem; }}
  .grid {{ display: grid; gap: 1.25rem; grid-template-columns: 1fr; }}
  .card {{
    background: #11151f; border: 1px solid #1c2433; border-radius: 12px;
    padding: 1.25rem 1.5rem;
  }}
  .card h2 {{ margin: 0 0 .9rem; font-size: 1.05rem; color: #7ee787; }}
  .badge {{
    display: inline-block; font-size: .72rem; padding: .15rem .55rem; border-radius: 999px;
    background: #1f2937; color: #9fb3c8; margin-left: .5rem; vertical-align: middle;
  }}
  img.teaser {{ width: 100%; border-radius: 8px; display: block; }}
  table {{ width: 100%; border-collapse: collapse; font-size: .88rem; }}
  th, td {{ text-align: left; padding: .45rem .6rem; border-bottom: 1px solid #1c2433; vertical-align: top; }}
  th {{ color: #9fb3c8; font-weight: 600; }}
  td.value {{ color: #f2cc60; white-space: nowrap; }}
  td.comment {{ color: #8896a8; font-family: system-ui, sans-serif; }}
  pre {{ background: #0b0e14; border: 1px solid #1c2433; border-radius: 8px; padding: 1rem; overflow:auto; font-size:.82rem; }}
  .note {{ font-family: system-ui, sans-serif; color: #9fb3c8; font-size: .9rem; }}
  a {{ color: #6cb6ff; }}
  footer {{ text-align:center; color:#5a6b80; padding: 2rem 1rem; font-family: system-ui, sans-serif; font-size:.8rem; }}
</style>
</head>
<body>
<header>
  <h1>{title} <span class="badge">dashboard</span></h1>
  <p>{intro}</p>
</header>
<div class="wrap">
  <div class="grid">
    {teaser}
    <div class="card">
      <h2>Training hyperparameters <span class="badge">parsed from train.py</span></h2>
      {params_table}
    </div>
    <div class="card">
      <h2>Experiment results</h2>
      {results}
    </div>
    <div class="card">
      <h2>About this dashboard</h2>
      <p class="note">autoresearch is a CLI-only training setup &mdash; it has no built-in web app.
      This page is a read-only dashboard served from the Python standard library (no torch, no GPU
      required) so the project's status is browsable. The metric that matters is
      <strong>val_bpb</strong> (validation bits per byte, lower is better), produced by
      <code>uv run train.py</code> on a machine with an NVIDIA GPU.</p>
    </div>
  </div>
</div>
<footer>autoresearch · served locally by webapp.py</footer>
</body>
</html>"""


def render():
    title, intro = read_intro()
    params = parse_hyperparameters()
    if params:
        rows = "\n".join(
            "<tr><th>{n}</th><td class='value'>{v}</td><td class='comment'>{c}</td></tr>".format(
                n=html.escape(p["name"]), v=html.escape(p["value"]), c=html.escape(p["comment"])
            )
            for p in params
        )
        params_table = "<table><tr><th>name</th><th>value</th><th>note</th></tr>{}</table>".format(rows)
    else:
        params_table = "<p class='note'>Could not find train.py hyperparameters.</p>"

    teaser = ""
    if (ROOT / "progress.png").exists():
        teaser = (
            "<div class='card'><h2>Progress</h2>"
            "<img class='teaser' src='/progress.png' alt='training progress teaser'></div>"
        )

    result_rows = find_results()
    if result_rows:
        chunks = []
        for name, data in result_rows:
            chunks.append(
                "<p class='note'><strong>{}</strong></p><pre>{}</pre>".format(
                    html.escape(name), html.escape(json.dumps(data, indent=2))
                )
            )
        results = "\n".join(chunks)
    else:
        results = (
            "<p class='note'>No experiment result files found yet. Once an agent runs experiments "
            "and writes results (e.g. <code>results.json</code> / <code>.jsonl</code>), they'll show up here.</p>"
        )

    return PAGE.format(
        title=html.escape(title),
        intro=html.escape(intro),
        teaser=teaser,
        params_table=params_table,
        results=results,
    )


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args):  # quieter logs
        pass

    def do_GET(self):
        if self.path in ("/", "/index.html"):
            body = render().encode("utf-8")
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/progress.png":
            img = ROOT / "progress.png"
            if img.exists():
                data = img.read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "image/png")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
            else:
                self.send_error(404)
        elif self.path == "/healthz":
            self.send_response(200)
            self.end_headers()
            self.wfile.write(b"ok")
        else:
            self.send_error(404)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8000)
    args = ap.parse_args()
    server = ThreadingHTTPServer((args.host, args.port), Handler)
    print(f"autoresearch dashboard serving on http://{args.host}:{args.port}")
    server.serve_forever()


if __name__ == "__main__":
    main()
