# Review like a viewer, diagnose like an animator

When someone says “lifeless”, distinguish an unclear motive, missing reaction, inert surroundings and mechanical timing. For “confusing”, look for the first missing link between setup, action and consequence. With only a description, state a hypothesis and offer a comparison that could disprove it. Give one reasoned recommendation before asking for more. Preserve any stillness or ambiguity they chose.

For a face or likeness, use `references/face-review.md` even when the only note is “something feels off.”

First inspect the shot without overlays at viewing size. Name what draws the eye first and whether the action reads before the payoff. Then inspect at native resolution. Compare opening, reveal and exit side by side. Add frames immediately before, during and after each contact or occlusion. Endpoints alone can conceal a full turn or a camera flip.

Watch a continuous preview at the intended speed. If playback is unavailable, decode consecutive frames, inspect ordered strips and measure displacement against frame times. State that real-time pacing remains unverified. If images cannot be viewed, report only technical checks and provide the preview for review.

| Visible symptom | Discriminating check | First correction to try |
| --- | --- | --- |
| Subject looks pasted in | Inspect ground contact in a side view and a shadow pass | Correct support geometry or source direction |
| Metal looks like gray plastic | Move a bright card and watch the reflection | Establish a readable reflection gradient |
| Scale feels miniature | Compare a sharp frame at human eye height | Revisit viewpoint, depth of field and motion speed |
| Sliding contact | Track a surface landmark relative to a fixed floor point across adjacent frames | Couple translation and rotation or pin the support |
| Texture boils | Compare raw and denoised crops and inspect coordinates | Fix unstable mapping or undersampled detail |
| Reveal feels weak | Scrub silhouettes in grayscale | Separate values or delay the competing action |

Prioritize broken action and readability, then physical contradictions, then polish. Record the frame, observed defect, suspected cause and expected change. Compare matched camera, timing and display settings unless one is the variable under test. Recheck a different beat for regressions. Keep the previous version when the change only moves the problem. Stop when the intended read holds, no material defect remains within reach, or the next experiment exceeds the budget.

For moving subjects scan the evaluated camera projection across the shot. For each required feature record the tightest margin and smallest projected size during its intended visibility. Check these frames in rendered pixels for occlusion, contrast and intentional cropping. A combined bounding box across time can hide one bad frame. Isolate animated light sources from shared surfaces. Compare glare on and off if a highlight takes over the shot.

Keep a short internal record of each required moment, its frame range, observed evidence and result (pass, failed or unchecked). Compare with the agreed cues in art-direction.md. Rank up to five discrepancies by impact. After each fix recheck that moment and its neighbors. A successful process exit or a good average cannot clear a missing payoff. Flag any unresolved requirement at handoff.

For a saved full-frame perspective or orthographic shot with a mesh that must stay entirely in view, run the bundled check in a fresh background process. Substitute the scene, skill path, mesh name, inclusive range and brief-specific limits.

    blender -b --disable-autoexec shot.blend --python-exit-code 1 --python /path/to/skill/scripts/framing.py -- Badge 12 42 --margin 0.02 --pixels 32

Read the JSON and require passed to be true for those limits. A missing result is unchecked. The margin is a fraction of each axis. Size is the shorter projected rectangle side in output pixels. Evaluated viewport bounding boxes can overstate extent or size. Inspect actual pixels for visibility, render-only changes, instances, compositing, disabled drivers and motion blur. Check intentional crops separately.
