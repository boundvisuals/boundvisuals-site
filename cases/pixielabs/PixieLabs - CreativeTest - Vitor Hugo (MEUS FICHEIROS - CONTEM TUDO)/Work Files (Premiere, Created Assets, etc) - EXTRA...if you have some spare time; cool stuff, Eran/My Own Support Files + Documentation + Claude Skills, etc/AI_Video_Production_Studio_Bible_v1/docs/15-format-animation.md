# 15 — Format: Animation and stylised work

## What changes

The bible's *conventions* change with the target look; the *method* doesn't. KÖK BÖRÜ (15 min, SIGGRAPH 2026, 12,000 generations for the trailer) and the Academy's "one story, eight styles" short are the reference cases.

## Hybrid pipeline

Assets begin as generations and are hand-edited and painted over. Character designs, props and painted textures define the look, performance and emotional intent; the model extends the foundation — in-betweening, environments, crowd and animal motion, iteration on light and atmosphere. "Keep brushstrokes loose to maintain painterly textures — the quality of those textures affects character performance later." Live-action performance can be captured and transferred onto animated characters via motion control to inherit timing, weight and emotion.

## The style block goes at the START and is enforced hard

Unlike photoreal work, a stylised look is fragile: the model defaults to smooth 3D. The style paragraph and a constraints paragraph open every prompt and repeat the mechanics of the medium:

```
Style: STOP-MOTION ANIMATION — stepped frame-by-frame, a HAND-PAINTED 2D moving oil
painting, NOT clay, NOT puppets, NOT 3D. True 12fps, ANIMATED ON TWOS: each pose held
two frames then snapping, never gliding. Constant painterly BOIL. NO smooth
interpolation, NO motion blur, NO morphing, NO liquid or melting surfaces — surfaces
stay solid, motion is the redrawing of strokes. Style from @[Image 1] — match its
rendering, texture, palette and mood exactly. Atmospheric motion (drifting snow,
breath-vapor, smoke, ember-glow flicker) moves SMOOTHLY; figures step on twos with
secondary action.
```

Note what this does that the photoreal register forbids: it names the medium's *mechanics* (on twos, boil, snapping) as physics, and separates what moves smoothly (atmosphere) from what steps (figures). Faces "readable, never black voids"; "neutral white balance, not a blue filter."

## Sheet conventions follow the look

A stylised prop sheet may say "studio setup, annotations and callouts, 3D concept art style, painterly textures" — the exact words banned in a photoreal sheet. Rule: the sheet is made in the vocabulary of its target, and the character reference doubles as the style reference ("match this exact 2D anime illustration aesthetic").

## Style change as story event

The Academy short jumps through eight styles (anime bedroom → cowboy chase → low-poly arena → claymation cyberpunk → manga → clay hell → wedding → live-action restaurant). The device that justifies it — a watch that teleports the hero — makes every style change a plot beat, not decoration. The one prop that survives every jump is re-anchored in each prompt: "match this exact watch design on the hero's left wrist throughout all frames."

## Continuity across style jumps

Use the **extend** operation: "Extend <<<video_1>>>. Continue exactly from the white flash of the last frame." The transition object (a flash, a cut to black) is the seam; the extension inherits the last frame; damage accumulates as a written ledger the final scene lists in full ("hair wrecked, jacket shoulder torn at the seam, one shoe missing, a smear of paint across one cheek, scorch marks along the lapel").

## Prompt register

Short form, timed beats as labelled paragraphs, intercutting written inline, `Style:` last:

```
Last-second press (11–13s): The bullet is one centimeter from his clay face — filling
the frame. Time feels completely frozen. His finger makes contact with the watch
crown. Pushes. The watch crown clicks.
Teleportation out (13–15s): Instant detonation — electric blue energy explodes
outward. The bullet stops dead in the air one centimeter from where his face was...
Style: 3D claymation cinematic — soft clay texture on all surfaces, neon magenta/cyan/
purple lighting, deep slow-motion physics throughout except the detonation, 2.35:1, 24fps.
```

## Post

Folder per shot with all iterations; final folder = the earliest style tests. Manual colour by an artist. "No music. Only SFX" in every prompt; music is post — a trailer may use licensed, the film an original score.
