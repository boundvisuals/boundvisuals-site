# THE CULLY HILL BOYS — 1h54 feature, 137 scenes, 473,214 generations, NY premiere Aug 2026
600 approved assets: 74 leads/antagonists, 52 supporting+animals, 90 episodic, 159 props, 200+ location plates.
Real signed actors (likeness digitised from contract photography). Only their assets go into shots. Likeness + voice rights closed before first generation.
**Prompts in TWO Claude chats — one for image, one for video.** "The rules of one job poison the other: image chat needs flat light and anti-CG wording; video chat needs FOV in degrees and motivated light."

## THE YEAR IS A RULE (period lock)
2011: no smartphones, no glowing screens, no new cars. Model drags every shot toward today → year goes into every location plate and every prompt. "One extra holding a phone and the shot is gone."

## MANNER paragraph per character
Written about the character, fixed before first shot, pasted into every prompt: how he stands, talks, what his face does when he loses. Stops character turning into a different person next shot.

## ACCENTS as conditions, never labels
Named as category + 1-2 phonetic markers, inside the voice block: "South London street accent — dropped h's, glottal t, -ing to -in'". One character one accent, never drifts.
  CAL — voice: "A 25-year-old English man. Smooth, relaxed mid-range baritone; casual, unscripted, conversational delivery; South London street accent — dropped h's, glottal t, -ing to -in'; nostalgic and warmly reflective."
  TIKA — voice: "A man in his thirties. High tenor, fast and theatrical; Indian English — retroflex t and d, full unreduced vowels, syllable-timed rhythm; a performed politeness that cracks into a screech when he is contradicted."
**One clip = one speaker, one short line.** Longer exchanges = separate clips; answer lives in next one.

## FOUR THINGS FROM HELL GRIND that stayed
Scene context opening · first-frame spatial lock (frame one already occupied) · **one second of silence after every line** (clean tail for editor seam; model has nothing to fill) · detailed mimic/acting beats.

## BREAKDOWN → SHOTLIST CARD (four groups)
MATERIAL: location + INT/EXT + asset; time of day (= asset variant choice); everyone in frame with tags + state variants; props/vehicles with tags; action 1-3 sentences; lines verbatim; running time in seconds; complexity (simple/medium/complex). Scene number + shot letter (50B, 50C) stays on card, log, prompt file.
DIRECTION: goal in one line; the TASK as a verb (interrogate, expose, shame); dramaturgy (what changed start→end); blocking relative to camera; acting (what face/body do, what character hides).
CAMERA: shot size, movement, lens, angle.
EDIT: cut type, pace, how this shot hooks into next.
"From that card the prompt is written almost mechanically, and the holes show up before you spend a generation."

## CHARACTER SHEET
3 panels: full front, full back, large close portrait in **3/4 view** (face from two angles at once). **Take the head off the full-body figures.**
**Two close-ups: with smile and without** — else model invents teeth/jaw on first laugh, "smile arrives as somebody else's mouth." Worth doing for every speaking character.
Solid neutral grey bg, soft light, no hard shadows. **Avoid the word "studio"** (draws actual studio with stands, bakes studio key). Write "no studio, no equipment, no walls." "Overhead key light" draws the lamp. **Rim light banned** — edge glow drags into every scene. **Hands empty** — every object is its own asset; a prop born in a sheet can never be dropped/thrown.

## STATES + NAMING
@char_CB_Kel_v9 / @loc_CB_warehouse_s6_v2 / @loc_CB_kal_street_s5-46_v3 (one plate serving scenes 5+46) / @prop_CB_gunTobin_s26_v2 / @prop_CB_sedan_interior_back (car interior is a PROP not a location — one of most reusable things built).
Canvas = source of truth: "if an asset is not there, it is not in a shot either."

