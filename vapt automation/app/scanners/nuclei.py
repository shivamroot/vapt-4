import subprocess
from pathlib import Path
from app.config import settings


OUT = Path(settings.SCAN_OUTPUT_DIR)




def run_nuclei(targets_file):
out = OUT / f"nuclei_{targets_file.stem}.json"
cmd = f"nuclei -l {targets_file} -json -o {out}"
subprocess.run(cmd, shell=True, timeout=1800)
return str(out) if out.exists() else None