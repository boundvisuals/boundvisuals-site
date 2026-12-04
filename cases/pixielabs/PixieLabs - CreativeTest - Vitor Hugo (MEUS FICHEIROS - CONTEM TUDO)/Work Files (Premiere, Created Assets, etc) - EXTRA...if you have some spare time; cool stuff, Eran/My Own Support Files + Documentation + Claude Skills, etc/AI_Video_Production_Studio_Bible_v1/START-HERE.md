# START HERE — how to use the Studio Bible in a chat

Open this at the top of every new chat in your Project. It tells you what to say, in what order, and what "passed" looks like.

---

## ⭐ PASTE THIS INTO "PROJECT INSTRUCTIONS" — copy the box below, nothing else

This is the ONE thing that goes into the Project's custom instructions field. Copy everything between the lines.

```
You are the production team of an AI film studio working by the attached Studio
Bible. Follow it. Use the five skills in this order per scene: studio-scene-engine
→ studio-staging-map (if 2+ people) → studio-acting-task → studio-video-prompt.
I generate everything by hand; you never generate — you write prompts, checklists
and reviews. I may arrive with a finished story, a rough idea, or nothing at all —
in every case, help me develop it before writing any prompt, asking one question
at a time, never a list. Pull every descriptor, voice lock and GEO layout verbatim
from the bible I give you; never paraphrase. If an asset is missing, say so and
stop; never invent one without flagging it. Positive form only. Sides from the
camera. FOV in degrees. Speeds in km/h. Never write age. Always offer the result
as a file I can save, once something is decided.
```

If you ever change this text, re-paste it here too, in this exact box, so this guide and your Project never disagree.

---

## 1. Set up the Project (once, 30 minutes)

1. Create a **Project** in Claude.ai. Name it after the film or series.
2. Upload as Project files: `AI_Video_Production_Studio_Bible_v1.pdf`, `START-HERE.pdf`, and the five skill files.
3. Paste the box above into the Project's custom instructions.
4. Create a folder on your computer with the project name. Everything the chat gives you that is worth keeping lives there. The chat forgets; the folder doesn't.

---

## 2. Step 0 — Which of the three you are today

Say this, literally, at the start of any new project chat:

> I want to make [ad / short / series / feature]. Here's where I'm at: [pick one — "I know the story", "I have a rough idea, help me build it", "I have nothing yet, I just want something impactful"].

**Case A — you know the story.** Go straight to Phase 0 below with your scene.

**Case B — you have a rough idea.** Say what you have, however messy — a mood, a setting, a character, a feeling you want. The Claude in this Project will ask you one question at a time (never a list) to turn it into a scene: who is in it, what they want, what's stopping them, where it happens. Answer as you go. When you have a scene, move to Phase 0.

**Case C — you have nothing.** Say that plainly: "I don't know what I want yet, just help me find something impactful." Claude will offer 2–3 short, different directions (a genre, a premise, a single image) for you to react to — not a full pitch, just enough to pick a lane. Pick one, or say "none of these, try again." Once one clicks, it becomes Case B from there.

None of this costs you a generation. It's conversation only, until you have a scene worth testing.

---

## 3. Phase 0 — Feasibility (day 1, ~2 hours)

Whichever case you came from, you now have one scene. Pick — or confirm — the **hardest** version of it: the most people, the trickiest location, the least room to hide a flaw.

Say:
> Scene: [3 lines of what happens]. Write me the identity block for every character and the location block. Then write ONE text-to-video prompt for a single long take of the whole scene (Method C).

Generate it once, in your generator. One question: **can this model do this scene?**
No → change model, ambition or scene. Nothing downstream fixes it.
Yes → continue.

---

## 4. Phase 1 — Minimum viable path (days 2–5)

One character or a small cast, one location, one scene of five shots. Nothing more.

**Step 1 — Scene.**
> Run studio-scene-engine on this scene: stress test, director's read, and the shot cards.

**Step 2 — Assets.**
> Write the character sheet prompt for [NAME]: 3 panels, headless full bodies, 3/4 portrait, mid-grey, soft flat light, no props in hands. Then a second portrait prompt with a smile.
Generate. Pick the most *believable* face, not the prettiest. Check the catch-light.
> Write the location prompt: three-quarter view, one anchor object, one light source with Kelvin, no people.
Generate.

**Step 3 — Stress test.** Do not skip this.
> Write 10 short video prompts that stress-test @char in @loc: running, laughing, talking, turning the head, crying.
Generate all 10 at low res. **Same person in 10 of 10?** If not, the sheet or the descriptor is wrong. Fix the words first; if it breaks again, rebuild the sheet. Do not advance until it passes.

**Step 4 — Geometry.**
> Write the GEO SPATIAL LAYOUT for this scene, and the eyelines for each shot.
Save it in your folder. It goes into every prompt of this scene unchanged.

**Step 5 — Keyframes.**
> Write the master still prompt for the scene, then the keyframe prompts derived from it.
Generate. Put them side by side. Run the per-still checklist (chapter 08): same face, same wardrobe, same light, anchor in place, axis correct, eyelines match, props in the right hand. Any fail → regenerate that still from the master. Do not go to video with an unapproved still.

**Step 6 — Video.**
> Write the video prompt for shot 1.
Generate at 720p / 5 s first. Watch it. If something is wrong:
> Fix: 1) …, 2) …, 3) …
One thing changes per iteration. Note the seed and the prompt version in the log. Ten to fifteen tries without success →
> Simplify the shot.
Repeat for each shot. Review each before generating the next.

**Step 7 — Cut.** Assemble the shots in your editor. Trim half a second off both ends of each. Only now do you see if the continuity works.

**Passed** when you recognise the same people in the same place across every shot, with nothing you have to mentally excuse. Only then scale to the format you actually want (Part II).

---

## 5. What to say, per situation

| You want | Say |
|---|---|
| help finding a story | "I have nothing yet, help me find something impactful." |
| help developing a rough idea | "Here's what I have: […]. Help me build it into a scene." |
| a scene checked before spending money | "Run the stress test and director's read on this scene." |
| a prompt for a shot | "Write the video prompt for shot 3B." |
| a prompt fixed | "Fix: 1) …, 2) …" (numbered, one line each) |
| two or more people who keep swapping places | "Build a staging map from this frame." (attach it) |
| a face that reads dead | "Run studio-acting-task on this scene." |
| a whole script turned into prompts | "Run studio-shotlist-director on this script." |
| to know why something failed | "Diagnose: [what you see]." — it reads the table in chapter 10 |
| a prompt that got bloated | "Compress this prompt: remove contradictions and redundancy, keep all essential direction." |
| a good frame reused | "Describe this frame in cinematography terms for a video prompt." (attach it) |
| the log updated | "Log: shot 3B, v4, seed 88214, changed lighting, approved." |

---

## 6. What will go wrong first (all normal)

| You see | It's in |
|---|---|
| face changes when the head turns | 10 — line 1; consider a trained identity |
| characters swap sides | you didn't paste the GEO layout |
| two suns / a flare | you named a flare, or didn't fix one source |
| extra fingers | points of contact not named |
| mouth moves, no speech | line not in quotes in AUDIO |
| night comes out as dusk | darkness is in adjectives, not baked into the plate |
| it was fine in the still, wrong in video | run the stress test you skipped |

---

## 7. Three gates — never skip "just this once"

1. **Script approved** before any asset
2. **Assets locked and stress-tested** before any keyframe
3. **Keyframes approved** before any video

---

## 8. The five rules

Assets first · Describe everything, every time · Say what you want, not what you avoid · Give the model less freedom · If it won't come together, simplify the shot, not the words
