import subprocess
from pathlib import Path
from app.config import settings


OUT = Path(settings.SCAN_OUTPUT_DIR)




def run_cmd(cmd, timeout=3600):
p = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, shell=True, text=True)
out, err = p.communicate(timeout=timeout)
return p.returncode, out, err




def run_amass(domain):
out = OUT / f"amass_{domain}.txt"
cmd = f"amass enum -d {domain} -o {out}"
rc, o, e = run_cmd(cmd, timeout=600)
return str(out) if out.exists() else None




def run_subfinder(domain):
out = OUT / f"subfinder_{domain}.txt"
cmd = f"subfinder -d {domain} -silent -o {out}"
rc, o, e = run_cmd(cmd, timeout=300)
return str(out) if out.exists() else None




def run_wayback(domain):
out = OUT / f"wayback_{domain}.txt"
cmd = f"echo {domain} | waybackurls > {out}"
rc, o, e = run_cmd(cmd, timeout=300)
return str(out) if out.exists() else None