# -*- coding: utf-8 -*-
"""فهرستِ ردیف‌های منبع که هنوز WEAK_SOURCE یا PARTIAL هستند؛ پیش از انتشار اجرا شود."""
import collections
rows = [r.split("\t") for r in open("event-context-sources.tsv", encoding="utf8").read().split("\n") if r and not r.startswith("#")]
cnt = collections.Counter(r[1].split(":")[0].split(" ")[0] for r in rows if len(r) > 1)
print(dict(cnt))
for r in rows:
    if len(r) > 1 and r[1].startswith(("WEAK_SOURCE", "PARTIAL")):
        print(r[1].split(":")[0], "|", r[0])
