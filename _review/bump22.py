# i18n v21 -> v22 (work.4.p / ab.live3 / v.3s added for the Aaroh client card).
# Read fully BEFORE writing — never open-for-write-then-read.
import glob, os

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
changed = 0
for path in glob.glob(os.path.join(root, "**", "*.html"), recursive=True):
    with open(path, encoding="utf-8") as f:
        body = f.read()
    if "i18n.js?v=21" in body:
        with open(path, "w", encoding="utf-8", newline="") as f:
            f.write(body.replace("i18n.js?v=21", "i18n.js?v=22"))
        changed += 1
        print("bumped:", os.path.relpath(path, root))
print("total:", changed)
