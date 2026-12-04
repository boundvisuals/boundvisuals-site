# Appendix C — Schemas and skills

## C.1 Data schemas

Three JSON Schemas ship with this bible in `/schemas`. You don't need to run anything to use them — read them as fill-in checklists. If a field is `required`, don't move forward without it.

- **bible.schema.json** — project code, format and period lock, worlds (one visual register each, with style prefix and accent objects), characters (descriptor, state, voice lock, behaviour profile, sheets incl. headless body and two portraits, trained identity, stress-tested flag), locations (descriptor, state, light logic with Kelvin, anchor, kit, what was baked in, GEO layout), props with configurations, staging maps with colour keys, world state, ban dictionary.
- **scene.schema.json** — stress test (five elements + weakest + fixes), event, physical action, scene direction, per-character channel/motive/goal/obstacle/tactic and plus/minus, essential axis, GEO layout, camera side and 180° line, master still, continuity in/out, standout shot, shots.
- **shot.schema.json** — the four-group card (material · direction · camera · edit), geometry (eyelines, staging map, depth map, first frame), named locks with proof and failed-take sentence, method, chain/last-frame refs, status, and a versioned log.

## C.2 Skills

Five skills ship in `/skills`, one folder each with a `SKILL.md`. They are the studio's five (prompt writer, acting task, blocking map, scene engine, shotlist director) rewritten to this bible's vocabulary and made generator-agnostic. Load them into a Claude Project, Claude Code, or any agent that reads skill files.

| Skill | Use it when |
|---|---|
| `studio-scene-engine` | before any asset or prompt — stress test, director's read, shotlist cards |
| `studio-acting-task` | any performance direction; a face reads dead or over-acted |
| `studio-staging-map` | multi-character disposition; characters swap places; GEO layouts; depth maps |
| `studio-video-prompt` | one shot → one prompt; applying a fix list |
| `studio-shotlist-director` | a whole script → an editable HTML shotlist of prompts |

Order of use on a scene: scene-engine → (staging-map if 2+ characters) → acting-task → video-prompt, or shotlist-director for the whole script at once.

## C.3 The originals

The five source skills (`tig-acting-task`, `tig-blocking-map`, `higgsfield-seedance-prompt`, `seedance-shotlist-director`, `seedance-prompt-structure`) and the studio briefs they came from are kept unmodified in `/source` for reference. Rights to the Tigran Mutafyan methods remain with the author; they are used here as tools, as the studio itself does.
