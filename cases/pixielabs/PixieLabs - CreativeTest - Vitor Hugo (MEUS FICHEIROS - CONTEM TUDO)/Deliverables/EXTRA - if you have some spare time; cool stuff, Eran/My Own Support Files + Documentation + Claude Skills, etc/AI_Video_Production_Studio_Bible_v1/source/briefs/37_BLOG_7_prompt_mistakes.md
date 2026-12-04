# Higgsfield blog — "Common AI Video Prompt Mistakes" (Aug 2026) — 7 mistakes, each with BAD→GOOD prompt pair

## Why the same prompt differs every run
"A prompt only carries what gets written into it. Everything left out still gets decided, just by the model instead of by you."
"A reference image fixes appearance. It says nothing about how a hand moves, where the light falls a second later, or where the camera ends up."
"Detail competes for attention. A single dense paragraph covering face, gesture, lighting, camera at once → hands, expressions, positioning suffer." → separate blocks.
"Every extra person and every extra beat multiplies this."

## The 7 mistakes → 3 groups
UNDERDESCRIBED SUBJECT: (1) plastic/fake characters → exact age, build, clothing + ref; (2) extra fingers/fused hands/slop → name every point of contact and where every object sits; (3) emotion doesn't read → tie to visible action (gaze, held breath, sigh)
UNDEFINED CAMERA/LIGHT/MOVEMENT: (4) atmosphere misses → name source, angle, time of day; (5) movement warps → path as start/end/sharpness, never adjective; (6) clutter/lost focal point → one job per shot
UNBLOCKED SCENE: (7) characters lose positions → storyboard/block first

