# THE TRIGGER — Project Brief (Higgsfield Studio, updated 31/08/2026)
Source: https://higgsfield.ai/@higgsfield.studio/projects/trigger (user copy-paste)
Stats: 5431 assets total | 2495 base assets | 6 scenes (443/32/818/291/341/879 gens) | 5429 generations | 8:35 runtime

## Logline
An ageing hitman takes his orders in a diner, printed under the price of coffee and apple pie. When the new order names the soldier who once dragged him off a roof in Afghanistan, he has to decide which of his two lives he is still living in.

## About
Photoreal AI short. Every frame generated. Characters exist only as reference assets; every shot born from references + text.
Two timelines that never share a look: PRESENT (NY night) / PAST (Afghanistan day).
Night material: 90% of frame is black; performance lives in one eye, one rim of light. Video model fights this: lifts blacks, invents dusk sky, brightens faces, redraws printed text every frame. "Holding the dark and holding the print is the hardest technical task — most of the pipeline exists to solve it."

## Tools
- Seedance — every shot, all video + speech. Assets as named elements.
- Soul Cinema + Soul 2 — character pipeline, location plates.
- Seedream — character sheets, props, surgical edits when a plate fails on one detail.
- Claude + skills — acting system, diagram/blocking system, film's standing prompt rules "so nothing agreed once gets lost in iteration twenty."

## 01 DEVELOPMENT — "script written for a model with no memory"
Every scene broken down BEFORE a single generation: EVENT of scene, each character's MOTIVE / GOAL / OBSTACLE / TACTIC, and THE ONE PHYSICAL ACTION that carries it.
Ex: nest reveal — Event: a man recognises the thing he used to be. Nobody plays fear. Terrence registers the shape once, one second, eyes + stopped breath — then already running.
Ex: diner — Event: a delivery. Jack's tactic: make it ordinary. Reads the line naming a man and does nothing. "The nothing is the character."
→ produces the DIRECTOR'S READ per scene → prompts written FROM the read. Camera/grade/sound follow it, never lead.

## 02 PRE-PRODUCTION
### Assets = text + image pair
Text descriptor goes in every prompt word for word; image is the anchor. Nothing generated until every asset in the shot exists, is named, is locked.

### Naming convention (one tag per element)
@char_SN_Jack        character + project + name
@char_SN_Jackarmy    same man, Afghanistan state
@loc_SN_nest_win     location + project + name
@loc_SN_nest_ext     same building, exterior
@prop_SN_rifle       prop + project + name
A new STATE = new asset with new name, never overwrite.

### Character sheets — two passes, two models
1. Face: Soul Cinema, ALWAYS in close-up → identity at max detail. This close-up is the anchor every other asset is checked against.
2. Looks: Soul 2 builds full-figure with wardrobe matched to locked face.
3. Assembled in Seedream with HARD CONDITION: original close-up portrait preserved UNTOUCHED, never runs through a model again. Every state change (dust, sweat, hood up) integrated point-by-point with masks without touching the base. "The base stays the same pixels."

### Locations — anamorphic look: bake it into the plate
Asking video model for the look → optics drift shot to shot. Fix: generate the location plate WITH the anamorphic character already in it. Video model reads optics off the asset. "The plate itself becomes the lens."
Block for end of location IMAGE prompt:
  STRONG anamorphic lens character: horizontal squeeze and compression, oval elliptical bokeh, horizontally stretched highlights, cat-eye at the frame edges, subtle chromatic aberration toward the edges. NO lens flares, NO light streaks, NO floating bokeh circles. 2.39:1.
In VIDEO prompt those words NEVER appear — even as bans. "Naming a flare summons a flare." Video prompt describes clean glass and contained glows only.

### Night look — same trick
"Very dark" in video prompt still delivers dusk. Two fixes, both at asset stage:
1. Bake darkness into plate. Video exposure follows exposure of FIRST FRAME, not adjectives. Plate 2-3 stops down, crushed blacks, single cold rim → shot inherits.
2. Crop the sky out. Sky in frame always drifts to blue hour. Fill window edge to edge with brick facade — no skyline, roofline, clouds. Brightest thing in frame = a practical.

### Grades locked per timeline
PRESENT NY: teal-green shadows, sodium amber practicals, dirty amber-yellow paper | 2-3 stops down, crushed blacks, no clean whites | fine 35mm grain | locked off or slow mechanical push, camera physically travels never zooms
PAST Afghanistan: honey-and-sand, creamy gold sun, dusty tan/khaki | 1.5 stops down, low contrast, milky lifted blacks, gentle halation | 16mm grain | violently unsteady handheld, rolling horizon, focus hunted by hand

### Voices = written conditions (AUDIO LOCK)
Voice drifts between clips unless pinned. Written block — register, timbre, tempo, manner — decided once, pasted verbatim, never a synonym changed.
  JACK — voice: low dry male baritone, worn and unhurried, slight rasp at the bottom, minimal dynamic range; speaks under the level the room needs, close in, one short phrase at a time with real gaps between them; radio discipline even off the radio. No theatrical colour, no rising ends. American.
For same voice across shots generated weeks apart: picture first, then RE-DUB from single voice reference in dedicated voice-replacement pass — picture untouched, audio only, matched to mouth on screen.

