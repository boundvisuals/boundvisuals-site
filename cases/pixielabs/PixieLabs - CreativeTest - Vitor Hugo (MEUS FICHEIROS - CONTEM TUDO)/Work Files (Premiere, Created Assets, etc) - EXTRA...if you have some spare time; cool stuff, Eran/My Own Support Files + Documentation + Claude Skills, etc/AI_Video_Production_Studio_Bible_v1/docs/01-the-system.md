# 01 — The system

## Three layers of work

**The head — bible, script, state.** The documents that hold every locked asset, the script broken into shots, and the status of each shot (draft / keyframe approved / generated / in the cut). You decide here what to generate next and with what exact text. Nothing is generated at this layer.

**The hands — the generator, operated manually.** You paste a prompt, attach references, press generate, look at the result, decide. Each generation is a sealed island: it knows nothing about the series, the previous shot, or what you agreed twenty iterations ago. Continuity exists because *you* carry the same locked text into every prompt.

**Post — edit, colour, sound.** Where the two axes that generation cannot hold — voice and colour — get fixed by decision.

Every layer reads from and writes to the bible. None talks directly to the next. This is what lets you reopen one shot three months later and remake it from the record instead of from memory.

## The eight axes of drift

"Consistency" is not one problem. Before choosing a fix, name which axis is failing.

| Axis | Controllable at generation | Recoverable in post |
|---|---|---|
| Facial identity | Yes — first frame, identity ref, trained identity | Partially |
| Wardrobe and props | Yes — literal descriptor + first frame + separate state assets | Not really |
| Set / location | Yes — first frame per angle, geometry map, anchor object | No |
| Lighting | Yes — one named source, direction, Kelvin | Partially (grade) |
| Lens and framing | Yes — FOV in degrees, locked per shot | Crop, with loss |
| Colour and contrast | Little | **Yes** — the easiest one |
| Voice and timbre | Only via written voice lock; drifts anyway | **Yes** — replace or re-dub |
| Motion pacing / physics | Partially — explicit physics, speeds in km/h | Retiming, with artifacts |

Six axes are won at the still stage and in the written geometry. Voice and colour are won in post, on purpose.

## The control hierarchy

| Level | Conditioning | Guarantees | Setup |
|---|---|---|---|
| 1 | Prompt only | Nothing between shots | None |
| 2 | Prompt + fixed seed | Repeat of the same generation | None |
| 3 | First frame (approved still) | Identity, wardrobe, set, light, framing at frame one | Low |
| 4 | First + last frame | Level 3 + landing state, no end-drift | Medium |
| 5 | First frame + identity reference / trained identity | Face survives head turns and new angles | High |
| 6 | Video-to-video / pose / depth / staging map | Motion, timing, disposition inherited, not invented | High |

Most work lives at 3–4. Climb only as far as the shot needs. A seed does **not** give identity across different shots — it gives you a similar composition, which is the opposite of what a reverse angle needs.

## Three human gates

Each protects the expensive phase that follows. Never skip one "just this once" — that is always the time the face is wrong across fifteen shots you already generated.

1. **Script approved** — before any asset is produced
2. **Assets locked** — sheets, plates, props stress-tested — before any keyframe
3. **Keyframes approved** — before any video

## What the generator does and does not do

It does: character sheets, plates, stills, image-to-video, video-to-video, speech. One job per request.
It does not: hold the story, remember what was approved, judge quality, keep geography. Do not try to make it. That work lives in the bible and in your review.

## The minimum viable path

Do not build the beast. One character, one location, one scene of five shots, two minutes — every layer present, every layer thin. When that runs end to end and you recognise the same person in the same room in all five shots, scale. The classic mistake is building the perfect bible before generating a single shot with continuity.
