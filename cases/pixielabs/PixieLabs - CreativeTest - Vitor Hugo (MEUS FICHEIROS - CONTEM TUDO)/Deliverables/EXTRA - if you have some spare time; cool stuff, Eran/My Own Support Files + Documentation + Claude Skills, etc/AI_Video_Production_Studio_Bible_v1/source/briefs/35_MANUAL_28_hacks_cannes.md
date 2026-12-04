# "Higgsfield Prompting Manual — 28 Hacks" (community, by @zcycd, from Hell Grind/Cannes production; source video by Adil)
Links: YouTube https://www.youtube.com/watch?v=6aJ2BneDB5M | Full Prompt Library (Google Drive): https://drive.google.com/drive/folders/1ab9E85hkZ2La_CLD5TzTfm1XN656ue0S | Canvas: https://higgsfield.ai/canvas/432a6c5a-13ab-4f57-b216-6346051288e9

## I · PROMPTING
#1 Emotion through the BODY, not the feeling. Two things: situation + anatomical behaviour. Director's notes to an actor.
  ✗ "Roko watches the monster take Lulu through the portal."
  → "...He throws himself forward but can't reach her. He's feeling pure terror..."
  ✦ "...His body is past the point of recovery — he's mid-fall, not mid-run. Right arm fully extended, fingers spread, reaching for her hand. Mouth open wider than a normal yell, jaw dropped, teeth visible. Eyes fixed on the closing gap. Fingers hyperextended, knuckles white. The gap is two inches. Then the monster pulls. His hand closes on empty air."
#2 Prompt like a photographer — real camera/film language. "Cinematic" is meaningless.
  Style prefix line: "Practical light only: sun, windows, lamps in the frame."
  ✦ "Shot on large-format cinema camera, anamorphic prime at the wide end. Aperture stopped down two stops, deep focus across the room. Fine organic film grain. Subtle halation around highlights. Photochemical color response, warmer in highlights, cooler in shadows. Wide shot from the 3/4 angle."
#3 Master SYSTEM PROMPT before generating — "the film's constitution". Contains: character appearances/wardrobe/mannerisms · location anchors, light sources, camera rules · visual style (stock, grain, halation, palette) · forbidden elements · reference generation IDs. "One week of system prompt building, 15 collaborators. Teams that skip this spend twice as long fixing consistency."
#4 First generation is a TEST. Batch of 4 → diagnose what landed / what didn't → fix ONLY what went wrong → repeat.
#5 Time-stamped beats for anything >4-5s or multi-beat: [0–2s] [2–5s] [5–8s].
#6 One generation holds multiple cuts: CUT 1 establishing (wide, both, spatial relationship) → CUT 2 the phrase → CUT 3 reaction.
#7 Dialogue PHONETICALLY: hyphens + CAPS on stressed syllable. "Gan-del-FEE-nah" not "Gandelfina".
#8 Include your EDITING decisions: when to cut ("hold on her face 3s, then cut"), which angle, who to cut to. "Every decision you don't make, the model makes for you."
#9 Screenshot best frame → Claude "Describe this frame in cinematography terms for a Seedance prompt" → paste as next prompt. The frame is the most accurate description.
#10 Claude instruction: "Optimise your work with the shotlist. Update only what changed." (~80% fewer tokens)
#11 Compress overloaded prompts. Warning signs: >400 chars (sic — their heuristic), contradictions, model ignoring additions, random results. Instruction: "This prompt is getting too long. Study the scene context, identify what is contradictory or redundant, and compress it into the most precise version that captures all essential direction."
  NOTE: contradicts Hell Grind brief ("prompts ran 3,000–4,000 words; length is not the enemy, an overloaded BEAT is"). Reconcile: length OK if every beat ≤3 sentences and no contradictions; compress when contradictions accumulate.

## II · PRE-PRODUCTION
#12 60:30:10 colour hierarchy — dominant (walls/floor/sky) / secondary (furniture/clothing) / accent. State proportions explicitly.
#13 Dialogue scenes: WIDE first → MEDIUM (confirm eyelines) → CLOSE-UPS. "AI doesn't know film grammar. Teach it the space before you inhabit it."
#14 One ANCHOR object per location, never moves; position everything relative to it. "two meters left of the tall bookshelf, facing the window."
#15 Never generate a location front-on. Use 3/4, high angle/CCTV, corner, dutch. "Depth = life. Front = flat."
#16 Location = SET OF VIEWS: exterior · interior wide 3/4 · interior 3/4 other corner · detail of anchors/props. Build all four before shooting.
#17 Top-down floor plan via Claude for 2+ characters (position, facing, who looks at whom, distances with scale) + paste-ready blocking note. NOTE: contradicts tig-blocking-map ("front view from camera side, never top-down"). Both used; Tigran's front-view method is the later/refined one for VIDEO reference; top-down is fine for PLANNING.
#18 Action = script, cut by cut: CUT 1 setup (who, where, weapon, stance) → CUT 2 the action (exact body mechanics) → CUT 3 consequence (where they end up).
#19 CROP THE FACE out of wide-body character sheets before uploading — Seedance anchors identity to the most prominent face.
#20 Dedicated PROP SHEETS for unusual/body-integrated props (sword growing from wrist kept rendering as held): exterior view, interior/attachment view, detail where flesh meets blade.
#21 You are the SCRIPT SUPERVISOR: track before each scene — injuries, clothing/damage, props held/dropped, what's missing since last scene.

## III · TEAMWORK
#22 Pairs: one generates, one reviews; nothing moves unreviewed; rotate every 3-4h. "You stop seeing your own slop."
#23 SLOP DIRECTOR — one person, one job: extra/missing fingers, broken eyelines, warped text, texture inconsistency, impossible physics, identity drift, wrong time-of-day. "One person caught what 14 generators missed across 108,000+ generations. Nothing shipped without their sign-off."
#24 Shared canvas = only source of truth. All refs on canvas, continuity notes posted after each scene locks, no generation without checking canvas.

## IV · EDITING
#25 Review every clip FRAME BY FRAME before locking. One corrupted frame invisible at speed kills the shot.
#26 FPS drops = duplicated frames. Zoom timeline at stutter, delete duplicates. No regeneration needed.
#27 Failed generation ≠ waste. "Salvage bin" of usable seconds. "Two seconds of perfection is worth keeping."
#28 Mindset: you can always regenerate. "Don't accept close enough."
