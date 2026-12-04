# 14 — Format: Feature film (60+ minutes)

## What changes

HELL GRIND: 95 minutes, 15 people, under $500K, 14 days of generation after assets, 115,000 generations. THE CULLY HILL BOYS: 1h54, 137 scenes, 600 approved assets, 473,000 generations, real signed actors digitised into sheets. Both say the same thing: the formula came together near the end, and this document is the version they would use from day one.

## Structure

Classic acts apply unchanged. What the format adds is **production blocks**: split the film by act or by 20–25 minute chunks, each treated as a self-contained short — bible reviewed, keyframes approved, produced — before the next block. Never produce out of order without documenting the continuity state the out-of-order scene assumes.

Work organised by scene blocks in film order, each block in its own shotlist file; descriptors and the fixed look block per world as constants. Generated in batches per scene. 137 versioned prompt files; the log shows which shots fought back (v15, v10, v9).

## Team shape (scales down to one)

Director group + prompt engineers each owning a block of scenes. Two Claude chats — image and video — because the rules of each poison the other. Pairs: one generates, one reviews, roles rotate every 3–4 hours — you stop seeing your own slop. A **slop director** with sole sign-off. A shared canvas as the only source of truth: all references on it, continuity notes posted the moment a scene locks, no generation without checking it. Solo, all of these become *passes on separate days*.

## Bible

Mandatory: trained identities for the whole lead cast; per-world visual bible with one register each; a tone guide per production block (your own hand drifts over months); scheduled bible review at the end of each block, rereading everything, not just new entries. Supporting cast: simpler blocks, no trained identity, sheets only. A car interior is a prop and one of the most reusable things you will build.

## Legal

Real likenesses need signed likeness and voice rights before the first generation; the sheet is built from contract photography; the platform's compliance sees the release before the actor appears in a frame.

## Budget

~1000–1100 shots for 90 minutes at 5s average — a season's worth. Months, planned as months.

## What to cut first

Unique locations (redress instead). Supporting-cast detail. Never the tone review between blocks — it is what separates a coherent feature from shorts stitched together.

## Checklist before advancing a block

- [ ] Whole bible reread
- [ ] Block tone calibrated against the tone guide, not "feels right"
- [ ] Every recurring character on the latest identity version
- [ ] Entry continuity state written and checked against the previous block's exit
