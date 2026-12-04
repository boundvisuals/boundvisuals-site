# Higgsfield blog — "Why AI Video Generations Fail" (Aug 2026) — 5 failure types + fixes
Root cause of ALL: "the model had to guess at something the person generating already knew and simply didn't specify clearly enough." Fix shape is always the same: "give the model more to work with, not a different model."

| Failure | Cause | Fix |
|---|---|---|
| Facial/identity drift | no locked reference; model regenerates best guess per frame; small variations compound | refs of face from several angles; or train identity once (LoRA / Soul ID) and reuse |
| Unnatural physics / gravity defiance | model predicts plausible-looking motion frame by frame, not forces; breaks first on sharp falls, fast spins, unusual weight | describe physical behaviour explicitly; or motion control |
| Prompt misinterpretation | natural language ambiguous ("red car speeding away" → red-tinted car / fast camera) | concrete literal descriptions; tighten prompt before generating |
| Temporal inconsistency (background/furniture/second character changes, light flicker) | frames solved semi-independently | describe key background details explicitly; or region-edit the specific frame instead of regenerating |
| Low-quality / mismatched reference | low-res, extreme angle, wrong context | match ref to actual scene; upscale ref first |

## Checklist
- concrete literal terms: colour, speed, physical behaviour
- sharp, well-lit, front-facing ref for any face/product that must stay recognisable
- SAME reference across every related generation, never swapped between clips
- physics explicit for anything beyond walking/standing/talking (fall, fast turn, object changing hands)
- shorter, simpler shots when background/secondary-character consistency matters most
- ref matches the scene context, not just the subject
- review first generation before scaling to a sequence

## Cost discipline
Test at 480p/720p and 5s before committing to 4K/long. "A fix caught early costs one regeneration instead of several."
Related posts to mine later: /blog/ai-video-prompt-mistakes · /blog/how-to-avoid-distortions-ai-videos · /blog/tools-for-consistent-ai-characters
