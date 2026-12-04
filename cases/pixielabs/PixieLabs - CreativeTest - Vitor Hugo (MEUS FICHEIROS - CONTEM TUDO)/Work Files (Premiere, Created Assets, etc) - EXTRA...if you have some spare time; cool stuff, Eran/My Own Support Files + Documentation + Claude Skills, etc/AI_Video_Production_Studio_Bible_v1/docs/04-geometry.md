# 04 — Geometry and staging

The most expensive problem of early takes: characters teleport, swap places, the camera jumps to the other side of the room. The model does not remember who stood where in the previous shot. Every fix below exists because that happened.

## The geometry map — written once per scene, pasted into every shot unchanged

A floor plan in a few lines: landmark objects, what is frame-left and frame-right, where the camera stands, which line it never crosses. **No heroes, no action** — only the place.

```
GEO SPATIAL LAYOUT (locked across every shot — pure spatial map):
— The WINDOW WALL is the camera side (all coverage shoots from the window side —
  the 180° line is never crossed)
— The STAGE is deep frame-RIGHT; the red EXIT double door sits beside the stage
  frame-right; the chair rows fill the middle of the hall facing the stage
— BACK-LIGHT: the crimson horizon glow comes from BEHIND the platform, rim-lighting
  silhouettes from the camera's perspective
```

Then, per shot, the disposition: "CAL stands at the second chair row, arm's length from the aisle; OLI at the stage edge, one long stride from the EXIT door; HORACE by the mixing desk. EXACTLY THREE people, nobody else."

**Reading the map:**
- Sides exist only from the camera. "Frame-left", "screen-right", "the near side facing camera." Never "to the left of the hero" — the model does not know where the hero is. "The left side of the gun" was read as frame-left and the ammunition belt appeared on both sides.
- Positions come from **landmarks visible in the plate**, not from distances. Metres alone mean little; "at the lamp", "one stride from the door", "arm's length from the aisle" mean something. Scale reads by cues — car roofs seen from above, the tops of stoop steps, foreshortened figures.
- Say which side the camera is on and which line it never crosses. That one sentence keeps every cut on one axis.
- After every cut, name again who is where and where they look.
- Give a static dialogue a **corner of the room**, not the whole room. Less space, less choice.
- When a generation contradicts the real location, re-read the **reference**, not the prompt. A scene attacked the wrong end of a pitch for several versions because it was written from memory.
- The map is only the map. The look of the place still comes from the location asset, which goes in the prompt next to it.

## The first second is always a wide

Every scene opens with a master: a wide with fixed blocking, about one second, no lines and no action. The model "photographs" the arrangement and holds it in every following shot. Remove that second and the heroes start swapping places.

Two hacks. Let someone say one short word — "hm" — in it; the model treats the wide as a proper shot more readily. And if the scene answers the previous one, feed the *tail* of the previous clip's line into that first second, so the actor answers the right thing in the right tone and the two clips glue at the seam.

Cost: one second of runtime. Saving: hours of reshoots.

## The first frame is already occupied

Frame one is the full room, everyone in position, mid-action. "No empty establishing beat, no camera move on frame one." The character is in frame from the first frame and never looks into the lens unless asked.

## Eyelines and the 180° axis

The 180° rule does not exist for the model. Declare the axis per scene in the map; write eyelines per shot: "Sam looks screen-left toward Rudy; Bob looks screen-right toward Sam." Both eyelines sit *beside* the lens, never into it. On reverse angles, if A looks right, B looks left — build it into the keyframes; the video stage will not fix it.

## Staging maps — disposition for the generator

When a shot needs precise multi-character staging, words alone stop being enough. A staging map controls disposition directly. The idea: make the model treat the attachment as **spatial data** — lines, colours, positions, directions — not as a picture to copy.

