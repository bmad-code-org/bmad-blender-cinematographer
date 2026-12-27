# Prove motion where it matters

## Chains and physical contact

Start at the last visible consequence and work backward. For each transfer identify the driver, the receiving surface, what holds it still, the release condition and the first frame of response. Keep one event list for the pitch, animation and checks.

At effective rate r, frame f occurs at (f − first frame) / r seconds. A 24-frame interval between the first and seventh hits gives six gaps of four frames. If individual contacts matter and those gaps disappear at speed, simplify, change the viewpoint or buy time before adding more objects.

Block in a side view and the delivery camera. Preserve the pivot at the physical joint. For a domino use the lower leading edge, for a door the hinge pin. Applying location to a displaced part can move its origin without moving the visible mesh. Test a small rotation and check a world-space point on the joint before committing.

At the frame before, at and after contact, compare the evaluated surfaces. Include parenting, modifiers and constraints. For a flat button measure the gap along its normal and verify lateral overlap of the actual contact patches. Use subframes or simulation substeps when an object crosses the gap in less than a frame. A bounding box touching another box only suggests where to look.

- If the recipient moves early, inspect interpolation, parenting and pre-roll. Hold the driven pose until release. Preserve incoming momentum at impact.
- If the strike passes through, correct the collision shape, origin or sampling interval before changing bounce. A pause on a slope needs a catch, friction or support.
- If motion dies at every key, compare equal-time spacing. Use straight timing for a constant-speed belt, acceleration for a falling weight and a deliberate hold for stepped animation.
- If an impact cannot be made reliable within budget, key the same cause and reaction explicitly and disclose the approximation. Verify the saved result without relying on transient simulation state.

## Worked example from an original toy-room shot

Inspect the two stills only when diagnosing contact readability. Both show frame 128. In the [first render](../assets/switch-first.png) the red switch is easy to confuse with the car. In the [revised render](../assets/switch-revised.png) a more side-on view and wider yellow control separate the parts. Several things changed together, so the pair demonstrates readability rather than isolating one variable.

| Frame | Bumper front X | Button face X | Expected read |
|---|---:|---:|---|
| 127 | 5.3223 | 5.4150 | Visible gap |
| 128 | 5.4150 | 5.4150 | Touch, lamp off |
| 129 | 5.5005 | 5.5005 | Travel together |
| 130 | 5.5290 | 5.5290 | Switch seated, lamp off |
| 131 | 5.5290 | 5.5290 | First warm light |

These are nominal contact planes in this scene's units. Rounded geometry still needs a pixel check. Play the transition silently. If the viewer sees the flash and misses the press, test a longer stroke or a clearer silhouette before brightening the lamp.

## Deformation and loops

For a rig, verify the actual armature target and active animation slot on each mesh. Compare a neutral pose and an extreme pose at matched camera. With shape keys, track a root, midpoint and tip relative to the local parent. A whole object translating can mask a rigid appendage. Check that vertex groups and indices still refer to the intended geometry after topology changes. For cloth, fit at rest and test bent joints before a full bake.

For a seamless cycle of N displayed frames starting at s, author or evaluate the return pose at s + N and export through s + N − 1. Compare world position, orientation, scale and any animated deformation at the two matching times.

Compare the incoming displacement from the preceding frame with the outgoing displacement to the next frame. A dolly can return to the same point and reverse abruptly. Check signed angular increments too, accounting for equivalent quaternion signs. For root motion remove the intended travel before judging the seam. Watch two cycles with all lighting and effects active.
