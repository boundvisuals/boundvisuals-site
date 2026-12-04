# 10 — Anti-patterns and diagnosis

## Don't

| Don't | Why |
|---|---|
| Build a multi-shot scene from text-to-video | No anchor. Every shot is a different scene. |
| Rewrite or shorten a descriptor between shots | Every textual variation becomes visual variation. |
| Rely on a seed for character consistency | Seed controls noise, not identity. |
| Chain 4+ shots with last-frame chaining | Generational degradation makes it unusable. |
| Trust generated audio for multi-shot dialogue | Timbre drifts every clip. |
| Write "no X" and expect X to vanish | The word summons the thing. Describe what is there instead. |
| Put speech inside ACTION | The model adds its own uhms and phrases. Lines live only in AUDIO. |
| Describe the emotion | Caricature or dead face. Describe the body having it, or the task. |
| Write "nobody moves" | Freezes the frame. Stillness is held tension. |
| Give the whole room for a static dialogue | The model chooses where to put people. Give a corner and an anchor. |
| Attach a location photo without naming its role | Model copies the framing instead of the surfaces. |
| Tag a reference that isn't in the shot | Model forces it into frame. |
| Duplicate a tag at the end of a prompt | Most common reason a generation refuses to launch. |
| Generate a location frontal | Flat wallpaper; the model invents everything past the edges. |
| Put a rim light or lens character in a character sheet | It drags into every scene and stops reacting to real light. |
| Run the base sheet through a model a second time | Texture dies; face goes plastic; acting dies later. |
| Mix two states in one descriptor | Model mixes them between shots. |
| Show a detail on a sheet that isn't in the scene | If it sees it, it shows it. |
| Rewrite a prompt fully after a failure | You lose the parts that worked. One line per iteration. |
| Keep rewording past 15 iterations | The problem is the shot. Split it, drop an action, change the angle. |
| Grade shot by shot as it comes out | No reference without the timeline. |
| Upscale before the cut | Time spent on footage that gets thrown away. |
| Approve a clip after one watch at speed | One bad frame kills the shot. |
| Write age | Content filter tightens. Role, clothes, action. |
| Let the first frame be empty | Characters swap places; first frame is already occupied. |
| Use "cinematic", "epic", "best quality", "whatever looks best" | Meaningless; the model fills the gap with its default. |

## Diagnosis: symptom → cause → fix

| Symptom | Likely cause | Fix |
|---|---|---|
| Face changes mid-shot on head turn | First frame anchors only the starting angle | Trained identity; reduce rotation; shorter shot |
| Face changes between shots | Stills not derived from master, or descriptor diverged | Regenerate from master; diff the descriptor word by word |
| Face stable calm, breaks when shouting/crying | Sheet never stress-tested under strain | Stress test in video; rebuild the sheet |
| Wardrobe or prop changes | Paraphrased descriptor; state not split | Literal block; separate state asset |
| Extra fingers, fused hands | Points of contact never specified | Name where every hand rests, finger count, what stays separate |
| Two suns, stray flare | Light source unnamed; "flare" written anywhere | One source, direction, Kelvin; never write the word |
| Characters swap sides | No geometry map; axis undeclared | GEO layout per scene; camera side stated; eyelines per shot |
| Characters teleport between shots | No master wide; positions relative to hero not landmarks | One-second wide first; positions from anchors |
| Wide shot copies the plate's framing | Location role not restricted | "controls surfaces and light only; framing not inherited" |
| Action flies into the wrong room | Wide locked onto the reference's axis | Demote location to place/light; ban the reference axis; anchor the camera |
| Giant shrinks toward human height | No scale law | Real measure + frame fraction + comparison object, every shot |
| Crowd becomes 3–5 people | A number was written | Bodies pressed at the edge, arms in foreground |
| Mouth moves with no speech | No quoted line | Line in quotes in AUDIO with timecode |
| Extra voices, uhms | No speech-count lock | "exactly ONE spoken line; whoever has no line stays silent" |
| Voice different next clip | Wording of voice lock changed | Paste verbatim; re-dub in post |
| Shot degrades in the last second | Normal end-drift | Last frame lock (D); shorter shot; trim edges |
| Chain goes soft | Generational loss | Max 2–3 links; PNG; reconsider B |
| Jet/car bends in the turn | Motion written as adjective | Path as start/end/sharpness; "rigid body, moves as one unit" |
| Fight is choppy across cuts | Independent clips re-guess pose | Frame-chain with action crossing the cut; money move as one take; inserts |
| Slow motion appeared uninvited | Not banned by name | "real-time throughout; no slow motion" |
| Door/window state wrong | Asset shows other state | Separate asset for the changed state |
| Feet glide, same foot steps twice | No walking lock | Heel first, alternation, one foot always down |
| Two tracking shots run at different speeds | Camera speed unstated | "camera speed of shot 9 equals shot 10" |
| Night comes out as dusk | Darkness in adjectives | Bake exposure into the plate; crop the sky |
| Teal scene turns yellow | Warm leak in references, amplified | Positive form: "dominant colour is cold teal; yellow exists only inside the bulb"; switch off the reference's window in text |
| Model keeps drawing a station / a flag / a phone | Unstated defaults | Ban by name in positive form; state the year in every prompt |
| Results random after many iterations | Prompt full of contradictions | Compress; then one line per change |
| Same fix keeps failing | It's the shot, not the words | Split, drop an action, change angle |
| FPS stutter | Duplicated frames | Delete duplicates in the timeline |
