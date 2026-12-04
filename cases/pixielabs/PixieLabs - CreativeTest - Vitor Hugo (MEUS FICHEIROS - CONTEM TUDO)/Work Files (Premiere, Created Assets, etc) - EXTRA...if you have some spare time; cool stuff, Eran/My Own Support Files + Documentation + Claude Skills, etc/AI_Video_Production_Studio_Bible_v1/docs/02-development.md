# 02 — Development: writing for a model with no memory

On an AI film a weak scene costs real money — you find out it doesn't work only after you've generated it. So every scene is broken down *before* a single generation.

## The script stress test

Before anything is generated, run every scene through five elements and give each a verdict:

- **Goal** — what does someone want, concretely, in this scene?
- **Obstacle** — what stops them?
- **Tactic** — what do they *do* about it, and does the tactic change?
- **Reversal** — where does the scene turn?
- **Value shift** — what is different at the end from the start?

Name the single weakest element and propose fixes from minimal ("cut the last line") to a clean rewrite. A scene that fails three of five is not ready to cost money.

## The director's read

Stress test produces the **director's read** for each scene, and the prompts are written *from* the read. Camera language, grade and sound follow it; they never lead it.

For each scene:

1. **The event.** One shared thing every character in the scene lives through — including silent or unconscious ones. Read the ending first: the last line or beat is the key you read the whole scene backward through. Watch for the double-meaning last line, said about one thing, meant about another. If a character stands outside the event you named, the event is named wrong.
2. **The physical action.** The surface activity — routine rounds, packing a suitcase, opening a bill — is the terrain. Each character pursues the event *through* it, via their own visible physical channel. The invisible must have a channel the camera can read.
3. **Per character — motive, goal, obstacle, tactic.** Same direction, different fuel. Personal, ordinary, playable. Never the theme.
4. **The one physical action that carries the scene.** In THE TRIGGER's diner: a man opens a folder exactly the way anyone opens a restaurant bill, reads the line that names a man, and does nothing. "The nothing is the character."

## The shotlist card

Turn the script into a shotlist where every shot has a card with four groups. From the card the prompt is written almost mechanically, and the holes show before you spend a generation: a shot with no goal, a character with no task, a scene with no asset.

**Material** — location + INT/EXT and the asset that covers it; time of day (which is an asset-variant choice); everyone in frame with tags and state variants; props and vehicles with tags; the action in 1–3 sentences; the lines verbatim; running time in seconds; complexity (simple / medium / complex). Scene number + shot letter — `50B`, `50C` — stays on the card, in the log, and on the prompt file.

**Direction** — the goal of the shot in one line; the task as a verb (interrogate, expose, shame); the dramaturgy (what changed start→end); blocking relative to camera; the acting — what face and body do, what the character hides.

**Camera** — shot size, movement, FOV, angle.

**Edit** — cut type, pace, and how this shot hooks into the next.

## Rules of the format

- Every level is a document, not prose in your head. Series → season → episode → scene → shot → prompt.
- Production constraints enter at the writing stage: every new character costs a sheet and maybe a trained identity; every location costs a plate kit. Write with the budget in front of you.
- **Storyboard before you commit.** "Only on the storyboard does it become clear how good a scene really is, as opposed to how good it was in our heads."
- **Design the standout scene and build the edit toward it.** Three "impossible shots" in one location, distributed across the cut, carry more than thirty ordinary ones.
- The year is a rule, not decoration. If the film is set in 2011, that goes into every plate and every prompt — one extra holding a phone and the shot is gone.
- Never write a character's age in a prompt. Content filters tighten the moment they read a minor; give role, clothes, action instead.

→ **HUMAN GATE 1: script approved.**
