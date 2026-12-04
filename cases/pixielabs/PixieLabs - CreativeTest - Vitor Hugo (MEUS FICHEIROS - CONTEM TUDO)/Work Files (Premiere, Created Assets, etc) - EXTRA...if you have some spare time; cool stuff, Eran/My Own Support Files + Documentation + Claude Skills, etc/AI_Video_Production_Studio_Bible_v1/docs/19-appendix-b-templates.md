# Appendix B — Templates and style prefixes

## B.1 Descriptor block (character)

```
@char_PR_NAME_v1 — [role], [build], [hair: cut, colour, length], [distinguishing
features], wearing [outer: colour, material, cut, condition] over [inner], [footwear,
accessories]. [state, if not default]. 100% matches the reference.
```
No age. Same words every time. New state = new tag.

## B.2 Voice lock

```
NAME — voice: [register], [timbre], [tempo]; [accent as category + 1–2 phonetic markers];
[manner]; [what it never does]. [nationality/language].
```

## B.3 Behaviour profile

```
NAME — stands [how]; hands [what they do at rest / under stress]; nervous habit [x];
eyes [rate of blink, where they go first]; breaks under pressure by [visible tell].
Impossible behaviours transfer, never delete.
```

## B.4 Location descriptor + light logic

```
@loc_PR_NAME_s3_v1 — [space and type], [time of day], [background elements and their
positions relative to the anchor], [ANCHOR: the fixed object], [light: source, position,
quality, Kelvin], [floor and surfaces in real-surface language], [atmosphere and its
behaviour]. Controls surfaces, materials, light and atmosphere only; framing not
inherited.
```

## B.5 GEO SPATIAL LAYOUT

```
GEO SPATIAL LAYOUT (locked across every shot — pure spatial map):
— [ANCHOR] = [what and where]
— [Landmark 2]: [frame-LEFT / frame-RIGHT / deep background] relative to the anchor
— CAMERA SIDE: [which wall/side]; the 180° line runs through [x] and is never crossed
— LIGHT: [source] comes from [direction relative to camera]
```

## B.6 Video prompt skeleton — long form

See 05. Blocks in order: SCENE CONTEXT · ACTIVE REFERENCES · LOCATION MAP · FIRST FRAME / BLOCKING · FORMAT MODE · OPTICS · CAMERA · ACTION TIMING · PERFORMANCE · PHYSICS · LIGHTING · AUDIO · STYLE · OUTPUT SETTINGS · POSITIVE LOCKS.

## B.7 Video prompt skeleton — short form (stylised / single beat)

```
<<<image_1>>> is the character reference AND visual style reference — [look]. The entire
video must match this exact aesthetic.
[Beat name] (0–3s): …
[Beat name] (3–7s): …
[Beat name] (7–10s): …
Style: [medium mechanics], [environment], [physics register], [aspect], [fps].
```

## B.8 Style prefixes in use (paste verbatim if you adopt one)

**Photoreal feature (HELL GRIND / CULLY HILL, pasted at the end):**
```
Style: 8K IMAX. Photorealistic — no 3D render, no game engine, no game-cutscene
aesthetic. Cinematography: floating immersive camera that lives with the actors; natural
motivated light; painterly composed frames, strong silhouettes against the light.
Lighting: Natural light only — contre-jour backlight, camera on shadow side, atmospheric
haze throughout. Key light from sky and windows only. Color: 60:30:10 — dominant /
secondary / accent. Camera: Physical cine lens. 180° shutter motion blur. Skin:
Pore-level realism — vellus hair, asymmetric moles, capillary flush, pore-shadow matching
on-set light. Acting: Hollywood — micro-pauses before reactions, precise eye-line, wet
living eyes with catch-lights, visible breath and chest rise. Physics: Gravity and
inertia respected — mass has real weight, correct contact shadows. No floating props.
Composition: Rule of thirds + golden ratio. Every person moving from frame one.
Continuity: Characters, props, environment identical across every cut. No identity
drift. Technical: 24fps smooth motion. 8K detail. No jitter. Audio: Environmental SFX
only. No music. No subtitles.
Closing tags: Photoreal. NON-IP. [AR]. [duration]s. SFX only. NO CGI. Cinematic.
```

**Period noir (RED FLAG — note it uses equipment names; both approaches exist):**
```
Style: 1990s Hong Kong neon noir, shot the way films were shot in the '90s. Arriflex 35
III, Zeiss Super Speed primes, spherical 1.85:1. Fuji Eterna 500T processed cool —
coarse organic grain, halation on practical lights, shallow focus. Low-light night,
crushed and moody.
```
Colour law in positive form: "The dominant color must be cold teal-green. Yellow exists only inside the lamp bulb and a palm-sized halo beneath it. If the frame turns yellow, the frame is wrong."

**Hand-painted animation (KÖK BÖRÜ, pasted at the start):** see 15.

**Distributed style (the Seedance skill's recommendation):** no prefix; light → LIGHTING, grade → COLOR GRADE, skin/acting → PERFORMANCE, format/grain → STYLE + OUTPUT SETTINGS suffix.

## B.9 Location image prompt tail (anamorphic)

```
STRONG anamorphic lens character: horizontal squeeze and compression, oval elliptical
bokeh, horizontally stretched highlights, cat-eye at the frame edges, subtle chromatic
aberration toward the edges. NO lens flares, NO light streaks, NO floating bokeh
circles. 2.39:1.
```
Dose with subtle / gentle / moderate / strong / maximum. Never in a video prompt.

## B.10 Lip-sync add-ons (music scene)

```
@[Video 1](video_1) — THE TRACK THEY ARE PERFORMING (this file carries the 12-second
block of [NAME]'S VERSE). The audio of this file IS the live performance. [NAME] SPITS
THIS VERSE: his mouth carves EVERY syllable of the Video 1 vocal exactly as it lands —
rap is near-continuous, so his mouth rests ONLY in the file's own breath-gaps. (The
file's own picture is black filler — the image never comes from Video 1, only the
TRACK does.)
LYRICS OF THIS BLOCK (as heard in Video 1 — the FILE is the truth: if the block starts
or ends mid-line, the mouth follows the FILE, not this text): "…"
LIP-SYNC LOCK (HARD) — [NAME]'s mouth belongs to the Video 1 vocal and to NOTHING else.
FRAME-ACCURATE: every syllable shaped exactly as it sounds; no lag, no drift, no idle
mouth — if the mouth misses the timing of a bar, the take is wrong.
MOUTH OWNERSHIP — every audible word belongs to [NAME]. The other mouths are ALIVE —
laughter, whoops, silent 'heeey's — but they NEVER imitate, echo or mouth the lyric.
```

## B.11 Generation log

| Shot | Method | Source still | Seed | Model | Bible v | Prompt v | Changed | Verdict |
|---|---|---|---|---|---|---|---|---|

## B.12 Claude instructions worth pasting

- "Optimise your work with the shotlist. Update only what changed."
- "This prompt is getting too long. Study the scene context, identify what is contradictory or redundant, and compress it into the most precise version that captures all essential direction."
- "Describe this frame in cinematography terms for a video prompt." (screenshot → words)
- "Build a front-view staging diagram from this frame." (studio-staging-map)
