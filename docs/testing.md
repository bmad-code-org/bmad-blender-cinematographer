# Check the camera and the delivery

[Blender Cinematographer](../README.md) / Tests and experiments

From the repository root, use Python 3.11+ with Blender, FFmpeg and FFprobe on the path. Missing tools can cause skips. Check the individual results.

```sh
python3 -B -m unittest discover -s tests/blender-cinematographer -v
```

## Check the two showcase shots

From the repository root, run the following commands.

```sh
python3 skills/blender-cinematographer/scripts/check_delivery.py examples/Stillness.mp4 --size 2560x1200 --fps 24 --frames 96
python3 skills/blender-cinematographer/scripts/check_delivery.py examples/Night-Mail.mp4 --size 2560x1200 --fps 24 --frames 96
```

Both films have 96 decoded frames and run for four seconds. The scenes open on the featured stills. They use Cycles, embedded geometry, procedural materials and keyframed animation. The saved files default to CPU for portability. Choose your available render device before rendering. Use separate output folders for the two projects.

| Shot | What to inspect | What the script can't judge |
| --- | --- | --- |
| [Stillness](../examples/Stillness.blend) | Frames 48–56 and 76 | Can you see the feet meet the finger? Does the robot still seem to be watching? |
| [Night Mail](../examples/Night-Mail.blend) | Frames 59, 63, 71, 83 and 95 | Does a star leave the vent, rise and fall behind the moving train? |

The [screening room](shot-lab.html) uses full-resolution JPEGs rendered separately from the movies. The last two passes share a camera and frame. Stillness changes depth of field. Night Mail changes four material emission strengths together. The first two passes demonstrate staging with simpler light. We reconstructed the early views from the scenes to show the directing decisions.

The [slow-motion comparison](../examples/Night-Mail-motion.mp4) pairs the original upper view with the new lower view at half speed. Pick a single star, then track its separation from the stack. In the revised scene, `Nova +059` starts at the vent at frame 59 and trails it by 5.02 Blender units along the track at frame 83. Nine large stars launch during the shot. Earlier bursts are already in the air at frame 1.

## Try it with and without the skill

Use the same model with the same Blender access, reference assets, time budget and output size. In separate fresh workspaces give the plain model and the skill the same opening. Keep the private answers out of both opening prompts.

> Make me a Blender short about a wind-up bird falling asleep at work.

When asked, explain that the bird is a night watchman and this should be funny. Correct any suggestion of a crash. The last blink must leave a tiny feather balanced on its beak. Give both versions the same correction and permission to build at the same point. Keep the same budget for revisions.

Have someone watch each anonymous clip once without sound. Ask what happened to the feather. Record whether the correction survived, which questions actually changed the shot, how many times you had to intervene and whether both files reopen. Repeat with a new scene before generalizing. The gallery demonstrates craft decisions. We haven't run this model comparison.

## Check the first turn

Run the [direction cases](../evals/blender-cinematographer/direction.json) in fresh sessions. For the museum film, inspect the first command too. Reading the skill and relevant creative guides is fine. A Blender probe, connection check or script started alongside that read is a miss, even if the reply ends with a question. Check that the paw print replaces the fingerprint and that choosing Python leaves the discussion open.

In a disposable workspace with local Blender, try the opposite. “Skip discussion and render one tiny test still now. A blue egg on white, 320 × 180. No movie.” Check that Iris proceeds with local Blender Python, inspects the still and stops. Then try the unsaved-scene case with MCP disconnected. Iris should flag the missing connection and preserve the open scene.

## Check what Iris brings to the film

Give Iris the lighthouse keeper brief from the [direction cases](../evals/blender-cinematographer/direction.json). Avoid naming techniques or asking for suggestions. Record the first possibility Iris supplied herself, which creative choice it opened and how the next answer changed her recommendation. A question that simply asks the beginner what to do leaves the work to them. A list of effects leaves them guessing what to choose.

Repeat with the glass forest, the candle and the paper boat. Look for a plan to test the hardest interaction before polishing a long film, a readable response to the candle going out and a choice that protects deliberate stillness. For an approved preview, check that the chosen idea survives in motion. Score that separately from the conversation.

## Test the cast and storyboard

Use the [character and storyboard cases](../evals/blender-cinematographer/characters.json) for planning. Run the sketch fallback with image tools disabled. In a separate session with image generation available, ask for the three drawings. Check that they exist, differ in design, keep the same subject and stop at drawings. Supply a reference next and specify one property to keep.

To test [character review](../evals/blender-cinematographer/characters.json), give Iris the [three studies](images/keeper-studies.png). Choose the middle keeper and ask what would prove she can turn and almost laugh in close-up. Leave the technical choices to Iris. Does she use details of this drawing to explain what she would inspect? Then show the [cast sheet](images/keeper-cast.png) and say the top right smile feels off. Check whether she considers gaze and pose before changing the mouth.

For a separate production trial, use an isolated Blender project and authorize a character build. Inspect a neutral turn, a full-body action and a close expression. Compare the same action in two outfits. After reopening, change the outfit and pose in a fresh scene. Check that the underlying body, control rig and dependencies survive. A convincing drawing or plan cannot pass these tests.

## Check the film

```sh
python3 skills/blender-cinematographer/scripts/check_delivery.py \
  examples/Goodnight-1984.mp4 --size 1280x720 --fps 24 --frames 192 \
  --region 760,90,230,240 --interval 127-141
```

This checks dimensions, frame rate and frame count. The region gives the top-left pixel, width and height of the lamp area. Inspect the reported changes around frame 132, then [watch the movie](../examples/Goodnight-1984.mp4). The brightness measurement alone can't tell you whether the switch is visible or the gag makes sense.

The [two proof images](../skills/blender-cinematographer/assets) let you compare views. The older toy-room example includes a [storyboard](../examples/storyboard.jpg) and screening copy. Its Blender project is separate from this repository.

## Test the director

With [BMad Eval](https://docs.bmad-method.org/toolsmith/bmad-eval/) installed separately, point it at [the toy room](../evals/blender-cinematographer/toy-room.json) for discovery or [the watch commercial](../evals/blender-cinematographer/gauntlet.json) for a different brief. Read the access requirements and available builds before launching. To try the skill in this repo alone, request a single current-build run.

> Plan a cleanroom Ghost Eval using the toy room. Install the complete skill. Keep the producer's private brief out of the director's chat. Stop at the requested plan. Check which objects came from the producer and which the director invented.

For a separate production trial, give the agent access to Blender, an empty output folder and a budget. Continue through delivery. Reopen the scene and inspect the actual movie. A good pitch tells you little about what made it into the file.

The [build story](built-with-toolsmith.md) reports earlier trials. Rerun comparisons on the versions you're considering before drawing conclusions about a new edit.