## 6-step prompt build (their order)
1. Set scene + lock cast (setting, duration, real-time vs stylized; each person exact age/build/outfit + one distinguishing detail; "these stay identical across every cut")
2. Block BEFORE action (positions relative to each other and camera; direction of movement; camera side consistent)
3. Camera as PHYSICAL setup not mood (FOV, distance, static/handheld/moving, movement type named)
4. Action as shot list, one beat = one action = START position → END position; name every point of contact
5. Physics + lighting as REAL EVENTS (weight, gravity, fabric, fire, water; one source, one direction, one colour; rule out doubles — second sun, stray flare)
6. Audio + finish (what's heard, whose line, music yes/no; film stock, grain, grade; no text/logos/watermarks)

## BAD-PROMPT TELLS (the vocabulary that produces slop)
"very cinematic, emotional, 4k, hyperrealistic, best quality" · "add more people if it looks better" · "dynamic cinematic angles, pick the best composition" · "whatever framing looks best" · "fingers intertwined and melting into each other, hands blending" · "gorgeous sunlight bursting through the curtains with cinematic lens flare and pulsing god rays" (→ two suns) · "the jet bends and flexes as it banks, fluid dynamic motion" (→ rubber jet) · "whatever angle looks coolest" (→ ends on rider not product) · "epic anamorphic flares in every shot" · "dramatic slow motion" (uninvited)

## GOOD-PROMPT PATTERNS (verbatim fragments to reuse)
- Cast lock: "CAST, five distinct people, no repeated face or wardrobe: P1 man 32, dark-blond, light grey henley. P2... Exactly five people. No twins, no duplicated wardrobe, no extra figures."
- Blocking with coordinates: "Fire foreground center, x50 y74, blurred. Group in a semicircle beyond it, 1.5 m from flames. Camera stays on one side of the fire; the 180 axis runs through the fire and is never crossed. P3 and P4 stay screen-left looking camera-right; P1, P2, P5 stay screen-right looking camera-left. First frame already shows three people seated in position, no empty establishing frame."
- Per-segment optics with distance: "Seg 1 and 5, 47 degree FOV, camera 3.5 m, group two/three-shot. Seg 2 and 4, 29 degree FOV, camera 4.5 m, close-up with a blurred listener's shoulder in the near foreground."
- Shutter: "shutter 270-360 degrees, natural motion blur"
- Speech ownership: "Only the named speaker talks; listeners keep lips closed. No offscreen voices."
- Fire physics: "Fire burns like real wood, fast irregular tongues, tips breaking off, uneven height, thin smoke drifting one way. Sparks rise on turbulent curved paths and fade, never in straight lines."
- Light as physics: "Key is the fire itself, 2200-2700K, from below. Fill and rim from cold 6500K dusk sky... Firelight swells slowly and organically with the flame shape, shadows rolling off gradually. No high-frequency strobing, no stepped luminance jumps, no unmotivated source. Warm catchlight in every eye."
- Hands finger by finger: "His right hand rests flat and open on her upper back, fingers distinct. Her left hand sits on his shoulder with five separate visible fingers. Their other two hands are clasped at chest height, two anatomically separate hands with individual fingers, knuckles and skin folds readable throughout the turn. Hands never fuse, never sink into fabric."
- Walking: "Each step lands with a real heel-to-toe contact and weight transfer, soles gripping the rug, no sliding, no floating."
- Set rigidity under camera move: "All furniture and props keep rigid, stable geometry while the camera moves; nothing warps or shifts scale with parallax."
- One sun: "Warm 4000K afternoon sun as backlight through sheer curtains, constant intensity... No lens flare, no pulsing rays, no flicker."
- Stillness as direction: "Both hands stay still and relaxed on the carpet, palms up, fingers loose and unmoving. No twitching, no curling, no gesture."
- Jewellery as rigid body: "The gold bracelet stays a rigid ring locked to the wrist, sliding only as far as gravity allows, its engraving fixed."
- Hair contact: "Hair rests on top of the carpet pile with real contact and slight strand displacement as the head turns, never passing through the fibres."
- Audio synced to visible: "One heavy slow inhale and exhale, synced exactly to the chest rise and the parting lips"
- Vehicle: "Right-hand drive, steering wheel on the right in every exterior and interior shot." / "SCREEN DIRECTION LOCK: The car travels right-to-left in every exterior shot."
- Spray physics: "fine dispersed water and mud droplets burst outward and fall fast, thin spray that clears within half a second, silhouette of the car never hidden by a solid wall of mud"
- Jump physics: "a fast clean parabola, apex reached in under half a second, immediate descent, heavy landing with suspension compressing hard... No hovering, no mid-air pause, no slow motion."
- Mechanism: "Wipers are rigid mechanical arms with a fixed pivot, no bending, no morphing."
- Audio distance: "Engine level drops with distance and loses high end when the car is far or out of frame."
- Rigid body: "Rigid-body aircraft, nose, wings, tail and nozzles move as one solid unit through the bank, zero flex... Wingtips hold exact length and dihedral at maximum roll."
- Flare only when motivated: "Anamorphic blue flare appears only when the sun is actually in frame, never as a random burst."
- Audio pan/doppler: "Low turbine roar with the source panned to follow the jet across the stereo field, dopplering as it swings. Under the bridge the sound goes muffled and reflective"
- One job per shot (commercial): "1. Macro pan across chain... 3. Studio side tracking of the whole bike... 8. Detail of the hand squeezing the brake lever... 11. Wide, rider standing beside the bike on the summit, back to camera, long held final beat."
- Product pixel-lock: "Frame geometry, shock mount, cable routing and decal placement stay pixel-identical in the studio shots and in every riding shot."
- Biomechanics: "soles stay fixed on the pedals, ankles articulate, cadence matches the wheel speed, legs never intersect the frame or slide free of the cranks. Through the switchback the outside pedal is down and loaded, the inside pedal up"
- Particles: "Dirt, gravel and dust are three-dimensional particles with weight, thrown off along the tangent of wheel rotation, arcing and falling under gravity, settling on the ground."
- Solid bodies: "shoulder pads meet and stop each other, no player passes through another, no mesh overlap on contact. Every collision transfers momentum, staggers the smaller man and compresses the pads."
- Catch: "The ball decelerates into the hands, the gloves close around it and absorb it with a visible squeeze, then it stays locked to the forearm."
- Crowd: "Stands filled with individually moving spectators, varied posture and timing, camera flashes at random intervals."
- Text ban positive form: "Field markings are only plain white yard lines and hash marks. No lettering, no team name in the end zone, no banners, no scoreboard text anywhere in frame."
- Per-location light logic: "Studio: soft even diffused. City: overcast daylight, low sun behind. Forest: warm side/back light broken by canopy. Mountain: hard midday sun. Final: low golden sun behind the rider. Each location keeps one consistent motivated direction."

## Diagnostic rule
"A prompt problem changes on every run. A settings problem is wrong the same way every time."

## Final checklist
Character detail (age/build/clothing + ref) · Points of contact named · Emotion tied to visible action · Light source/angle/time named · Movement explicit turn/tilt/angle · One job per shot · Complex scenes storyboarded first
