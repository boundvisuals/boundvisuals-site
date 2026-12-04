# 17 — Runbook A–Z

Keep this beside the screen. Each phase narrows the error space of the next.

---

## PHASE 0 — Feasibility (hours)

1. Pick the worst-case scene: most characters, hardest location, hardest movement.
2. Write its identity and location blocks. Text only.
3. Generate one long take (Method C), text-to-video.
4. One question: can this model, and I, do this scene? If no — change model, ambition, or scene. Nothing downstream fixes it.

## PHASE 1 — Minimum viable path (days)

One character, one location, one scene of five shots. Every layer present, every layer thin. No trained identity. Pass criterion: the same person in the same room in all five, with no shot you have to mentally excuse. Only then scale to the real format.

## PHASE 2 — Development

- [ ] Premise, engine, world rules, format, production budget (characters × locations)
- [ ] Season map (series) / block map (feature) / beat list (short, ad)
- [ ] Every scene through the stress test: goal · obstacle · tactic · reversal · value shift
- [ ] Director's read per scene: event · physical action · per-character motive/goal/obstacle/tactic
- [ ] Storyboard
- [ ] Shotlist cards: material · direction · camera · edit; scene number + shot letter
- [ ] Design the standout scene; build the edit toward it

→ **GATE 1: script approved**

## PHASE 3 — Assets

- [ ] Naming convention decided and written down
- [ ] Master system document: descriptors, voice locks, behaviour profiles, world look, forbidden elements
- [ ] Character sheets: 3 panels, headless bodies, 3/4 portrait, two close-ups (smile / no smile), mid-grey, flat soft light, pores, no props in hands
- [ ] Face chosen for believability, catch-light present
- [ ] States as separate assets; base never re-passes through a model
- [ ] Voice locks written, tested
- [ ] Locations: 3/4, anchor object, one light logic, no people; kits for dialogue rooms; hard things baked in (darkness, lens, period)
- [ ] Reverse angles from a walkthrough video
- [ ] Props: own sheets; configurations split
- [ ] Visual bible per world: 80/15/5, accents as objects with sources, grades locked per timeline
- [ ] Stress test: 10 video generations per asset, with its location, next to its scene partners
- [ ] Trained identity for any character past ~30 shots
- [ ] Canvas / folder is the only source of truth

→ **GATE 2: assets locked**

## PHASE 4 — Geometry and keyframes

- [ ] GEO SPATIAL LAYOUT per scene: landmarks, sides from camera, camera side, 180° line
- [ ] Eyelines per shot
- [ ] Master still per scene; every shot's keyframe derived from it
- [ ] Staging maps for multi-character shots; depth maps where the space drifts
- [ ] FOV per shot from the ladder
- [ ] Contact sheet of all keyframes; the per-still checklist (08)

→ **GATE 3: keyframes approved**

## PHASE 5 — Video

- [ ] Prompt from the skeleton; first frame occupied; first second a silent wide
- [ ] Every tag once, role named; descriptor and voice lock verbatim
- [ ] Beats ≤3 sentences; speeds, percentages, stacked humans
- [ ] Lines only in AUDIO with timecodes; one second of silence after each; SFX only
- [ ] Locks with proof and "= failed take"
- [ ] Test at low res / 5s; batch of four; review before the next
- [ ] One line per iteration; log every version; 10–15 rule
- [ ] Handles: 8 frames head and tail

## PHASE 6 — Review

- [ ] Per-clip checklist; the eleven questions; frame by frame before lock
- [ ] Slop pass on a separate day
- [ ] Salvage bin

## PHASE 7 — Post

Assembly → rough cut (re-gen list) → generation supervision → fine cut (cold viewers) → picture lock → cleanup (faces, hands, text) → audio cleaned / re-dubbed → grade with the whole timeline → sound design and music → upscale.

## PHASE 8 — Scale

Only after the format's minimum unit passes end to end.

---

## Before every generation — the universal checklist

- [ ] Approved first frame, or an explicit reason not to
- [ ] Descriptor pasted literally; every tag once; roles named
- [ ] Geometry map pasted; camera side stated
- [ ] Camera: FOV, height, movement, speed
- [ ] Light: one source, direction, Kelvin
- [ ] Lines in quotes, timecoded, budgeted (~2.5 words/s); silence after
- [ ] Physics explicit for anything beyond walk/stand/talk
- [ ] Every count locked; every ban written as what IS there
- [ ] Style in its home blocks; format suffix; "SFX only. No music."
- [ ] One thing changed since the last attempt; seed and version logged