1. **Attach the frame to reproduce and ask for the map.** The frame is a composition-only guide: exact framing, angle, crop, positions and poses — none of its photographic look. Cropped bodies stay cropped; nothing not in the frame gets added.
2. **Generate the map in an image model:** a flat schematic line drawing on white — each figure a thin outline in its own muted colour, furniture as simple outlines, a very faint grid. **No letters anywhere on the drawing.**
3. **Attach the map to the video prompt with a connector block** binding each colour to a real asset tag — `@A = the BLUE figure = @char_PR_Jack → prone on the table, facing frame-left` — and stating that the map defines positions only; style, light, faces and wardrobe come exclusively from the location and character references.

Three details make it safe. Letters live in the prompt text only, bound to figures through colour — a rendered letter bleeds into the shot. The connector is written in **positive form only**, never naming the map's graphic style even as a ban ("no flat illustration" still injects "flat"). The map is always a **front view from the camera's side**, never a top-down plan — video models think in frames, not blueprints. Attach it **last**, after location and character references, so the photo references dominate the style vote.

Editing a map: name every element by its colour, never the person ("move the BLUE figure to the couch's left edge"); regenerate from the *original frame*, never from the previous drawing — feed a drawing back in and the model copies the drawing's flaws.

Once a scene has its map, coverage becomes a conversation: "give me the MCU on the blue", "now the POV of the green." The same convention extends to trajectories (a dashed coloured path with start, path, end and trigger beat) and camera moves (arrows declared as camera-path-only in the legend).

**Diagram decides the frame; location decides the texture.** Attach a location photo and the model takes it as the framing reference. Split the roles explicitly: "Composition and camera = the diagram, not the location photo." When the model still grabs the wrong reference, delete that reference from the shot. Fewer anchors beat better instructions.

## Depth maps

A black-and-white image — light is near, dark is far — read as the depth skeleton of the scene. Gives correct composition, volume and proportion where the space would otherwise drift. Useful for fights and any shot where the room must not rearrange itself.

## Change the input, not the prompt

A mech trapped upside down would not read as inverted from prompting alone. The team inverted the character sheet and gave the mech an "inverted" state asset. Baking the required physics into the input freed them to prompt casually.

## Optics: FOV in degrees, off a ladder

Write field of view in degrees, never millimetres, from discrete anchors:

| FOV | mm equiv | Use |
|---|---|---|
| 180° | fisheye | POV, dream state |
| 107° | 14–16 | huge interiors, epic establish |
| 84° | 20–24 | establish, group blocking, low wide |
| 63° | 28–35 | observational wide, reportage, handheld follow |
| 47° | 40–50 | neutral human perspective, medium |
| 29° | 75–85 | portrait compression, dialogue bust |
| 18° | 100–135 | close portrait, identity-preserving |
| 12° | 180–200 | tele detail, hands, objects, binocular POV |
| 8° | 300–400 | extreme compression, observation, broadcast |

The native zone 29–84° comes out reliably; past it the risk starts. **Content decides the lens** — the model infers it from what is in frame, so detail on 135° collapses and a crowd on 8° collapses. Nail one lens per shot or it slides to a comfortable middle: "one lens per shot — 84°/47°/47°/29°/47°, FOV changes only on hard cuts." In a multishot, open each segment with a LENS LOCK and close it with "shot holds 29° to the cut. No drift mid-segment."

A long lens needs the whole observation pattern or it snaps back to normal: distance vantage (camera 20–25 m away), foreground occlusion (blurred shapes over the lower 30–45% of frame), atmospheric haze in the compressed air column.

## Scale

Set scale by three things at once: a real-world measure, a fraction of the frame, and a comparison to an object already in the shot. "The guardian's head is lost in the darkness of the dome, his open palm is as wide as a family car, ROCO at his foot reaches just above the ankle. In every frame the silhouette is at least FIVE TIMES the height of the human figure beside him, and the frame cannot hold both his feet and his head at once." Height is set with a direction to fail in: "NOT taller by a single centimetre; if in doubt render him a touch shorter." A distant object is a fraction of the frame: "smaller than his fist, under 5% of the frame height."
