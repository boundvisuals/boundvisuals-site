# HELL GRIND — 95-min feature, 15 people, <$500K, 14 days generation, Cannes 2026
115,446 generations. Video+speech: Seedance 2.0. Faces/locs: Soul Cinema. Edits: Nano Banana Pro + Seedream 4.5. Text-in-frame/props/reverse angles: GPT Image 2.
"Began as a short series and grew into a feature. The working formula came together near the end. This brief is that formula."

## CHARACTER SHEET = 3 images
Close-up face + full body front + full body back. **FRONT FULL-BODY HAS NO HEAD.** On wides the model took the face from the tiny blurry full-body figure. Remove that head → only one place to take the face from: the close-up.
Faces born in Soul Cinema (creative model, several versions per prompt) → **pick the most BELIEVABLE, not most beautiful**. "Beautiful but fake" shows in video when too late. **Always check eyes for catch-light** — without it face looks dead, no video model can act with a dead face.
**Keep the sheet boring on purpose.** Neutral grey bg, flat light, real skin with pores, no retouch. Cinema look lives in locations + video prompts, NOT the sheet. Bake grain/lens into sheet → character carries it into every scene and stops reacting to new light. Best-understood sheets: large portrait in 3/4 view.
Clothes/scars/blood = POINT CHANGES: make change in image model, then mask onto original in editor. **An image never runs through a model twice in full.** Each pass destroys texture, drifts colour; after two passes face turns symmetrical, plastic, lifeless.
**STRESS TEST before lock:** 10 generations, different poses + light. Recognisable 10/10. Not alone — next to other assets, in real scene light. "A hero who looks stable alone often breaks when he shares the frame." Fail → problem is your description, not the model.

## VOICE is not an asset — it's a written condition
Seedance holds 3-4 voices per character inside one tonality. Lock in pre-production: register, tempo, accent, manner. Pasted as-is into audio field every time.
  Voice: deep, gravelly bass-baritone; slow, calculated pacing; London street accent; menacing calm — he never raises his voice.
Stress-test the voice the same way.

## BEHAVIOUR PROFILE per hero (one paragraph, before shooting)
How he moves, hands, nervous habits, eyes, how he breaks under pressure. Source of truth; each scene adapts to posture. Impossible behaviour is TRANSFERRED not deleted (pacer sat down keeps energy in swaying, finger-tapping).

## EVERY STATE = separate asset
@roco, @roco_wet, @roco_blood. Mix states in one text → model mixes between shots. Locations: day/night/rain = 3 assets. Props: artifact had 3 versions (full for CU, small bloodied for palm reveal, "hidden" for clenched fist — prompt forbids crystal, allows only blue light between fingers). "Splitting states is cheaper than fighting the model."

## LOCATIONS
- Shoot location sheet in **3/4, not frontal**. Frontal = flat wallpaper; past edges model invents. 3/4 gives depth, covers almost full circle of angles.
- **Leave an ANCHOR** (column, lamp, sofa) and tie staging to it. "Hero at the lamp, facing the door" works; "hero in the room" is a lottery.
- **One light logic**: one source, one shadow direction, never two suns.
- Reverse angle way 1: generate corner of same room in image model matching soft focus.
- Reverse angle way 2 (found late): generate VIDEO of empty location, camera slowly walks through → model draws other sides consistently. Screenshot the angle, improve in image model. Full location sheet from one image.

## REFERENCE ROLE NAMING
Name role of each ref in prompt or model decides wrong (copies composition instead of face). Location refs get inheritance ban: "do not use as a starting frame, do not inherit the composition, angle or colour — take only the space and texture."

## PROMPT SKELETON (15 blocks, rigid)
SCENE CONTEXT (header "EXACT N CHARACTERS — NO DUPLICATES") · ACTIVE REFERENCES · LOCATION MAP · FIRST FRAME AND SPATIAL BLOCKING · FORMAT MODE · OPTICS · CAMERA · ACTION TIMING · PHYSICS · LIGHTING · AUDIO · CHARACTER ACTING · STYLE · QUALITY · POSITIVE CONSTRAINTS
Character-count header not a formality: model adds people, clones furniture. "exactly ONE mannequin, NEVER render a second one."
Present tense, short sentences, camera inside the action. **Up to 3 sentences per beat** — overload a beat → model smears it. Prompt itself can be 3,000-4,000 words; length isn't the enemy, an overloaded beat is.
- Actions only POSITIVE: not "does NOT fall on his back" → "falls on his stomach"
- Character in frame from first frame, never looks into camera unless asked
- **Never write age** — content filter stricter on minors; give role, clothes, action
- **Ban dictionary**: "dark"→"low key", "jolting"→"rapid motion"

## STYLE PREFIX (pasted end of every prompt)
Style: 8K IMAX. Photorealistic — no 3D render, no game engine, no game-cutscene aesthetic. / Cinematography: floating immersive camera that lives with the actors; natural motivated light; painterly composed frames, strong silhouettes against the light. / Lighting: Natural light only — contre-jour backlight, camera on shadow side, atmospheric haze throughout. Key light from sky and windows only. / Color: 60:30:10 — dominant / secondary / accent. / Camera: Physical cine lens. 180° shutter motion blur. / Skin: Pore-level realism — vellus hair, asymmetric moles, capillary flush, pore-shadow matching on-set light. / Acting: Hollywood — micro-pauses before reactions, precise eye-line, wet living eyes with catch-lights, visible breath and chest rise. / Physics: Gravity and inertia respected — mass has real weight, correct contact shadows. No floating props. / Composition: Rule of thirds + golden ratio. Every person moving from frame one. / Continuity: Characters, props, environment identical across every cut. No identity drift. / Technical: 24fps smooth motion. 8K detail. No jitter. / Audio: Environmental SFX only. No music. No subtitles.
Closing tags: Photoreal. NON-IP. [AR]. [duration]s. SFX only. NO CGI. Cinematic.

