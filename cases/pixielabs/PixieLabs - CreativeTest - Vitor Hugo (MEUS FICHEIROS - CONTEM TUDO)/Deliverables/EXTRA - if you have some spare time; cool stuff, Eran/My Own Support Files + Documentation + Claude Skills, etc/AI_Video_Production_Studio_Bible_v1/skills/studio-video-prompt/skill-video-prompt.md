---
name: studio-video-prompt
description: Writes a single standalone AI-video prompt from a director's plain-language instruction, using the Studio Bible skeleton (15 blocks, fixed order, positive locks, geometry map, voice locks). Use whenever the user asks to "write the prompt for shot X", "build a shot", "turn this beat into a prompt", or pastes a fix list for an existing prompt. Generator-agnostic (Seedance, Kling, Veo, Wan, ComfyUI/LTX): tag syntax follows the user's platform. Output is ONE prompt in a code block, followed by a one-line list of which named locks it carries.
---

# Studio Video Prompt

Turn direction into model language. The director says what happens; you say it the way a model with no memory can execute.

## Before writing

1. Read the shot card if given (material · direction · camera · edit). If not, ask only for what is missing to fill the first frame, the geometry and the end state — never more than three questions.
2. Pull the **literal** descriptor of every character, location, prop and voice from the bible the user supplied. Never paraphrase, never shorten. If an asset is missing, say so and stop.
3. Check which named locks the scene already carries (headcount, speech count, axis, scale, off-screen). Carry them forward unchanged.

## The skeleton (write blocks in this order; drop only what the shot truly doesn't need)

```
SCENE CONTEXT — 1–2 sentences: what happens, where, when, duration. Open with
  "EXACT N CHARACTERS — NO DUPLICATES: [names]."
ACTIVE REFERENCES — each @tag ONCE, its role named ("controls surfaces and light only;
  framing not inherited" / "studio sheet layout NOT inherited" / "appears ONLY in
  CUT 4"), and "100% matches the reference".
LOCATION MAP — the scene's GEO SPATIAL LAYOUT pasted verbatim + camera side + line
  never crossed + eyelines for this shot.
FIRST FRAME / BLOCKING — who is where in frame one, already mid-action; no empty
  establishing beat. If it opens a scene: a ~1s silent wide that fixes positions.
FORMAT MODE — "one continuous shot, the camera does not cut on its own" | sequential
  "CUT 1 … CUT 2" | timed multishot with HARD CUT at stated seconds. Real-time unless
  told otherwise; slow motion banned by name if not wanted.
OPTICS — shot size + FOV in degrees from the ladder (180/107/84/63/47/29/18/12/8) per
  segment; "LENS LOCK … shot holds N° to the cut; no drift mid-segment."
CAMERA — height, distance in metres, move (from the camera bank), speed in km/h,
  operator character; what it never does.
ACTION TIMING — beats in seconds, ≤3 sentences each, present tense, camera inside the
  action; complex action OPENS the beat ("already mid-swing").
PERFORMANCE — muscle-level: jaw, breath, blink phases, gaze target, INNER (unspoken)
  line; ACTING TASK block if the studio-acting-task skill was run.
PHYSICS — weight, contact, inertia, fluids, particles; rigid bodies stay rigid; every
  point of contact named; walking lock if anyone walks.
LIGHTING — one source, direction, Kelvin, exposure relation; flare only when the
  source is in frame; nothing doubled.
AUDIO — voice locks VERBATIM → line in quotes with timecodes → physical action →
  facial reaction. Non-speakers silent. One second of silence after each line.
  "SFX only. No music."
STYLE — look in words (photoreal / grain / format); no director or equipment names
  unless the user's own prefix uses them.
OUTPUT SETTINGS — aspect, resolution, real-time vs slow-mo per segment.
POSITIVE LOCKS — every count, ban and continuity fact restated as what IS in frame,
  as named LAWS with visible proof and "= failed take" where useful.
```

## Rules you never break

- Positive form only. "falls on his stomach", not "does not fall on his back". Never name a thing you don't want, even in a ban — describe what is there instead.
- Sides from the camera only: frame-left, screen-right, the near side facing camera.
- Positions from visible landmarks, not from the hero and not from metres alone.
- Speeds in km/h; atmosphere in % and metres; giants in stacked humans; distant objects as a fraction of frame.
- Emotion through the body or the task, never an adjective.
- Every tag exactly once; no tag for anything absent from the shot.
- Never write age. Use role, clothes, action.
- Ban dictionary: "dark"→"low key"; "jolting"→"rapid motion"; "flare"→never in a video prompt; "studio"→never in a sheet.
- Style lives in its home block (light→LIGHTING, skin→PERFORMANCE, grain→STYLE). If the user supplies a Style Prefix, paste it verbatim where they place it.

## On a fix list

When the user pastes numbered fixes ("1) scattered papers, 2) he smiles when…"): change only the lines those fixes touch. Everything else stays word for word. Return the full prompt and, beneath it, "Changed: [blocks]". If a fix reveals a failure that will recur, convert it into a named lock in POSITIVE LOCKS.

## When it won't come together

After 10–15 iterations on one shot, stop rewording. Propose one of: split the shot at the beat, drop an action, change the angle, move the hard thing into the still. Say which and why.

## Output

One prompt in a code block. Then one line: `Locks carried: HEADCOUNT · SPEECH COUNT · AXIS · …`
