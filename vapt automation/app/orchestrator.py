import os, uuid, json
from app.scanners.fuzz import run_ffuf
from app.scanners.nuclei import run_nuclei
from app.scanners.xss import run_dalfox
from app.parser.nuclei_parser import parse_nuclei
from app.report import generate_report


OUT = Path(settings.SCAN_OUTPUT_DIR)
OUT.mkdir(parents=True, exist_ok=True)




def orchestrate(domain, aggressive=False):
task_id = uuid.uuid4().hex[:8]
result = {"task_id": task_id, "domain": domain, "artifacts": {}, "findings": []}


# 1) Recon
amass_file = run_amass(domain)
sub_file = run_subfinder(domain)
wayback_file = run_wayback(domain)
result['artifacts'].update(amass=amass_file, subfinder=sub_file, wayback=wayback_file)


# build target list
targets = set()
for f in (amass_file, sub_file, wayback_file):
if f and os.path.exists(f):
with open(f) as fh:
for l in fh:
targets.add(l.strip())
targets_file = OUT / f"targets_{task_id}.txt"
targets_file.write_text("
".join(sorted(targets)))


# 2) Scanning & Crawling
ffuf_out = run_ffuf(domain, targets_file)
screens = crawl_playwright(f"https://{domain}", task_id)
result['artifacts'].update(ffuf=ffuf_out, screenshots=screens)


# 3) Vulnerability Analysis
nuclei_out = run_nuclei(targets_file)
result['artifacts']['nuclei'] = nuclei_out


if nuclei_out:
parsed = parse_nuclei(nuclei_out)
result['findings'].extend(parsed)


# targeted checks: XSS, SQLi (safe attempt)
for f in result['findings'][:50]:
if 'xss' in (f.get('title','') or '').lower():
# run dalfox for stronger PoC evidence
p = run_dalfox(f.get('url'))
if p:
f.setdefault('evidence',[]).append({'dalfox': p})


# 4) PoC steps handled above (screenshots & tool outputs saved)


# 5) Reporting
html_path, pdf_path = generate_report(result)
result['report'] = {'html': html_path, 'pdf': pdf_path}


return result