## 03 PRODUCTION
### Video prompt — ONE FIXED BLOCK ORDER
SCENE CONTEXT · REFERENCES (ranked) · LOCKS · GEOGRAPHY / BLOCKING · FIRST FRAME · TIMELINE (timed beats) · DIALOGUE · ACTING TASK · PHYSICS · LIGHTING · GRADE / LENS / FORMAT · SOUND · FORBIDDEN
"Every prompt is an island." Positions, poses, wardrobe, props, optics, light spelled out from scratch every time. "Same as previous shot" = instruction to a model with no "before".

### IRON RULES (learned by generating the wrong thing first)
1. Say what is there, not what you avoid. "American" put a flag on a sleeve; "no flag" put it back. Describe plain bare fabric → gone.
2. Bind geometry to the FRAME, not the object. "Left side of the gun" read as frame-left. Rewrite as "the near side facing camera".
3. One reaction per beat. React/glance away/react again is the model default and kills the moment. State reaction once, then movement.
4. Scale by cues, not measurements. Car roofs from above, tops of stoop steps, foreshortened figures = how altitude reads. Metres do nothing.
5. Countable events need proof. One flash = one rocket, with emptied tubes visible; else 9 rockets from 4 tubes.
6. Physics beat sequences. A man hit reads dead only if he falls as dead weight — head first, asymmetric shoulders, knee folding inward, glove dragging. A list of states reads as a robot.
7. Vary size and angle every shot. Left alone the model centres everything from the same 3/4 height forever.

### Staging maps (method: Tigran Mutafyan)
For precise multi-character disposition. Make the model treat attachment as SPATIAL DATA, not a picture to copy.
1. Attach frame to reproduce; ask for the map. Frame = composition-only guide (framing, angle, crop, positions, poses) — none of its photographic look. Cropped bodies stay cropped.
2. Generate map in image model: flat schematic line drawing on white — each figure thin outline in own muted colour, furniture simple outlines, faint grid. NO LETTERS on drawing.
3. Attach map to video prompt with CONNECTOR block binding each colour to asset tag: "@A = the BLUE figure = @char_SN_Jack → prone on the table, facing frame-left". State map defines positions ONLY; style/light/faces/wardrobe come from location + character refs.
Safety: letters live in prompt text only (rendered letter bleeds into shot). Connector in POSITIVE form only ("no flat illustration" still injects "flat"). Map always FRONT VIEW from camera side, never top-down floor plan — "video models think in frames, not blueprints".
Editing a map: name elements by colour never by person; regenerate from the ORIGINAL frame never from previous drawing (feeds back the drawing's flaws).

### Acting — tasks, not emotions (method: Tigran Mutafyan)
"Sad" → caricature or dead face. Each character gets an ACTING TASK: invested in a tactic to reach a goal; emotion born from that fight on screen.
Block names: scene's shared direction, motive + goal, obstacle, tactic (as what he's DOING to his partner, eye-work named as action).
"The eyes are the whole game. Aliveness = the mind visibly working on a task." Dead glassy eyes never fixed with lighting/catchlight — fixed by giving the eyes a job.
  ACTING TASK — [NAME] (invested in his tactic; the work happens in his eyes):
  SCENE DIRECTION (shared, unspoken): [one line]
  MOTIVE / GOAL / OBSTACLE: [his fuel, his fight, what presses on it]
  TACTIC, moment to moment:
  — "[dialogue words]" — [verb at the partner + what the eyes check]
  (Safety: gaze always engaged in the task; natural blink cadence.)
Film rule: UNDERPLAY. Faces slack from eyebrows down, no scowls, widened eyes, gasps. Read off eyes and breathing.

## 04 POST
### Five stages to picture lock
01 Assembly — all scenes in script order, no rhythm; see whole film, find sags + coverage holes
02 Rough cut — rhythm, trims, rearrangements; RE-GENERATION LIST formed here
03 Generation supervision — QC pass: regen broken shots, clean slop, before fine cut
04 Fine cut — precise fitting, screenings with cold viewers
05 Picture lock — no new gens except emergency fixes, with notice to colour + sound

### Transitions designed, not found
Each junction matched on movement direction + sound (cup's shadow sweeping frame → till drawer opening; wiper blade crossing lens → smoke thread on same axis). Every clip generated with 8 extra frames head + tail as handles. Cut lands on frame where covering element fills ≥90% of picture — never after it has cleared.

### Colour + sound
Every gen arrives with built-in grade → colourist's job is UNIFICATION + pushing night further down than any model delivers.
Sound = design only, no score inside scenes. Room tone, paper, brass, mechanism, city. One low sub-bass thud per transition, same level, never accelerating. "The absence of music is a rule, not a budget."

## 05 CONCLUSION — what holds it together
- Assets first — not one shot until every char/loc/prop named, versioned, locked
- Describe everything, every time — model has no memory
- Say what you want, not what you avoid — words you write are words you summon, including inside a "no"
- Put the hard things in the plate — optics, darkness, printed text won at still stage
- Bind everything to the frame — left/right, near/far defined by picture not object anatomy
- Direct, don't describe — event, motive, goal, obstacle, tactic. "The director's craft is the one part the model can't invent for you yet."
