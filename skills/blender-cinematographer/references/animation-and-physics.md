# Make the motion explain the forces

Work in seconds using fps divided by fps_base. Mark load, release, impact, recovery and hold where they apply. Block the most informative poses, then inspect spacing at equal time intervals. A fast passage needs wider spacing. Constant travel should not brake at every key.

- For a free fall under Earth gravity use a displacement of 0.5 × 9.81 × seconds² in metres from rest. Incoming speed peaks at impact. Split tangents there to avoid a slow float into contact. Reduce rebound height with energy loss.
- For a wheel rolling without slip on level ground, rotation in radians equals signed distance divided by rolling radius. Drive both from the same distance curve. For travel along +X with Z up the rotation axis is +Y. Track a tread mark at contact. A skid needs a visible cause. Use unwrapped angles for full revolutions.
- For a planted foot, inspect the evaluated sole position in world space across the stance. Pin through weight transfer, release at toe-off and let hips carry mass over support. Check joint limits, balance and silhouette from the side as well as the camera.
- For follow-through, delay the flexible part relative to its driver and damp successive oscillations. A heavy rigid body should not wobble like rubber. For stylization choose the held poses and deliberate violations explicitly.
- When a moving source sheds sparks, smoke or spray, sample its position and velocity at release. Let each particle travel independently under the forces in the brief. Vary birth, speed and lifetime. Follow one particle through consecutive rendered frames and check its separation from the source. A whole plume moving in lockstep can look convincing in a still.
- For simulations confirm units, collision shapes, margins and transforms on copies. Test the fastest contact for tunneling. Increase substeps where needed. Allow preroll, bake to a distinct cache and verify after reopening. Rebuild stale caches after upstream changes.

Review at playback speed and step through the fastest event with blur disabled. For loops match pose and velocity across the seam. If frame 97 repeats frame 1, export 1–96. Inspect the join across two cycles.
