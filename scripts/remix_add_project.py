#!/usr/bin/env python3
"""New project ⇒ rebuild the not-yet-published feed from FROM (rule 09/11).
Future feed items of the other projects + the new project's posts are laid out one per day at 19:00 from FROM on,
in strict rotation (never the same project two days running while another has posts left). Every rebuilt item is
UNAPPROVED. Future stories are dropped (scripts/make_teasers.py regenerates them on the server); the new project's
reels are added every other day at 12:30 on days without one of its posts.
usage: python scripts/remix_add_project.py FROM PROJECT plan.yml   (plan.yml = ordered list of {stem, caption_en, caption_pt, caption_li})
"""
import collections, datetime, glob, os, sys
import yaml

FROM, NEW, PLAN = sys.argv[1], sys.argv[2], sys.argv[3]
MON0 = datetime.date(2026, 11, 3)   # week-01 starts Tue 3 Nov (existing week files run Tue–Mon)


def week_no(d):
    return (d - MON0).days // 7 + 1


def load(f):
    if not os.path.exists(f):
        return [], []
    t = open(f, encoding="utf-8").read()
    return [l for l in t.splitlines() if l.startswith("#")], yaml.safe_load(t) or []


def dump(f, head, items):
    body = yaml.dump(items, allow_unicode=True, sort_keys=False, width=100000, default_flow_style=False) if items else "[]\n"
    open(f, "w", encoding="utf-8").write("\n".join(head) + ("\n" if head else "") + body)


import json
try:
    gone = set(json.load(open("docs/deleted.json")).get("keys", []))   # deleted in the Painel: never comes back
except (OSError, ValueError):
    gone = set()

# 1. pool: future feed items of other projects (kept in their own order) + the new project's plan
files = {f: load(f) for f in sorted(glob.glob("queue/week-*.yml"))}
pool = collections.defaultdict(list)
for f, (h, its) in files.items():
    for it in its:
        if str(it["date"]) >= FROM and it["project"] != NEW and f"feed|{it['date']}|{it['project']}" not in gone:
            pool[it["project"]].append(it)
for p in pool:
    pool[p].sort(key=lambda i: (str(i["date"]), i["time"]))
ig = f"reports/{NEW}/ig"
for x in yaml.safe_load(open(PLAN, encoding="utf-8")):
    slides = sorted(os.path.basename(s) for s in glob.glob(f"{ig}/{x['stem']}-[0-9][0-9]*.jpg"))
    assert slides, x["stem"]
    pool[NEW].append({"date": "", "time": "19:00", "project": NEW, "slides": slides, "caption_en": x["caption_en"],
                      "caption_pt": x["caption_pt"], "approved": False, "caption_li": x["caption_li"]})

# 2. order: the new project opens and alternates with the others; the others rotate among themselves
others = [p for p in pool if p != NEW]
order, ptr, last = [], 0, None
cnt = {p: len(v) for p, v in pool.items()}
while sum(cnt.values()):
    if last != NEW and cnt[NEW]:
        p = NEW
    else:
        live = [q for q in others if cnt[q]]
        if live:
            p = live[ptr % len(live)]; ptr += 1
        else:
            p = NEW
    order.append(p); cnt[p] -= 1; last = p

# 3. lay out one per day from FROM, rewrite week files
d0 = datetime.date.fromisoformat(FROM)
idx = {p: 0 for p in pool}
byweek = collections.defaultdict(list)
days_used, d = [], d0
for p in order:
    it = dict(pool[p][idx[p]]); idx[p] += 1
    while f"feed|{d.isoformat()}|{p}" in gone:   # a slot he deleted stays empty
        d += datetime.timedelta(days=1)
    days_used.append(d)
    it["date"] = d.isoformat(); it["time"] = "19:00"; it["approved"] = False
    byweek[week_no(d)].append(it)
    d += datetime.timedelta(days=1)
for f in sorted(glob.glob("queue/week-*.yml")):
    h, its = files.get(f, load(f))
    keep = [it for it in its if str(it["date"]) < FROM]
    n = int(f[-6:-4])
    dump(f, h, keep + byweek.pop(n, []))
for n, its in byweek.items():
    mon = MON0 + datetime.timedelta(days=7 * (n - 1))
    dump(f"queue/week-{n:02d}.yml", [f"# Week {n} ({mon} to {mon + datetime.timedelta(days=6)}). Rebuilt with {NEW}; approved only after Vítor's OK."], its)
    sf = f"queue/social-week-{n:02d}.yml"
    if not os.path.exists(sf):
        dump(sf, [f"# Week {n} social (stories + reels). approved only after Vítor's OK. Stories by scripts/make_teasers.py"], [])
print("feed:", " ".join(f"{x.isoformat()[5:]}:{p[:4]}" for x, p in zip(days_used, order)))

# 4. social: drop future stories (make_teasers rebuilds them), add the new project's reels
for f in sorted(glob.glob("queue/social-week-*.yml")):
    h, its = load(f)
    dump(f, h, [x for x in its if str(x["date"]) < FROM or x.get("type") == "reel"])
post_day = {x.isoformat(): p for x, p in zip(days_used, order)}
rf = "queue/social-week-90-reels.yml"
h, reels = load(rf)
reels = [x for x in reels if x["project"] != NEW or x.get("manual")]   # trend reels (config/reels_plan.yml) stay as planned
taken = {str(x["date"]) for x in reels}
files_r = sorted((os.path.basename(f) for f in glob.glob(f"reports/{NEW}/reel/*-reel*.mp4")), key=lambda n: (n.count("-reel-") > 0, n))   # part 1 (…-reel.mp4) first
title = next(p.get("title", NEW) for p in (yaml.safe_load(open("projects/registry.yml"))["projects"]) if p["id"] == NEW)
d = d0
for k, fn in enumerate(files_r):
    while d.isoformat() in taken or post_day.get(d.isoformat()) == NEW:
        d += datetime.timedelta(days=1)
    cap_en = f"A walk through {title}." if k == 0 else f"{title} (part {k + 1})"
    cap_pt = f"Um passeio por {title}." if k == 0 else f"{title} (parte {k + 1})"
    reels.append({"date": d.isoformat(), "time": "12:30", "type": "reel", "project": NEW, "file": fn,
                  "cover": fn.replace(".mp4", "-cover.jpg"), "caption_en": cap_en, "caption_pt": cap_pt, "approved": False})
    taken.add(d.isoformat()); d += datetime.timedelta(days=2)
dump(rf, h, sorted(reels, key=lambda x: str(x["date"])))
print("reels:", " ".join(f"{x['date'][5:]}:{x['file'][-12:]}" for x in reels if x["project"] == NEW))
