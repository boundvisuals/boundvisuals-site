# 16 — Format: VFX on real footage

## What changes

You already have the performance, the camera, the light. The model reads the footage frame by frame and swaps only what you name. This is Method F applied to footage you shot on a phone or a camera: world swaps, creatures, a head on fire, a wardrobe change, a background replaced.

## Two rules that decide everything

**Target 4K, not 1080p.** Faces, lip-sync and fine detail hold at 4K; at 1080p the same shot warps under motion — visible first in the mouth and the eyes, the two places a viewer looks first.

**Preserve-list first, change second.** Name everything that must *not* move — identity, expression, gestures, wardrobe, the exact camera motion and lens, the lighting — and then, separately, name the one thing that changes and the second it happens. A prompt that only describes the change is the most common way a VFX shot drifts from the source.

## The prompt

```
Photoreal. 16:9. 6s. Filmic look — natural grain, organic color, warm golden-hour
grade, soft contrast. PRESERVE source subject, face, expression, gestures, camera, car
and lighting; fire added as VFX. SFX only. Static locked-off ultra-wide, same framing
and slight barrel distortion as the source. The man keeps talking to camera and
gesturing with both hands, smile unbroken, completely unfazed. In the first beat
flames catch at the crown and race outward until his entire head of curls is ablaze —
fire wrapping the whole scalp, tongues sheeting up and back off the crown. A full
corona of flame haloes his head, flickering in the light breeze. Embers stream off in
a constant shower, glowing orange and dying in the air; heat-haze shimmer warps the
trees behind him.
```

Order: format → look → PRESERVE list → "X added as VFX" → audio → camera matched to source ("same framing and slight barrel distortion as the source") → performance continuity ("keeps talking, unfazed") → the change, with onset timing and full physics (embers, heat haze).

## One change per generation

"One sentence at a time." Stack effects across passes, not inside one prompt.

## Mixing with real footage in the edit

Remove or add elements, change wardrobe or backgrounds, build transitions, reframe, upscale — each its own pass. A stunt choreographed by performers and filmed on a phone is the best motion reference a fight can have (THE CULLY HILL BOYS used exactly one).
