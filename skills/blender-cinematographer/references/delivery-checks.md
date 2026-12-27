# Check the files the viewer receives

## Preserve the right scene

Record the approved camera, inclusive frame range, step, rational playback rate, dimensions, audio expectation and any required alpha or passes. Carry the actual saved path from each process to the next. Save each revision into a fresh location. Resolve symlinks and avoid destinations that could alias an input, even by case or through a linked folder. A checkpoint can be useful for diagnosis even when it fails inspection.

Reopen the saved scene in a clean process. Check external libraries, textures, fonts, caches, camera markers, the active view layer, animation drivers and compositor outputs. If disabling automatic execution changes the shot, disclose the dependency and seek a trusted path before relying on it. Render a representative frame from the reopened scene. A loaded scene alone does not verify its output.

## Check the sequence before encoding

- For step one expect exactly last minus first plus one frames. Verify every expected number, one directory per pass, nonempty files and readable headers. Avoid stale frames from other versions. Rerender gaps and check the joins. If the range starts at 1001, use that starting number in the encoder.
- Check resolution percentage, pixel aspect, render border, crop-to-border and any compositor scale nodes. Read back the actual pixel dimensions. A 160 by 100 image cropped to the middle half on both axes yields 80 by 50. A border can also leave a full-sized frame with empty edges.
- For seamless loops exclude the repeated endpoint. Preserve fractional rates such as 24000/1001. For deliberate step rendering, decide whether the missing times are holds or a new cadence before encoding.
- Keep a frame sequence or other lossless master when required. A flattened opaque movie cannot preserve alpha, scene-linear values or EXR passes.

## Inspect a constant-rate movie

For a local, single-view movie use the packaged checker with a Python environment through uv and FFmpeg plus FFprobe on PATH. Supply the agreed dimensions, rate and count independently of the movie metadata. Replace {skill-root} with the absolute path to the folder containing SKILL.md. For an eight-second screening copy use

    uv run "{skill-root}/scripts/check_delivery.py" /path/to/film.mp4 --size 1280x720 --fps 24 --frames 192

To examine the nightlight cue in the toy-room film, restrict the pixel review by rectangle (left, top, width, height) and inclusive movie frame numbers. The technical checks still cover the full movie. Without the time window the moving camera sweeps earlier objects through the same rectangle.

    uv run "{skill-root}/scripts/check_delivery.py" /path/to/film.mp4 --size 1280x720 --fps 24 --frames 192 --region 760,90,230,240 --interval 127-141

Read the JSON. Require a true technical pass and review every flagged interval against the intended shot. The checker decodes video, compares dimensions, presentation times, duration and count, and finds large brightness changes, near-solid dark or bright thumbnails and sustained stillness. Its frame numbers start at one in the movie. For a unit-step scene starting at 1001, movie frame 10 is scene frame 1010.

In that region and interval the largest change is at 132. Look at the preceding frames to verify that the button went down first. A hold may be the punchline. A bright flash may be motivated. Low-resolution grayscale cannot detect all color changes, motion, freezes or obstructions.

If the tool cannot run, inspect decoded frames and timing with available tools. Mark any missing check as unchecked. For variable-rate, rotated, stereoscopic or non-square-pixel deliveries inspect the intended presentation separately. Check sound, sync and channel layout separately when relevant.

## Approve the shot

View the decoded opening, final frame, contacts, darkest interval and largest changes against the approved renders. Watch in sequence at the intended size and rate when possible. Compare highlight detail, black level, motion, text, compression and timing. If limited to strips, say so. A passing file with a hidden payoff still needs a correction. Preserve the previous best, repair the earliest stage responsible and repeat the affected checks before promotion.
