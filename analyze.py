#!/usr/bin/env python3
import json
from pathlib import Path

data = json.loads(Path("summary.json").read_text())
print("Top-level keys:", list(data.keys()))
themes = data.get("themes", [])
print("Total themes:", len(themes))
for t in (themes[:10] if isinstance(themes, list) else []):
    print(f" - {t.get('name') or t.get('slug')}: posts={t.get('posts') or t.get('count')}")
