from jinja2 import Environment, FileSystemLoader
from pathlib import Path
from app.config import settings
from weasyprint import HTML
import datetime


TEMPLATES = Path(__file__).parent / 'templates'
OUT = Path(settings.SCAN_OUTPUT_DIR)




def generate_report(scan_result: dict):
env = Environment(loader=FileSystemLoader(str(TEMPLATES)))
tpl = env.get_template('report.html')
generated = datetime.datetime.utcnow().isoformat() + 'Z'
html = tpl.render(scan=scan_result, generated_at=generated)
html_path = OUT / f"report_{scan_result['domain']}.html"
pdf_path = OUT / f"report_{scan_result['domain']}.pdf"
html_path.write_text(html, encoding='utf-8')
HTML(string=html, base_url=str(OUT)).write_pdf(str(pdf_path))
return str(html_path), str(pdf_path)