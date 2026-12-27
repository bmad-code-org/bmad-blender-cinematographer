# Keep the grade reversible

## Inspect the actual render path

In a working copy record the scene, active camera and view layer, frame, enabled render and preview effects, order, color transform and the link that supplies the final output. Trace nested groups and File Output nodes before any test. Redirect their destinations to a fresh review directory or disable those writes in the copy. A still render can write secondary files even when you only intend to inspect the Viewer.

Check the installed API. Where Blender exposes an ordered effects stack, examine each effect's input and output. Preserve the incoming image from prior effects. Inserting a new Render Layers node halfway through can bypass the existing grade. Where the scene exposes one tree, follow the active output upstream. Inspect image, alpha and data passes separately.

Save an untouched baseline. Add a named branch to a private copy of the graph. Record its original upstream socket, destination socket and any switches changed. Label the created nodes with a shot-specific owner. Repeating a pass should update only those nodes. If an artist has since rewired the destination, stop and inspect the new route before bypassing or removing anything.

## Example intervention for a luminous object

1. Render with glare bypassed at a dim frame, the brightest frame and its neighbors. If the whole vehicle flashes, inspect material users and emission animation first. If the light casts no spill, inspect the source and receivers.
2. Inspect the installed Glare node's input names, identifiers, linked status and values. In a local Blender 5.3 probe the default type was Streaks. For a soft halo the following worked on a new, unlinked, tool-owned Glare node. On other APIs inspect available controls before assigning them.

       mode = glare.inputs.get("Type")
       if mode is None or mode.is_linked:
           raise RuntimeError("Inspect the glare control and its driver")
       mode.default_value = "Fog Glow"
       if mode.default_value != "Fog Glow":
           raise RuntimeError("Glare mode did not change")

3. Inspect the isolated Highlights or Glare output when available. Keep nonemissive whites out of the selection unless their reflection should bloom. Set threshold from the linear signal, then adjust strength and spread separately. Test at the target resolution. If two details merge, reduce spread or restrict the source.
4. Compare the actual final output with the branch enabled and bypassed at identical exposure. An effect that makes the source feel bright but hides the contact that triggered it needs less coverage or a later onset. Reopen and render one frame from the saved file.

## Diagnose a mismatch

| Symptom | Isolate | Repair |
|---|---|---|
| Viewer looks right, file looks raw | Check active output link, render flags, layer, frame and final sequencing | Restore the intended image route in the working copy |
| Washed or crushed plate | Compare a known neutral patch before and after export | Decode the input with its intended color space, combine in linear light, apply the display treatment once |
| Dark rim on translucent edges | Place the foreground over both a pale and a dark background | Confirm straight versus premultiplied alpha through filtering and export |
| Sparks or halos chatter | Compare raw, denoised and composited neighbors | Fix an unstable bright sample or threshold crossing at the earliest affected stage |
| Earlier grade vanished | Bypass only the newest effect and compare | Feed the upstream result into the new effect and verify the original ordering |

For a multilayer delivery verify actual channels in the written file. Keep masks, normals and depth as data. A beautiful flattened preview cannot establish whether another artist received usable passes.
