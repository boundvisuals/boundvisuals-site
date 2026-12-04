# 03 — Assets: the canonical bible

An asset is a pair: **text + image**. The text descriptor goes into every prompt word for word; the image is the reference the model anchors to. Nothing is generated as a shot until the asset for everything in it exists, is named, is locked and has passed its stress test.

## One naming convention for the whole project

```
@char_PR_Jack_v3            character + project code + name + version
@char_PR_Jack_wet_v1        the same man, a different STATE — a new asset, never an overwrite
@loc_PR_nest_win_s3_v2      location + project + name + scene it was built for + version
@loc_PR_street_s5-46_v1     one plate serving scenes 5 and 46
@prop_PR_rifle_v1           prop + project + name + version
@prop_PR_sedan_interior_back  a car interior is a PROP, not a location
@staging_PR_s3_v1           a staging map (see 04)
```

One element, one name, used identically on the canvas, in documents, in prompts. A project of any size grows duplicates without it — the same window living under three names, nobody sure which is real. The canvas (or folder) is the source of truth: if an asset isn't there, it isn't in a shot.

## Every state is a separate asset

`@roco`, `@roco_wet`, `@roco_blood`. Day, night and rain are three location assets. A key prop had three versions in HELL GRIND: full for close-ups, small and bloodied for a palm reveal, "hidden" for clenched-fist shots. Mix states in one description and the model mixes them between shots. Splitting states is cheaper than fighting the model. A new state never overwrites — it gets its own name and version, and shots already generated keep the version they used.

## Character sheets

**Three panels in one image:** full body front, full body back, and a large close portrait in **three-quarter view** (the face from two angles at once).

**Take the head off the full-body figures.** On wides the model copied the tiny blurry face from the full-body panel. Remove it and there is only one place to take the face from: the close-up. This fixed a whole class of broken shots.

**Two close-ups: with a smile and without.** Otherwise the model invents the teeth and the jaw the first time the character laughs — "the smile arrives as somebody else's mouth." Do this for every speaking character.

**Keep the sheet boring on purpose.** Solid neutral **mid-grey** background (never white). Soft, low, diffused light, slightly underexposed; no hard shadows, no hotspots, no blown highlights. Real skin with visible pores, no retouch. The cinema look lives in the locations and the video prompt — bake grain, lens character or a rim light into the sheet and the character carries it into every scene and stops reacting to new light.

**Vocabulary that breaks sheets:** the word "studio" draws an actual studio with stands and lights; "overhead key light" draws the lamp; rim light drags into every scene. Write "no studio, no equipment, no walls." Hands stay empty — every object is its own asset; a prop born inside a sheet can never be dropped or thrown.

**Pick the most believable face, not the most beautiful.** Image models offer several versions per prompt. A "beautiful but fake" face shows its fakeness in video, when it is too late. Always check the eyes: even dark eyes need a catch-light; a face without one is dead and no video model can act with it.

**The base never runs through a model twice.** Every state change — a scar, dust, a hood up, blood — is made as a point edit and masked onto the original in an editor. Each full pass destroys texture and drifts colour; after two passes the face turns symmetrical, plastic and lifeless, and that dead texture later kills the acting.

**Behaviour profile.** One paragraph per hero, written before shooting, pasted into every prompt: how they stand, what their hands do, nervous habits, how the eyes behave, how exactly they break under pressure. A behaviour that is physically impossible in a scene is *transferred*, not deleted — a pacer sat on a sofa keeps the same energy in swaying and finger-tapping.

**Hold the face, change everything else.** A new universe, a new costume, a new state is a new look, not a new person. The base pixels are never touched.

## Voice is not an asset — it is a written condition

Generated voices drift between clips unless pinned. Decide once, store in the bible, paste verbatim into every generation — never even a synonym changed, because changing the wording widens what the model samples from.

```
JACK — voice: low dry male baritone, worn and unhurried, slight rasp at the bottom,
minimal dynamic range; speaks under the level the room needs, close in, one short
phrase at a time with real gaps between them; radio discipline even off the radio.
No theatrical colour, no rising ends. American.
```

