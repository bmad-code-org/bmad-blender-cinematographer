# Render in stages

Use a fast viewport or workbench pass for blocking. Use the intended engine for look tests. Prefer Cycles for complex reflection and transmission when affordable. For real-time rendering inspect offscreen reflections, shadow leaks and transparent layers in the chosen engine. Check actual device availability with a test render.

1. Render small camera frames at the reveal, fastest motion and most expensive lighting. Run a contiguous preview at intended cadence. Check a delivery-resolution crop of the hardest surface before scaling up.
2. Compare adjacent frames with and without denoising if fine detail crawls. Isolate specular paths, tiny emitters, aliasing, simulation instability and animated texture coordinates before raising samples. Test blur against the speed of the feature that must remain readable. A 180° shutter exposes half a frame as a starting point.
3. Measure at final settings on representative frames. Multiply the observed time range and bytes per frame by remaining frames, allowing separately for startup, caches and encoding. Check free space and stated limits. If tight, simplify unseen geometry and expensive light paths before sacrificing the hero feature.
4. Save the editable scene with final camera, frame range, playback rate and output settings. Resolve dependencies from the saved location. Use a fresh numbered sequence for resumability. Prefer scene-linear half-float EXR for grading or display-transformed PNG for straightforward delivery. Keep preview and final files separate.
5. Composite linear passes before the display transform. Apply the intended transform once. Compare the encoded clip with the approved frame for gamma shifts, crushed shadows, clipped highlights and banding. Add bloom, grain or distortion only for a specific optical reason.

For an opaque display-ready PNG sequence starting at 1 at 24 fps, adapt this example to actual names, start index and effective rate. Use an alpha-capable format if transparency matters.

    ffmpeg -n -framerate 24 -start_number 1 -i 'shot_%04d.png' -c:v libx264 -crf 17 -pix_fmt yuv420p -movflags +faststart shot.mp4

Verify contiguous frame numbers and decoded count against end minus start plus one for unit step. Check duration, dimensions, cadence and first and last decoded frames. Reopen the saved scene separately and check a representative frame for missing textures, caches, fonts and linked assets. Report any dependencies needed on another machine.
