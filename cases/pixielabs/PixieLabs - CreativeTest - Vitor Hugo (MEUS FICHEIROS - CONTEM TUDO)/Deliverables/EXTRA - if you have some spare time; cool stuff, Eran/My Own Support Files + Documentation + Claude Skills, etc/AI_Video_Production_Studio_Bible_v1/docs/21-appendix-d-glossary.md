# Appendix D — Glossary

**Asset** — a text descriptor + reference image pair with a tag; the only thing that goes into a shot.
**Anchor** — the one fixed object in a location that all staging is positioned against.
**Bake in** — win something at the still stage (darkness, lens character, period, text) instead of arguing for it in a video prompt.
**Ban dictionary** — words the model punishes and their replacements ("dark" → "low key").
**Behaviour profile** — one paragraph per hero: how they move, hands, habits, eyes, how they break.
**Descriptor** — the literal text of an asset, pasted verbatim into every prompt.
**Director's read** — per scene: the event, the physical action, and each character's motive/goal/obstacle/tactic; prompts are written from it.
**Extend** — continue a generation from the last frame of a previous clip.
**FOV ladder** — the discrete field-of-view anchors in degrees (180/107/84/63/47/29/18/12/8).
**Frame chaining** — Method A: last frame of clip N becomes first frame of N+1, action crossing the cut.
**GEO SPATIAL LAYOUT** — the text floor plan of a scene: landmarks, sides from camera, camera side, 180° line; written once, pasted into every shot.
**Handles** — 8 extra frames at head and tail of every clip for the editor.
**Inner line** — one unspoken sentence per stretch of action, marked INNER; the model builds micro-expressions from it.
**Iron rules** — the prompt rules learned by generating the wrong thing first.
**Kit (location)** — the set of views a dialogue location needs: three-quarter, front, reverse, per-speaker background.
**Law / lock** — a rule with a name, visible proof in frame, and a "= failed take" sentence.
**Master shot / first second** — the ~1s silent wide that fixes positions at the top of a scene.
**Master still** — the definitive image of a scene's characters in its location; every shot's keyframe derives from it.
**Micro-life rule** — one visible micro-event every 1–2 s in a static shot.
**Phased blinking** — "one lazy blink → a quick DOUBLE-BLINK → one HARD reset-blink".
**Point change** — editing one detail onto the original sheet with a mask; the base never re-passes through a model.
**Positive form** — describing what is there instead of what to avoid.
**Salvage bin** — usable seconds cut from failed generations.
**Scene direction** — the one shared, unspoken goal all characters in a scene play toward.
**Slop director** — the one person (or the one pass) whose only job is catching AI artifacts before they ship.
**Staging map** — a colour-coded outline drawing, front view from the camera, that tells the model who is where; bound to tags by a positive connector block.
**State** — a version of an asset (wet, wounded, hood up, night, window open); always a separate asset.
**Stress test** — 10 video generations per asset, with its location, next to its partners, recognisable 10/10.
**Style prefix** — a fixed style block pasted into every prompt (at the end for photoreal features, at the start for stylised work, or distributed into blocks).
**Tactic** — what a character does to the partner to reach the goal; eye-work written as action.
**Threshold** — a doorway with a light contrast across it, used to join two location assets in one prompt.
**Trained identity** — LoRA / Soul ID / equivalent: an identity learned once and reused; Method E.
**V2V** — video-to-video; Method F; preserve-list first, one change second.
**Voice lock** — the written condition for a voice, pasted verbatim; never a synonym changed.
**World** — a visual register (palette, exposure, texture, camera rule) that part of the film lives in.
**World state** — facts that change across episodes: relationships, secrets, who holds what.
