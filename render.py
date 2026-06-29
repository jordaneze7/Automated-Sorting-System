import os, shutil, subprocess, sys

prof = "/tmp/cprof_py"
pdf = "/workspace/feuille_notes_ethique_rv5.pdf"
html = "file:///workspace/feuille_notes_ethique.html"

shutil.rmtree(prof, ignore_errors=True)
os.makedirs(prof, exist_ok=True)
try:
    os.remove(pdf)
except FileNotFoundError:
    pass

cmd = [
    "google-chrome",
    "--headless=new",
    "--disable-gpu",
    "--no-sandbox",
    "--disable-dev-shm-usage",
    "--disable-software-rasterizer",
    "--disable-extensions",
    "--no-first-run",
    "--hide-scrollbars",
    "--mute-audio",
    "--disable-features=VizDisplayCompositor",
    f"--user-data-dir={prof}",
    "--no-pdf-header-footer",
    "--virtual-time-budget=10000",
    f"--print-to-pdf={pdf}",
    html,
]
print("Running:", " ".join(cmd), flush=True)
res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
print("exit:", res.returncode, flush=True)
print("stdout:", res.stdout[:500], flush=True)
print("stderr:", res.stderr[:1500], flush=True)
print("exists:", os.path.exists(pdf), "size:", os.path.getsize(pdf) if os.path.exists(pdf) else 0, flush=True)