## STRESS TEST is a VIDEO test
10 generations as real prompts: runs, raps, talks on phone, cries, laughs. "That is how you find out a face is only stable while the hero is calm." Test character + location TOGETHER; test him next to assets he'll share frame with. When it fails: fix words first; if same thing breaks again, rebuild the ASSET.

## LOCATIONS
3/4 wide or medium. Anchor object. One light logic. No people, no weapons in plate. Against render look: language of real surfaces — rust, cracks, tape, fingerprints, oil stains, water marks.
Reverse angle from video walk-through (as Hell Grind). **Dialogue location needs a KIT**: 3/4, front, reverse, + background plate for each hero. Pass-through location needs one angle.

## LOOK + COLOUR: decided at asset prep, not post
Visual bible before first shot. Film split into WORLDS, each one register (estate = drowned khaki-green + wet asphalt; grime scene = concrete + one CRT; mother's house = warm white + honey oak; Vernon's club = oxblood, mahogany, tarnished gold; Tika's = lacquered crimson, mirror-bright brass; Thames = black water; police = grey concrete no warm note).
Inside a world: **80-85% base field, 10-15% one or two accents, ~5% counter-note.** Accent not graded in — found as an object with a real source (green door, sodium lamp, orange tent, monitor glow).
**Separate one hue by finish and age, not shade**: both bosses in red+gold, but old one = patina (dried oxblood, tarnished gold, one aged lamp), new one = polish (saturated crimson, mirror brass, many identical lamps in symmetry).

## 15-BLOCK SKELETON — no negative block
SCENE CONTEXT · ACTIVE REFERENCES · LOCATION MAP · FIRST FRAME AND SPATIAL BLOCKING · FORMAT MODE · OPTICS · CAMERA · ACTION TIMING · PHYSICS · LIGHTING · AUDIO · CHARACTER ACTING · STYLE · QUALITY · POSITIVE CONSTRAINTS
Prohibition written as desired outcome inside relevant section.
**Every tag appears exactly ONCE, inside ACTIVE REFERENCES** — duplicated tag at end = most common reason a generation refuses to launch. Location ref carries inheritance ban (controls geometry/materials/light/atmosphere, never framing).
**Budget per generation: 9 images, 3 videos, 3 audio refs** — decides how many named heroes can share a shot.

## OPTICS in DEGREES off a ladder of 10 anchors
180° · 135° · 107° · 84° · 63° · 47° · 29° · 18° · 12° · 8°. Native zone 29-84° reliable; past it risk starts.
"Content decides the lens" — model infers lens from what's in frame (detail on 135° collapses, crowd on 8° collapses). Nail lens per shot or it slides to comfortable middle: "one lens per shot — 84°/47°/47°/29°/47°, FOV changes only on hard cuts."
Long lens needs whole observation pattern: "8° diagonal FOV, super-telephoto observation lens character, camera 20-25m from subject. Extreme background compression, background flattened into soft colour wash, only subject sharp. Foreground occlusion mandatory: blurred foreground objects occupy lower 30-45% of frame as oversized dark bokeh shapes."

## MASTER SHOT + SPATIAL MAP
Every scene opens with a master: wide, fixed blocking, ~1s, no lines/action. Hacks: "hm"; feed tail of previous line.
  Compass for this scene: the WINDOW WALL is the camera side (all coverage shoots from the window side — the 180° line is never crossed); the STAGE is deep frame-RIGHT; the red EXIT double door sits beside the stage frame-right; the chair rows fill the middle of the hall facing the stage. CAL stands at the second chair row, arm's length from the aisle; OLI at the stage edge, one long stride from the EXIT door; HORACE by the mixing desk. EXACTLY THREE people, nobody else.
Positions from what's VISIBLE in the plate, not distances. "Metres mean nothing to the model." (contradicts Hell Grind's "~3m" — Cully is the later, refined view.)
**When a generation contradicts the real location, re-read the REFERENCE, not the prompt** — cage-football scene attacked wrong end for several versions because written from memory.

