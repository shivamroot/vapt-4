from playwright.sync_api import sync_playwright
from pathlib import Path
from app.config import settings


OUT = Path(settings.SCAN_OUTPUT_DIR)


def crawl_playwright(seed_url, task_id):
outdir = OUT / f"playwright_{task_id}"
outdir.mkdir(parents=True, exist_ok=True)
results = []
with sync_playwright() as p:
browser = p.chromium.launch(headless=True)
page = browser.new_page()
try:
page.goto(seed_url, timeout=30000)
page.wait_for_load_state('networkidle', timeout=15000)
except Exception:
pass
# root screenshot
root = outdir / 'home.png'
page.screenshot(path=str(root), full_page=True)
results.append(str(root))
# find links and visit limited set
anchors = page.query_selector_all('a')
for i, a in enumerate(anchors[:40]):
try:
href = a.get_attribute('href')
if href and href.startswith('http'):
page.goto(href, timeout=20000)
pth = outdir / f'link_{i}.png'
page.screenshot(path=str(pth), full_page=True)
results.append(str(pth))
except Exception:
continue
browser.close()
return results