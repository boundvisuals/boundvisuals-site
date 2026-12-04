# ACADEMY — "Add AI VFX to Real Footage" (video-to-video = our Method F)
Core: the model "reads your real footage frame by frame and swaps only what you tell it to, keeping the original motion, lighting, and performance intact."
**Target 4K, not 1080p.** "Faces, lip-sync, and fine detail hold together at 4K; the same shot rendered at 1080p starts to warp under motion — visible first in the mouth and the eyes, the two places a viewer looks first."

## THE V2V PROMPT RULE
"Name everything that must NOT move — identity, expression, wardrobe, the exact camera motion and lens — and then, SEPARATELY, name the one thing that changes and the second it happens."
"A prompt that only describes the change and leaves the rest implicit is the most common way a VFX shot drifts from the source footage."

## Real prompt — "Set your head on fire"
Photoreal. 16:9. 6s. Filmic look — natural grain, organic color, warm golden-hour grade, soft contrast. Preserve source subject, face, expression, gestures, camera, car and lighting; fire added as VFX. SFX only. Static locked-off ultra-wide, same framing and slight barrel distortion as the source. The man keeps talking to camera and gesturing with both hands, smile unbroken, completely unfazed. In the first beat flames catch at the crown and race outward until his entire head of curls is ablaze — fire wrapping the whole scalp, every curl alight, tongues sheeting up and back off the crown and licking from the sides and back of his head. A full corona of flame haloes his head, flickering and trailing in the light breeze. Embers stream off in a constant shower, glowing orange and dying in the air above him; heat-haze shimmer warps the trees behind him.
Structure: format tags → look → PRESERVE list → "X added as VFX" → audio → camera match to source ("same framing and slight barrel distortion as the source") → performance continuity ("keeps talking, smile unbroken, completely unfazed") → the change, with onset timing ("In the first beat") and full physics (embers, heat-haze).
Two doors: Claude skill writes the prompt, or a Premiere Pro plugin. Same model either way.
Use cases: world swaps, creatures, handheld showcase shots — "one sentence at a time" (one change per generation).