## GEO SPATIAL LAYOUT (the fix for teleporting characters)
Floor plan in a few lines: landmark objects, what's right/left, where camera stands. NO heroes, NO action — only the place. Written ONCE per scene, pasted into every shot unchanged.
  GEO SPATIAL LAYOUT (locked across every shot — pure spatial map):
  — PLATFORM = raised circular ritual stone disc at the edge of a cliff.
  — ALTAR-MONOLITH: at the cliff edge, MID-RIGHT position relative to the platform.
  — RITUAL CENTER: CENTER-LEFT, ~3 m from the altar.
  — 180° AXIS: camera ALWAYS stays on the corpse-field side — it NEVER crosses the line.
  — BACK-LIGHTING: crimson horizon glow comes from BEHIND the platform.
Sides exist only from camera ("frame-left"), never "left of the hero". Positions from landmarks + metres. State camera side + line never crossed. After every cut re-name who is where + where they look. Static dialogue → a CORNER of the room, not the whole room.

## THE FIRST SECOND IS ALWAYS A WIDE
One second, no lines, no action: model "photographs" the arrangement and holds it. Remove it → characters swap places. Hack: someone says one short word ("hm") → Seedance treats wide as separate shot. Feed the TAIL of previous clip's line into that first second → actor answers right thing in right tone, clips glue at seam. Cost: 1s runtime. Saving: hours of reshoots.

## ACTING: behaviour not feelings, physics not adjectives
Goal + obstacle → change how he fights: jokes → fails → pushes → fails → begs. Each change = visible event (pause, posture, tempo).
Emotion words → shallow improvisation. Describe MUSCLE: tremble, jaw clenched and flexing, cheekbones drawn, exhale through nose. Add INNER (unspoken) — one line of inner monologue per stretch.
**Phased blinking**: "one lazy blink → a quick DOUBLE-BLINK → one HARD reset-blink" — cheapest sign of living face. Clear gaze direction or darting eyes.
**Micro-life rule** against frozen faces: one visible micro-event every 1-2s. Stillness = held tension, never "nobody moves" (calming phrases freeze the frame).
Three signs of a living shot: (1) reaction starts BEFORE other line ends; (2) emotion doesn't switch off — breath still uneven, tail carries into next clip; (3) hands stay busy — strongest accent is when work STOPS because of what he heard.

## DIALOGUE LINE construction
Voice + emotion → line in quotes → physical action → facial reaction. Lines ONLY in audio section, not one word in action. Hard block: everyone speaks ONLY the line in quotes; non-speakers completely silent; "half-laugh" in action = facial expression, no sound. Write the mix: voices clean close, ambience under, dips on speech. Rare names get transcription. Seam tricks: feed tail of previous line on wides; open each generation with the line that closed the previous.

## ORGANISATION
Scene blocks in film order, each in own shotlist file. Descriptors + Style Prefix as CONSTANTS (one edit updates all). Batches scene by scene. Surgical iteration: one line changes. Everything logged: version, what changed, verdict.
**10-15 rule**: if shot didn't come together in that many iterations, problem is not wording. SIMPLIFY THE SHOT: split in two, remove action, change angle.

## DEADLINE SOLUTIONS
- Complex action never in middle of timing. Action OPENS the prompt: "he is ALREADY mid-swing, the door ALREADY cracking". Approach = separate shot.
- Crowd = one "character" asset with range of heights/clothes + 1-2 lead extras with own assets. State number directly "20+".
- Transitions between spaces hold on a THRESHOLD: both location assets in one prompt, seam = doorway with light contrast ("warm amber room, cold blue corridor beyond the arch").
- Giants: size comparison in every prompt + human figure in frame. SCALE LAW — VISIBLE PROOF: "head lost in dome darkness, open palm as wide as a family car, ROCO at his foot reaches just above ankle. Silhouette at least FIVE TIMES human height, frame cannot hold both feet and head. A guardian that reads as a large man = failed shot."

## POST
Edit ran PARALLEL with generation; editor ordered what was missing ("need cutaway to hands"). Generations feel slow → cut more aggressively than feels right; **trim first + last half-second of every clip** (edges drift).
After picture lock: separate cleanup pass (extra fingers, boiling textures, fake text). Small defects retouched frame by frame; broken shots regenerated from saved final prompt with one line changed. Priority: faces + hands CUs. All before colour.
Colour = unification first; look baked into location assets in pre-pro → colourist refines not invents.
Voices NOT re-recorded — cleaned from generations (noise removal, evening timbre, placing in space). Sound design + music on continuous ambiences — one shared atmosphere glues shots.

## FIVE RULES
1. Assets first (locked + stress-tested). 2. Describe everything every time. 3. Change one thing at a time — one line per iteration, log everything. 4. Give the model LESS freedom — corner not room, anchor not open space, map not guesswork, one action per shot. 5. If it won't come together — simplify the SHOT, not the words.
"The pipeline does not need fifteen people to work — it needs the rules followed. It scales down to a team of one."
