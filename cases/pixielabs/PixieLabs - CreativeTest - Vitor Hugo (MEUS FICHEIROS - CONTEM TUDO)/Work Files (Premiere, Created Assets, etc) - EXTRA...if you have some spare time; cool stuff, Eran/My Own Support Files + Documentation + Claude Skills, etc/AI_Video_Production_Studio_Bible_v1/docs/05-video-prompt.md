# 05 — Writing the video prompt

Every prompt is an island. The generator sees only the text in front of it. Positions, poses, wardrobe, props, optics, light — spelled out from scratch, every time. "Same as the previous shot" is an instruction to a model that has no "before".

## The skeleton — fixed blocks, fixed order

Two registers are in use across the studio material, and both work. The **long form** is for dialogue, multi-character and continuity-critical shots; it is what the features were built on. The **short form** is for stylised or single-action shots.

**Long form (15 blocks):**

```
SCENE CONTEXT        — 1–2 sentences: what happens, where, when, how long.
                       Header: "EXACT N CHARACTERS — NO DUPLICATES: A, B, C."
ACTIVE REFERENCES    — every @tag once, with its ROLE named and "100% matches the reference"
LOCATION MAP         — the geometry map (see 04) + eyelines
FIRST FRAME / BLOCKING — who is where in frame one, already mid-action
FORMAT MODE          — one continuous take / sequential CUTs / timed multishot; real-time
OPTICS               — shot size + FOV per segment, "no drift mid-segment"
CAMERA               — height, distance, movement, speed in km/h, operator character
ACTION TIMING        — beats in seconds, max ~3 sentences per beat
PERFORMANCE / ACTING — muscle-level, eye-work, inner line (see 06)
PHYSICS              — mass, contact, inertia, fluids, particles
LIGHTING             — one source, direction, Kelvin, exposure
AUDIO                — voice locks verbatim + lines in quotes; SFX; "No music."
STYLE                — look in words: photoreal, grain, format. No director/equipment names
OUTPUT SETTINGS      — aspect, resolution, real-time vs slow-mo per segment
POSITIVE LOCKS       — every count and ban restated as what IS in frame; "= failed take"
```

Where style lives is the one point the sources disagree on. HELL GRIND and CULLY HILL paste a Style Prefix at the end; KÖK BÖRÜ at the start; the most recent Seedance skill has no prefix at all and distributes each style aspect into the block that governs it (light → LIGHTING, grain → STYLE suffix, skin → PERFORMANCE). This bible recommends the **distributed** placement — it is the later refinement and it stops a generic prefix contradicting the scene — with a short technical STYLE + OUTPUT SETTINGS suffix just before the locks. If you inherit a project with a prefix, keep it verbatim.

**Short form** (animation, single beats):

```
[refs as <<<image_1>>> / @tag] — character ref doubles as style ref
Beat name (0–3s): ...   Beat name (3–7s): ...   Beat name (7–10s): ...
Style: [look], [aspect], [fps]
```

## The iron rules

Every one was learned by generating the wrong thing first.

1. **Say what is there, not what you avoid.** "American" put a flag on a sleeve; "no flag" put it back. "Plain bare fabric" made it disappear. "No lens flare" summons a flare. Write the prohibition as the desired outcome inside the relevant block: not "does NOT fall on his back" but "falls on his stomach."
2. **Bind geometry to the frame, not the object.** "The near side facing camera", never "the left side of the gun."
3. **One reaction per beat.** React / glance away / react again is the model's default and kills the moment. State the reaction once, then movement.
4. **Countable events need proof.** One flash = one rocket, with the emptied tubes visible. Object counts frame by frame — a sandwich knocked from a hand becomes two.
5. **Physics beats sequences.** A man hit reads dead only if he falls as dead weight — head first, asymmetric shoulders, a knee folding inward, a glove dragging. A list of states reads as a robot.
6. **Vary size and angle every shot.** Left alone the model centres everything from the same three-quarter height forever.
7. **Present tense, short sentences, camera inside the action.** Up to three sentences per beat. The prompt can be 3,000 words; an overloaded *beat* is the enemy, not length.
8. **Speeds in km/h, atmosphere in percent and metres, giants in stacked humans.** "Wind at 15 km/h", "fog density 40%, visible at 15 metres", "as tall as a hundred men stacked."
9. **Never write age.** Role, clothes, action.
10. **Every tag appears exactly once, in ACTIVE REFERENCES.** A duplicated tag is the most common reason a generation refuses to launch. Never tag something that is not in the shot — the model will force it into frame.
11. **Reference roles named.** "@loc_cabin — controls environment, materials and mood only; reference framing not inherited." "@eduardo — studio sheet background and layout NOT inherited." Without the role the model copies composition instead of face, or face instead of palette.
12. **Keep a ban dictionary** of words the model punishes: "dark" → "low key"; "jolting" → "rapid motion"; "studio" (in a sheet) → "no equipment, no walls."

## Laws instead of requests

A rule becomes a law when it has a **name**, a **visible proof in the frame**, and a sentence stating what counts as broken. CULLY HILL ran ~150 named locks; ~80 end in "= failed take."

