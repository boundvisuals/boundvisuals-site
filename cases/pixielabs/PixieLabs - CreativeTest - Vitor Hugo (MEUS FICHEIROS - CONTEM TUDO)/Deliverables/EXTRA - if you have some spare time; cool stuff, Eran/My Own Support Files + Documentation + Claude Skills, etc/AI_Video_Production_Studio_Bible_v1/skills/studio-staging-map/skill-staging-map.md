---
name: studio-staging-map
description: Two-step method to give a video model exact multi-character DISPOSITION via a colour-coded outline schematic (staging map / blocking map / diagram), then bind it to real asset tags with a positive-form connector block. Use whenever the user attaches a frame and asks for a staging map, whenever characters jump seats or swap places between shot sizes, or on the words "staging", "blocking map", "diagram", "@staging_". Geometry only — the map must never bleed style, colour, wardrobe or location into the shot. Also covers GEO SPATIAL LAYOUT text maps and depth maps.
---

# Studio Staging Map

## Why this shape (three-layer anti-bleed)

1. **Image** — figures are thin muted-colour OUTLINES, no fills. Line-work reads as "plan"; flat colour reads as "aesthetic". The grid is faint and for the author.
2. **Text** — the connector is POSITIVE form only. "no flat illustration" still injects "flat". The connector never names the map's graphic style; graphic vocabulary lives only in the diagram-generation prompt, which never touches the video context.
3. **Structure** — attach the map LAST, after location and character references, so photo references win the style vote.

## Step 1 — diagram prompt (deliver when the user uploads a frame)

```
@[Image 1](image_1) — use the attached image ONLY as the compositional guide: copy its
exact framing, camera angle, crop, and the positions, poses and scale of every person —
but do NOT copy its photographic look: no photo textures, no realistic lighting, no
realistic faces, no colors from the image. Do NOT add anything that is not in the
attached image. Do NOT complete cropped bodies — if a body part is cut off by the frame
edge, cut it off in the drawing. The OUTPUT is a flat schematic:
Flat minimalist technical LINE DRAWING, a staging plan for a film scene — an obviously
schematic, non-photographic drawing on a white background with a very faint, thin,
light-grey graph-paper grid. Figures are drawn as clean THIN OUTLINES in muted colors —
NO fills, NO solid color blocks, NO shading, NO texture, NO realism, NO text, NO
letters, NO labels anywhere.
Front view matching the attached image's framing exactly: [N] outline figures.
[Per figure: POSITION IN FRAME — a MUTED-[COLOR] outline figure, what is visible (full
body / head and shoulders / torso), pose exactly as in the image, facing direction,
any signature prop as a simple outlined shape and where it sits relative to the body.]
[Anchoring furniture/architecture as simple thin-outline shapes and where — or "no
furniture, open background."]
Nothing else — no ground line, no extra props, no extra figures. Flat 2D line drawing,
minimal detail, only who is where. --ar [source aspect] --no photorealism, photo
texture, realistic lighting, realistic faces, shading, solid color fills, text,
letters, labels
```

Deliver with it: the `@staging_[PROJECT]_[scene]_[version]` tag to assign to the result; the `@loc_[PROJECT]_[name]_[scene]_[version]` tag for the source; a one-line colour key ("BLUE = the captive soldier, centre-foreground").

Checks before delivering: cropped bodies described as cropped and forbidden from completion; head angle and gaze spelled out; props pinned to anatomy with a positive AND a contrast ("across the THROAT, under the chin — not the chest"); nothing added that isn't in the frame. Palette: muted blue, orange, yellow, purple, red, green — one per figure.

## Step 2 — connector block (deliver when asked; one paste)

```
@staging_[PROJECT]_[scene]_[version] — POSITION REFERENCE ONLY
Use this reference solely to read where each figure is placed, its pose, and its facing
direction inside @loc_[…]. Every visual quality of the shot — style, light, color
grade, faces, wardrobe, environment, props — comes exclusively from @loc_[…] and the
character references. The shot is a fully photoreal live-action frame.

LETTER LEGEND (letters exist only in this prompt; they do not appear on the reference)
@A = the BLUE figure on the staging reference = [character tag] → [spot, pose, facing].
@B = the ORANGE figure on the staging reference = [character tag] → [position].

RENDER RULE: place the real characters (from their own references) into the real
location @loc_[…] at the positions this reference defines, and take nothing else from it.

LOCKS: All style, light, and texture come exclusively from @loc_[…] and the character
references; @staging_[…] defines positions only. The colors on the staging reference
identify WHO IS WHO on that reference only — wardrobe and grading come from the
character and location references. Everyone stays in their staging-locked position
until their scripted action.
```

## Rules

- Letters in prompt-space, colours in image-space. Never letters on the drawing.
- Front view from the camera's side, never top-down — video models think in frames.
- Pose and crop are geometry: draw unusual poses exactly; draw cropped bodies cropped.
- Edit by colour, never by name; regenerate from the ORIGINAL frame, never the previous drawing.
- Version every retake; reference only the active version per shot.
- Never trade signal for stealth: reduce style mass (outlines, muted, faint grid), never contrast.
- Extensions: dashed coloured paths for trajectories (start, path, end, trigger beat); arrows declared camera-path-only; a dashed cross for a character move with its trigger beat.

## Text-only alternative: GEO SPATIAL LAYOUT

When no map is needed, deliver the scene's text map instead — landmarks, frame-left/right, camera side, the line never crossed, back-light direction — written once, pasted into every shot unchanged. No heroes, no action.

## Depth map

For spaces that rearrange themselves: a black-and-white depth image (light near, dark far) attached as the depth skeleton. Same attachment order: last.

## QA on the diagram → thin outlines only; no text; crops respected; props at correct anatomy; poses match; framing matches.
## QA on the video → fully photoreal; no white/grid artifacts; no map colours in wardrobe; no letters; everyone in position until their action. Fix at the layer that fed the failure and bump the version.
