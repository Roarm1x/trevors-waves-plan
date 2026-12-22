import os
import re
import shutil

SRC_DIR = r"C:\Users\user\.gemini\antigravity\brain\a853e1ef-4498-44da-ab47-6f0fde5dae7b"
DST_DIR = r"C:\Users\user\.gemini\antigravity\scratch\trevors-waves-plan"

os.makedirs(DST_DIR, exist_ok=True)
with open(os.path.join(SRC_DIR, "mod_concept_plan.html"), "r", encoding="utf-8") as f:
    html = f.read()

no_cache = (
    '<head>\n'
    '  <meta http-equiv="Cache-Control" content="no-cache, no-store, must-revalidate" />\n'
    '  <meta http-equiv="Pragma" content="no-cache" />\n'
    '  <meta http-equiv="Expires" content="0" />'
)
if "no-cache" not in html:
    html = html.replace("<head>", no_cache, 1)

with open(os.path.join(DST_DIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(html)

imgs = sorted(set(re.findall(r'fullImage:\s*"([^"]+)"', html)))
copied = []
for img in imgs:
    sp = os.path.join(SRC_DIR, img)
    if os.path.exists(sp):
        shutil.copy2(sp, os.path.join(DST_DIR, img))
        copied.append(img)

print("Synced index.html + images:", copied)
