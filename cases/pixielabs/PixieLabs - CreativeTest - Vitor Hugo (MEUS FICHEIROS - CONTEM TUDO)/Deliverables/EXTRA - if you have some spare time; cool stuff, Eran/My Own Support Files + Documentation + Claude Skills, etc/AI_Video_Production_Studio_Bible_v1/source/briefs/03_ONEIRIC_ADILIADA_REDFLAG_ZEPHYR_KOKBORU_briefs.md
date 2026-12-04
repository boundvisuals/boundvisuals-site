# ONEIRIC — ~20-min photoreal short, 41,096 gens
Spine: one long 4-character dialogue in a dorm common room, held across dozens of shots. Hardest task = keep one room stable.
## Script STRESS TEST skill (tig-scene-engine): 5-element engine — Goal, Obstacle, Tactic, Reversal, Value Shift. Verdict per element, single weakest point, "what if" fixes from minimal to clean rewrite.
## Director's read: for each scene, ONE shared event every character lives through + each character's own PHYSICAL CHANNEL. Lab scene: event "the search for self-forgiveness" — Alfred relives in dream; doctor hides in flawless procedure; medic cares beyond checklist. Surface (routine rounds) = terrain only.
## Naming with scene + version suffix: @loc_ON_dorm_commonroom_front_s2 / @char_ON_Rudy_s2_v1 / @prop_ON_pizza
## CINEDANCE 12 blocks: SCENE CONTEXT · ACTIVE REFERENCES · LOCATION MAP · GAZE / EYELINES · FIRST FRAME AND BLOCKING · SEGMENTS (timed beats) · DIALOGUE · AUDIO · PHYSICS · LIGHTING · STYLE / FORMAT · POSITIVE LOCKS
## Real fragment (Scene 2) key techniques:
- "100% matches the reference" after every ref
- Character descriptor includes RELATIVE HEIGHT: "his head rises only slightly above the armchair back (about 5 cm)"
- Location ref "Controls architecture, materials, clutter, and light only"
- LOCATION MAP ends with EYELINES: "Sam looks screen-left toward Rudy; Bob looks screen-right toward Sam"
- SEGMENT 1 — SILENT ESTABLISHING WIDE (~0.0-0.5s): "every mouth stays closed and the room is silent"
- LENS per segment; "framed through soft out-of-focus foreground objects (coffee table items) as a soft foreground" for depth
- ACTION TASK inside each segment (skeptical, wants to shoot down, cuts off with flat sarcastic dismissal)
- DIALOGUE block with TIMECODES per line: RUDY (off-screen) 1.0s-3.6s / SAM 3.8s-5.3s / BOB 5.8s-10.8s. "Sam cuts in over the tail of Rudy's line." "when a character is not speaking, their mouth stays closed"
- AUDIO = voice identity only, separated from DIALOGUE = words
- Anamorphic via words: "widescreen frame with a gentle horizontal squeeze and soft oval bokeh, clean crisp lens glass with a matte finish"; lights as "soft, round, contained glows within their own sources" (never "flare")
- POSITIVE LOCKS restates everything critical once in one paragraph
## Diagram skill "everyday magic": once scene has diagram, coverage = conversation. "Give me the MCU on the blue" / "now the POV of the green" → re-staged diagram. Extends to trajectories (dashed colored path: start, path, end, trigger beat) and camera moves (arrows declared camera-path-only).
## Claude NEVER sees the diagram image — works from text description only.

# ADILIADA — 6-min series opener, 11,023 gens. Cold open → title sequence (2000s sitcom style) → post-title scene. Multiverse: same base face, everything else changes.
- **Depth map** as additional control: B&W image, light=near, dark=far. "Depth skeleton of the scene" → correct composition/volume/proportion. Without it space drifts.
- Storyboard stage: "only on the storyboard does it become clear how good a scene really is, as opposed to how good it was in our heads."
- Locations: Soul Cinema makes main REFERENCE FRAME the whole team leans on stylistically. Plant VISUAL ANCHORS (the chair, the window two talk by). Then edit all locations for colour/light/saturation to match in character.
- "Hold the face, change everything else. A new universe is a new look, not a new person. The base is never touched."

# RED FLAG — 2-min HK neo-noir, 3,524 gens, 1.85:1, Cantonese. Seedance 2.5 + Soul Cinema + Seedream 5.0.
~30 tagged assets incl. a SEPARATE SHELF OF STAGING DIAGRAMS. Every prompt calls @tag, never "the man" or "the door".
Li's descriptor pins SILHOUETTE (olive pinstripe suit, burgundy shirt, gold chain) because half the film his face isn't shown — recognisable from the back.
## Graded in the prompt, not post — style prefix:
  Style: 1990s Hong Kong neon noir, shot the way films were shot in the '90s. Arriflex 35 III, Zeiss Super Speed primes, spherical 1.85:1. Fuji Eterna 500T processed cool — coarse organic grain, halation on practical lights, shallow focus. Low-light night, crushed and moody.
(Tested Kodak Vision3 500T; Eterna won because shadows drift green.) NOTE: uses equipment names — contradicts seedance-prompt skill "no equipment names". Both approaches used by the same studio.
## The colour war (green vs yellow): model flipped teal corridors yellow. Leak came from REFERENCES (lit window, warm globe lamps) and model amplified. "no yellow" did nothing. POSITIVE form worked:
  The dominant color must be cold teal-green. Yellow exists only inside the lamp bulb and a palm-sized halo beneath it. If the frame turns yellow, the frame is wrong.