## EYE-LIFE default for everyone
Micro-saccades, named gaze target, realistic blink rate, live catchlights. Controlled characters: blinks rare and slow — chosen stillness, never dead stare.

## INNER LINE example (no emotion adjectives)
  CAL — INNER LINE (unspoken, never voiced, never subtitled): "this room used to be the whole world." Micro-acting built from it: for once the ADHD engine IDLES — fast jittery stride carries him up the aisle, fingers worrying a loose thread — and then, looking at the stage, he actually STOPS: a rare full stillness, the fidget dying mid-motion; eyes make one slow pass along the stage edge and settle there; a small swallow; the half-smile arrives late and soft, not performed.
  OLI — INNER LINE (unspoken): "don't let them see it means something." The swagger walks in first — chin back, shoulders rolling once, the appraising squint of a man pricing the room — but the eyes betray him: they snag on the stage a half-second too long, one sharp nostril flare, a jaw clench swallowed down.

## MUSIC SCENES: rap + lip-sync pipeline
Model won't perform your song. Track written + recorded FIRST (full verse, real vocal, final mix). Cut into ~12s blocks on breaths, never mid-word. Each block = video file with BLACK picture + the audio. **Generation audio switched OFF** — vocal still drives lip-sync (mouth from waveform) but clip returns silent → copyright check can't catch. Track laid back in edit.
Add-on 1: "@[Video 1](video_1) — THE TRACK THEY ARE PERFORMING. The audio of this file IS the live performance. HORACE SPITS THIS VERSE: his mouth carves EVERY syllable of the Video 1 vocal exactly as it lands — rap is near-continuous, so his mouth rests ONLY in the file's own breath-gaps. (The file's own picture is black filler.)"
Add-on 2: LYRICS OF THIS BLOCK (file is the truth at edges) + LIP-SYNC LOCK (HARD) frame-accurate + MOUTH OWNERSHIP (other mouths alive — laughter, whoops — but NEVER mouth the lyric).

## LAWS INSTEAD OF REQUESTS
A rule becomes a law when it has a NAME, VISIBLE PROOF in frame, and a sentence stating what counts as broken. ~150 named locks, ~80 end in "= failed take."
- Scale set by 3 things at once: real-world measure + fraction of frame + comparison to object already in shot.
- Height set by a DIRECTION TO FAIL IN: "NOT taller by a single centimeter; if in doubt render him a touch shorter."
- Object count frame by frame (sandwich knocked from hand becomes two).
- Emotion CLAMPED FROM BOTH SIDES: "between joy and aggression; a rage-twisted face = failed take; a soft beaming smile = failed take; deadpan = failed take."
- Height ruler in prompt: "HORACE about 10 CM SHORTER — his eye-line sits at Cal's MOUTH level, his head-top clearly LOWER in frame."
- Off-screen lock: "Oli is NEVER visible — not a limb, not a shoulder, not a shadow, not a reflection."
- Speech count lock: "ENTIRE take contains exactly ONE spoken line — three words at ~6.0s; after it his mouth stays CLOSED; Cal speaks ZERO words."
- Event timecodes: "reactions land IN THE SAME SECOND, never a beat late."

## FIXES
- After 15-20 generations look for ANOTHER SOLUTION, not a better sentence. "Every failing shot we saved was saved by changing the shot, never by rewording it."
- Over 15 people crowd collapses to 3-5 → write as "bodies pressed against the stage edge with arms in foreground", never as a number.
- If model keeps drawing what you never asked for, BAN IT BY NAME (railway plate kept becoming a station → lock listing platforms/canopies/floodlights as absent + exact track count).
- Doors, hinge side, swing direction repeated every shot.

## POST
Generation supervising is its own JOB. Someone watches assembled cut for shots that technically exist but don't work (look lands a beat late, face drifts on 3rd second) → sends back with named fix. "Slop that survives to screen costs reputation; slop found in assembly costs one prompt."
