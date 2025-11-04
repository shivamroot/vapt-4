import json


def parse_nuclei(nuclei_json_path):
findings = []
with open(nuclei_json_path) as fh:
for line in fh:
try:
j = json.loads(line)
info = j.get('info', {})
finding = {
'vuln_id': j.get('id') or info.get('name') or None,
'title': info.get('name'),
'description': info.get('description'),
'severity': info.get('severity') or 'info',
'url': j.get('matched', {}).get('url'),
'scanner': 'nuclei',
'confidence': j.get('matched', {}).get('matcher-name')
}
findings.append(finding)
except Exception:
continue
return findings