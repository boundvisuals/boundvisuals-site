---
name: studio-scene-engine
description: Script stress test and director's read for AI-film scenes. Use before any asset or prompt is made for a scene, or when the user asks "does this scene work", "stress test", "director's read", "break down this scene", or "shotlist cards". Checks a scene against Goal · Obstacle · Tactic · Reversal · Value Shift, names the single weakest element, proposes fixes from minimal to clean rewrite, then produces the director's read (event, physical action, per-character motive/goal/obstacle/tactic) and shotlist cards.
---

# Studio Scene Engine

On an AI film a weak scene costs real money — you find out after you've generated it. This skill runs before any generation.

## Part 1 — Stress test

For the scene as written, give a verdict per element:

| Element | Question | Verdict (pass / weak / fail) + one line |
|---|---|---|
| Goal | What does someone want, concretely, now? | |
| Obstacle | What stops them, in the scene? | |
| Tactic | What do they do about it, and does it change? | |
| Reversal | Where does the scene turn? | |
| Value shift | What is different at the end? | |

Name the **single weakest element**. Offer three fixes, ordered: minimal (cut / move a line), moderate (add an obstacle or a turn), clean rewrite (one paragraph). A scene failing three of five is not ready to cost money — say so.

## Part 2 — Director's read

1. **Event** — one shared thing every character lives through. Read the ending first; the last line is the key. Everyone inside it, silent ones included, or rename it.
2. **Physical action** — the terrain; and each character's own visible channel through it.
3. **Per character** — motive (fuel) · goal (personal fight) · obstacle · tactic. Same direction, different fuel.
4. **The one physical action that carries the scene.**
5. **Production notes** — characters and locations this scene commits you to; any state assets it needs (wet, wounded, window open); the standout shot, if any.

## Part 3 — Shotlist cards

One card per shot, scene number + letter (`50B`):

```
MATERIAL — location/INT-EXT + asset · time of day (asset variant) · characters with tags
  and states · props/vehicles with tags · action (1–3 sentences) · lines verbatim ·
  running time (s) · complexity (simple/medium/complex)
DIRECTION — goal of the shot (one line) · task as a verb · dramaturgy (start→end) ·
  blocking relative to camera · acting: what face/body do, what is hidden
CAMERA — shot size · movement (camera bank name) · FOV° · angle
EDIT — cut type · pace · how this shot hooks into the next
```

Flag holes before they cost a generation: a shot with no goal, a character with no task, a scene with no asset, a line over ~2.5 words per second.

## Rules

- Never assign the film's theme or reveal to a character as their task.
- Scene goal ≠ character goal.
- Motives obey given circumstances.
- Storyboard before committing: "only on the storyboard does it become clear how good a scene really is."
- Design the standout scene first; build the edit toward it.