When reference had glowing window they couldn't crop: "That window glowing in the reference is switched off in our film." Model believed it.
## Diagram decides frame; location decides texture. Attach location photo → model takes it as framing ref. Split roles: flat outline diagram locks geometry+camera; location feeds only surfaces+light. Diagram attached LAST: "Composition and camera = the diagram, not the location photo." When model still grabbed wrong ref → DELETE that ref entirely. "Fewer anchors beat better instructions."
## Throw into wrong room: wides locked onto location ref's angle and dragged action into its geography. Demoted locations to "place, set dressing and light", banned shots from sitting on reference's axis, nailed with anchors: "camera looks only at the kitchen, red beads in foreground, he flies headfirst through the beads."
## Physics written down: doors (hinge side, in/out swing, tiger only on outer face) repeated every shot. Scale ruler in text: "railing is 110 cm; on a 185 cm man the top rail lands just above his belt." Anatomy headcount: "only two hands in frame, both belonging to same person, entering from same sleeve." Window open/closed → separate asset with window open (model trusts reference over story).
## Walking is the hardest stunt: stairwell rise written as physics "lifted into frame one invisible step at a time, over two to three seconds", opening = named mandatory object. Walking lock: "heel lands first, strict left-right alternation, one foot always on the ground." Two side by side: "shoulder to shoulder, on one depth line, both heads the same size." Camera speed matched across cuts: "camera speed of shot 9 equals shot 10, exactly."
## Fight cannot be edited into smoothness: independent clips = choppy. Fixes: FRAME-CHAINING (last frame N = first frame N+1, action crossing the cut mid-move) + money move as ONE continuous take, whole combination as single timeline in seconds, real-time, slow-mo BANNED BY NAME. Choreography as fight coordinator's notes with named + VECTORED moves: "she rolls him over herself with her foot; he lands face toward her, head toward the window." Stick-figure diagrams for hands/legs at each keyframe. When full-body too expensive: cut into the body — inserts of hands, waist, feet ("a close-up of feet is far harder to break than a wide of two bodies").

# ZEPHYR — 10:48 ep1, 18,682 gens; SPECIAL 5:07, 4,837 gens
- Personalities first (5 girls: leader / sniper / mother / tactician / youngest). "Knowing your characters makes it much easier to write acting, reactions, arcs."
- Mecha design tied to personality (Naomi caring → modified cargo robot with hooks, cables, fire extinguisher).
- **Character sheet lesson: if the model SEES a detail it will try to SHOW it.** Sheet with open hatch → hatch open when shouldn't. Erased that state; became cautious with retractable parts. **Multiple sheets per scenario even if difference subtle** — upload sheet with extended weapons only when it exists in scene; close-up of weapon as separate input. Little descriptions under details almost useless — must describe operation in prompt.
- Concert outfits: first performance in battle gear (audience hasn't learned to tell them apart), final concert new looks.
- SPECIAL: "impossible shots" — **INVERTED the character sheet** to bake upside-down physics into input (Naomi "inverted" state). "Change the input" beats fighting with prompt. **Reference layout images as positional guide** (not shot inputs) for spatial orientation. For rescue shot: LESS strict prompting, key anchor points only → consistent object placement + fluid variation in camera → edited best cuts. **Structural approach: design a standout scene and build surrounding edit toward that culmination.**

# KÖK BÖRÜ — 15-min animated (trailer brief), 12,052 gens, SIGGRAPH 2026
Hybrid: hand-drawn inputs (character designs, props, painted textures) guide AI. Assets began as AI gen → hand-edited/painted in Photoshop via plugin. "Keep brushstrokes loose to maintain painterly textures — quality of textures affects character performance later."
System prompts through Claude MCP + 15-page script included for context. Stable STYLE PREFIX + CONSTRAINTS paragraphs at START of every prompt (contrasts with Hell Grind's END placement).
  Style: STOP-MOTION ANIMATION — stepped frame-by-frame, a HAND-PAINTED 2D moving oil painting, NOT clay, NOT puppets, NOT 3D. True 12fps, ANIMATED ON TWOS: each pose held two frames then snapping, never gliding. Constant painterly BOIL. NO smooth interpolation, NO motion blur, NO morphing, NO liquid or melting surfaces. Style from @[Image 1]. [chars from images 2-4, yurt ext/int images 5-6]. THE INFANT from description: [...] NOT a second active child. Atmospheric motion (drifting snow, breath-vapor, smoke, ember-glow flicker) moves SMOOTHLY; figures step on twos with secondary action.
  Constraints: [repeats style] a quiet dialogue scene of FACES and PAUSES not action played slow emotion in held looks and silence; cold blue dusk outside warm low ember-glow inside soft NO rays NO beams NO god rays faces readable never black voids neutral white balance not a blue filter muted desaturated; No music. Only SFX
Folder per shot with all iterations. Final folder = earliest style tests. Colour graded manually by in-house colourist. Trailer music licensed (Artlist); final = original score.

# HUNTRESS'S TALE — 1:21 animated, 229 gens, 86,686 credits. Stack: Seedance 2.0 86.9%, Nano Banana Pro 9.6%, Soul V2 2.2%, GPT Image 2.0 1.3%. (No process brief — only stack stats.)
