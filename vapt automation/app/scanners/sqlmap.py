import subprocess
from pathlib import Path
from app.config import settings


OUT = Path(settings.SCAN_OUTPUT_DIR)


def run_sqlmap(url):
# safe defaults, --batch and no destructive options
cmd = f"sqlmap -u \"{url}\" --batch --output-dir={OUT} --risk=1 --level=1"
subprocess.run(cmd, shell=True, timeout=1800)
# sqlmap stores results under OUT
return str(OUT)