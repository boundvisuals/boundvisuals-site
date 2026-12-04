# 08 — Review and QA

Nothing here is automated. Your eye is the QA system; these are the disciplines that keep it honest across a long day.

## Review every clip before generating the next

Chaining ten generations and reviewing at the end means the error in the second one is baked into the eight after it. Stop, review, then continue.

## The eleven questions (the Academy's evaluation rubric)

A shot passes when it survives all of them:

1. **Set the test** — what were you actually testing in this shot? Decide before you watch.
2. **Read camera motion** — is the move what was asked, or the model's default?
3. **Test the cut** — rhythm, sync, edit density (music-video logic)
4. **Watch the face under strain** — does identity hold under emotion and exertion, or only while calm?
5. **Check the choreography** — multi-body action, contact, timing
6. **Follow a transformation** — a state change over time holds without morphing
7. **Audit a UGC shot** — handheld/phone realism, authentic imperfection
8. **Check cinematic geography** — 180° axis, eyelines, screen direction, who is where
9. **Check the drama** — event, goal, obstacle present, or a mood reel?
10. **Test an impossible world** — scale and physics of the fantastical
11. **Name the trade-off** — every choice cost something; can you say what?

## The five failure types and what each traces to

| Failure | Root cause | Fix |
|---|---|---|
| Facial / identity drift | no locked reference; model regenerates its best guess per frame | refs of the face from several angles; trained identity; same ref in every related generation |
| Unnatural physics, gravity defiance | model predicts plausible-looking motion frame by frame, not forces | describe physical behaviour explicitly for anything beyond walking/standing/talking |
| Prompt misinterpretation | ambiguous phrasing resolved a defensible but unintended way | concrete literal terms: colour, speed, path |
| Temporal inconsistency (background, furniture, light flicker) | frames solved semi-independently | describe key background details explicitly; shorter simpler shots; region-edit a frame instead of regenerating |
| Low-quality / mismatched reference | low-res, extreme angle, wrong context | match the ref to the scene; upscale it first |

Every one is the same shape: the model had to guess at something you already knew and didn't say. **A prompt problem changes on every run. A settings problem is wrong the same way every time.**

## The slop list (what the slop director looks for)

Extra or missing fingers · fused hands · broken eyelines · warped text or signage · texture inconsistency, boiling · impossible physics, floating props · identity drift on the third second · wrong time-of-day continuity · a second sun, a stray flare · a look that lands a beat late · cloned furniture · a phone in a 2011 crowd

One person on HELL GRIND caught what 14 generators missed across 108,000 generations. Nothing shipped without their sign-off. On a team of one, this is a separate pass on a separate day with fresh eyes.

## Frame by frame

Approving a clip after watching it once at speed is the costly mistake. A single corrupted frame is invisible at playback and stops an audience cold in the cut. Scrub every locked clip frame by frame.

## Checklist per still (before video)

- [ ] Same person as the approved sheet — side by side, not from memory
- [ ] Wardrobe: same colour, cut, wear as the descriptor
- [ ] Light: one source, direction and Kelvin match the location block
- [ ] Layout: anchor object where the map says; door on the same side
- [ ] Axis: reverse angle keeps the character on the correct side
- [ ] Eyeline: matches the map
- [ ] Props and hands: correct hand, correct count, correct state
- [ ] State: wet, dusty, wounded — matches the state asset in use
- [ ] Resolution and aspect ratio correct

If any fails: do not move to video. Regenerate from the master with a new seed.

## Checklist per clip

- [ ] Duration within 5% of what was asked
- [ ] First and last 10 frames: no black, no text, no ghost
- [ ] First frame occupied and mid-action, as written
- [ ] Face: compare first and last frame — no drift
- [ ] Camera did what the CAMERA block said, not what it wanted
- [ ] Lips correspond to the quoted line; non-speakers silent
- [ ] Every named lock visibly holds (count, height, off-screen, speech count)
- [ ] Edges: plan to trim first and last half-second — they drift

## The log — one line per accepted generation

| Shot | Method | Source still | Seed | Model | Bible version | Prompt version | Verdict |
|---|---|---|---|---|---|---|---|
| s01e01_c03_p01 | B | master_wide_v2 | 88214 | seedance-2.5 | v3 | p01-v4 | approved |
| s01e01_c03_p03 | A | p02_last | 77310 | seedance-2.5 | v3 | p03-v9 | redone ×2 |

**Bible version** is the column people forget and regret: change a descriptor mid-production and you must know which shots were generated with the old one. Prompt versions live as files; one edit to a descriptor constant updates every shot that uses it.

## Salvage

A failed generation is not waste. Two seconds of it may be perfect — an expression, a light hit. Cut the usable seconds into a salvage bin before discarding. FPS drops are almost always duplicated frames: zoom the timeline at the stutter, delete the duplicates, motion comes back — no regeneration needed.
