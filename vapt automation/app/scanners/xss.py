import subprocess
from pathlib import Path
from app.config import settings


OUT = Path(settings.SCAN_OUTPUT_DIR)


def run_dalfox(url):
out = OUT / f"dalfox_{hash(url)}.json"
cmd = f"dalfox url \"{url}\" -j -o {out}"
subprocess.run(cmd, shell=True, timeout=600)
return str(out) if out.exists() else None