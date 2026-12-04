# 07 — Generation methods

Never generate blind. Text-to-video is for exploring and for the feasibility test. For anything with more than one shot, the starting point is an approved still.

## The seven methods

**A — Last-frame chaining.** Extract the last frame of shot N as PNG (never JPEG — recompression accumulates), feed it as the first frame of shot N+1, with the action crossing the cut mid-move. Guarantees continuity at the join; does not give an angle change. Generational degradation is real: two to three links, then the material goes soft. Check the extracted frame before feeding it back — a deformed face compounds. Generate every clip with **eight extra frames at head and tail as handles**.

**B — Keyframe per shot (the default).** A master still per scene; every shot's still derived from the master, never independently; each still is its shot's first frame. Real angle cuts with stable identity and set. Continuity of hands, props and pose across the cut is built deliberately into the stills.

**C — Long take, cut in post.** One generation with the full action. Total coherence of identity, light and — decisively — voice. No angles. Use as the **feasibility test**: pick the worst-case scene, generate one take, ask "can this model do this scene?" If it fails here, no pipeline saves it.

**D — First + last frame.** Kills end-of-shot drift, where most generations degrade. The two stills must be plausibly connectable — same light, lens, character, moderate displacement — or the interpolation is implausible.

**E — Trained identity / identity reference.** LoRA, Soul ID, or equivalent, trained once from 20–40 images of the approved sheet with **constant wardrobe**. The only method that *solves* identity across new angles instead of copying it from one image. Pays for itself past ~30 shots per character. Solves the face, not wardrobe or set. Never swap versions mid-season — the face changes; regenerate everything or don't swap.

**F — Video-to-video / pose / depth / staging.** Motion inherited from real footage, a stunt reference shot on a phone, or a staging map. Exact timing and choreography; locked to what you filmed. The V2V prompt rule: **name everything that must not move — identity, expression, wardrobe, the exact camera motion and lens — and then, separately, the one thing that changes and the second it happens.** Target 4K; at 1080p the mouth and eyes warp first. One change per generation.

**G — Correction in post.** Not an alternative — the final layer over all of them. Region-edit a frame instead of regenerating the clip. Face restore. Retime. Re-dub. Unifying grade.

## Decision table

| Need | Method |
|---|---|
| Longer than the model allows | A, max 2–3 links, or split into shots on a threshold |
| Scene with angle cuts | B |
| Same voice across a dialogue | C, or B + re-dub in post |
| Shot must end in an exact state | D |
| One character across dozens of shots | E + B |
| Fight, dance, precise timing | F (reference footage or staging map) + frame chaining for the money move as one continuous take |
| VFX on footage you shot | F, preserve-list first |
| Testing whether the model can do it | text-to-video, one long take |
| Unifying what's already generated | G |

## The fight

A fight cannot be edited into smoothness. Independent clips re-guess pose and tempo and pauses creep into every cut. Two fixes: frame-chaining with the action crossing the cut mid-move, and — for the money move — one continuous take with the whole combination written as a single timeline in seconds, real-time, slow motion **banned by name** (video models slow a fight down on their own). Choreography written like a fight coordinator's notes: every move named and *vectored* — "she rolls him over herself with her foot; he lands face toward her, head toward the window." Stick-figure staging maps for hands and legs at each keyframe. When full-body continuity is too expensive, cut into the body — inserts of hands, waist, feet; a close-up of feet is far harder to break than a wide of two bodies. Style is characterisation: her movements soft, circular, redirects; his straight, heavy, late.

## Walking is the hardest stunt

"Heel lands first, strict left-right alternation, one foot always on the ground." Two side by side: "shoulder to shoulder, on one depth line, both heads the same size." Rising from a stairwell: "lifted into frame one invisible step at a time, over two to three seconds," the opening a named mandatory object. Camera speed matched across cuts: "camera speed of shot 9 equals shot 10, exactly."

## Cost discipline

Test at 480p/720p and 5 seconds before committing to 4K and full length. Generate in batches of four to see the variance. Review the first generation before scaling to the sequence — a fix caught early costs one regeneration instead of several.

## Seeds

Fix the seed when iterating on the same shot to isolate the effect of a wording change. Log every seed regardless — without it you cannot reproduce a result you liked. Do not expect a seed to hold identity across different framings.