```
HEADCOUNT LOCK: exactly THREE riders on exactly THREE ostriches — three in the hollow,
three in the exchange, three exiting frame — never two, never four.
SPEECH COUNT LOCK: the ENTIRE take contains exactly ONE spoken line — three words at
~6.0s; after it his mouth stays CLOSED; Cal speaks ZERO words.
OFF-SCREEN LOCK: Oli is NEVER visible — not a limb, not a shoulder, not a shadow, not
a reflection.
HEIGHT RULER: Horace is about 10 CM SHORTER — his eye-line sits at Cal's MOUTH level.
EMOTION CLAMP (both sides): between joy and aggression; a rage-twisted face = failed
take; a soft beaming smile = failed take; deadpan = failed take.
CLEAN MOUTH LOCK: sand falls only from the outside of his clothing; every cough and
the scream release only clear air.
OUTCOME LOCK — order fixed: the storm reaches the man BEFORE the man reaches the case.
```

Every named lock is a failure that happened once. Add them as you meet them.

## Dialogue and audio

A line is always built the same way: **voice (verbatim lock) → the line in quotes → the physical action → the facial reaction.** Lines live only in AUDIO/DIALOGUE — not one word of speech inside ACTION. Hard block: everyone speaks ONLY the line in quotes; whoever has no line stays completely silent; a "half-laugh" written in the action is a facial expression with no sound. Give lines timecodes: `RUDY (off-screen) 1.0s–3.6s / SAM 3.8s–5.3s / BOB 5.8s–10.8s`. "Sam cuts in over the tail of Rudy's line." Write the mix: voices clean and close, ambience under, ducking on speech. One clip, one speaker, one short line — longer exchanges are separate clips. Leave one second of silence after every line: a clean tail for the editor and nothing for the model to fill with invented sound. **"SFX only. No music."** in every prompt — music belongs to post.

## Lighting

One named source, one direction, one colour temperature, an exposure relation. "Single practical: the hanging lantern, warm 3200K, hard small-source key from above, deep soft shadows. Eduardo half-lit — lantern side warm, camera side falling into shadow. CUT 4: hard 5600K sun through the doorway, 3 stops over the cabin exposure." Light as a physical event — "firelight swells slowly with the flame shape, shadows rolling off gradually; no high-frequency strobing" — and anything that must not double ruled out as its absence: "no unmotivated source; flare appears only when the sun is actually in frame."

## Physics

Weight, contact, inertia, fluids, particles, as behaviour: "Every sheet keeps its exact shape and markings while it moves; objects on the desk hold stable identity frame to frame and move only when his hands move them." "Each step lands heel-to-toe with weight transfer, soles gripping the rug, no sliding, no floating." "Hands never fuse, never sink into fabric — five separate visible fingers." Rigid bodies stay rigid: "the wipers are rigid mechanical arms with a fixed pivot, no bending, no morphing." Relative speeds make outcomes inevitable: man 13 km/h, riders 60, storm 80.

## The workflow loop

The director talks in direction; a skill translates into model language; nobody hand-writes 800 words.

1. Ask in plain language: "write a prompt for scene 1, part 1. @eduardo is searching a cabin @loc_cabin piled with junk, finds a MAP @map_prop, the door opens and @eduardo_crew says an island has been sighted."
2. The skill returns the full skeleton.
3. Generate a batch of four. Diagnose what landed and what didn't.
4. Fix in plain language, numbered: "1) replace the stuff on the table with scattered papers, 2) he smiles when he finds the map, 3) when the door opens he slams the map down, 4) behind the door it's daytime."
5. The skill regenerates with fixes integrated. **One line changes per iteration; everything else stays word for word.** Rewrite fully and you lose the parts that worked.
6. Everything into the log: version, what changed, verdict.
7. **The 10–15 rule.** If a shot has not come together in 10–15 iterations (up to 20 for complex action), the problem is not the wording. Simplify the shot: split it, drop an action, change the angle, get the physics another way. Every failing shot that was saved was saved by changing the shot, never by rewording it.
8. When a prompt accumulates contradictions after many rounds, compress: "Study the scene context, identify what is contradictory or redundant, and compress it into the most precise version that captures all essential direction."
9. **Screenshot → describe → reuse.** A frame that nailed the look is a better description than any prompt. Have the model describe it in cinematography terms and use that.

## Two prompts, two chats

Keep image prompts and video prompts in separate conversations. The rules of one job poison the other: the image chat needs flat light and anti-CG wording; the video chat needs FOV in degrees and motivated light.

## Complex action never sits in the middle

The door would not break: the hero shuffled beside it and froze. Now the action *opens* the prompt — "he is ALREADY mid-swing, the door ALREADY cracking" — and the approach is a separate shot.

## Crowds, thresholds, giants

A crowd is one asset with a range of heights and clothes, plus one or two lead extras with their own assets for close-ups. Over fifteen people a crowd collapses into three to five, so a packed room is "bodies pressed against the stage edge with arms in the foreground", never a number. Transitions between two spaces hold on a threshold: both location assets in one prompt, a doorway with a light contrast across it — the contrast explains the palette change and forgives small geometry errors. Giants carry a scale law in every shot they appear in (see 04).

## The music scene

A video model will not perform your song. The track is written and recorded first — full vocal, final mix — cut into ~12-second blocks on the breaths, never mid-word. Each block becomes a video file with a black picture and the audio. The generation's own audio is switched off — the vocal still drives the lip-sync, but the clip returns silent, so nothing trips a copyright check. In the prompt: "The audio of this file IS the live performance. HORACE SPITS THIS VERSE: his mouth carves EVERY syllable exactly as it lands; mouth rests ONLY in the file's own breath-gaps." Plus the lyrics ("the FILE is the truth at the edges"), a frame-accurate LIP-SYNC LOCK, and MOUTH OWNERSHIP ("other mouths are alive — laughter, whoops — but NEVER imitate or mouth the lyric"). Blocks butt together in the edit on the breaths.