Accent as a category plus one or two phonetic markers, inside the line where it matters: "South London street accent — dropped h's, glottal t, -ing to -in'." Rare names transcribed phonetically: "Gan-del-FEE-nah." Stress-test the voice like the face. Where a scene needs one voice across shots generated weeks apart, generate the picture first and re-dub from a single voice reference in a dedicated pass — picture untouched.

## Locations

**Generate in three-quarter, never frontal.** A frontal room is flat wallpaper: no depth to read, and past its edges the model invents new surroundings every time. Three-quarter gives it volume and yields almost a full circle of angles from one plate.

**Leave an anchor** — a column, a lamp, a crooked chair — and tie all staging to it. "The hero at the lamp, facing the door" works; "the hero in the room" is a lottery.

**One light logic.** One source, one direction of shadows, never two suns. Name the source, position, quality and Kelvin in the descriptor.

**No people, no weapons in the plate.** Against the render look, use the language of real surfaces: rust, cracks, tape, fingerprints, oil stains, water marks.

**A location is a kit, not an image.** A dialogue location needs three-quarter, frontal, reverse, and a background plate for each speaker. A pass-through location needs one angle. Build the kit before shooting the scene.

**Reverse angles from a walkthrough.** Generate a video of the empty location with the camera slowly walking through; the model draws the other sides consistently with your plate. Screenshot the angle you need; improve texture and light in an image model. A full kit from one image.

**Put the hard things in the plate.** The exposure of the video follows the exposure of its first frame, not the adjectives. A night scene: bake the darkness into the plate — two to three stops down, crushed blacks, one cold rim — and crop the sky out (sky in frame always drifts to blue hour). An anamorphic look: generate the plate with the lens character written in, and never name it in the video prompt, even as a ban — naming a flare summons a flare.

```
Block for the END of a location IMAGE prompt:
STRONG anamorphic lens character: horizontal squeeze and compression, oval elliptical
bokeh, horizontally stretched highlights, cat-eye at the frame edges, subtle chromatic
aberration toward the edges. NO lens flares, NO light streaks, NO floating bokeh
circles. 2.39:1.
```

**A separate asset for a changed state.** The heroine opens a window; the next shot the model closes it, because the asset shows it closed and the model trusts the reference over the story. Make a second asset with the window open.

## Props

Anything that recurs, changes hands, or is body-integrated gets its own sheet. A sword that grows from a wrist kept rendering as held in the hand until it had a three-view prop sheet: exterior, interior attachment, detail where flesh meets blade. Detail on a sheet is a promise: if the model *sees* an open hatch it will *show* the open hatch. Make one sheet per configuration and upload only the one that exists in the scene.

## Look and colour are decided here, not in post

Write a visual bible before the first shot: the film split into **worlds**, each with one register. Inside a world the frame is 80–85% base field, 10–15% one or two accents, ~5% counter-note; the accent is not graded in, it is *found* — an object with a real source in frame (a green door, a sodium lamp, a monitor glow). Separate one hue by finish and age rather than shade: two bosses both in red and gold, one patina (dried oxblood, tarnished brass, one aged lamp), one polish (saturated crimson, mirror brass, many identical lamps).

Grades locked per timeline, written down:

```
PRESENT — palette: teal-green shadows, sodium amber practicals · exposure: 2–3 stops
down, crushed blacks, no clean whites · texture: fine 35mm grain · camera: locked off
or slow mechanical push, physically travels, never zooms
PAST — palette: honey-and-sand, creamy gold sun · exposure: 1.5 stops down, low
contrast, milky lifted blacks, gentle halation · texture: 16mm grain · camera:
violently unsteady handheld, rolling horizon, focus hunted by hand
```

## The stress test

**It is a video test.** A sheet that looks perfect proves nothing; what matters is whether the asset survives motion. Ten generations, as real prompts: the character runs, raps, talks on the phone, cries, laughs. Recognisable in ten out of ten. "That is how you find out a face is only stable while the hero is calm."

Test character and location **together** — never test a hero before their location is ready. Test them next to the assets they will share the frame with — a hero who holds up alone often breaks in a two-shot.

When it fails: fix the words first. If the same thing breaks again, rebuild the asset.

→ **HUMAN GATE 2: assets locked.**
