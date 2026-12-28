# From “make it cinematic” to a shot you can direct

[Blender Cinematographer](../README.md) / Director's guide

An animator might ask about lens length, bevels, emission and focus falloff. You can make the important decisions by answering questions about the story. The lighthouse example uses generated concept art and illustrative dialogue. Stillness and Night Mail show actual Blender renders. Open any image at full size or try the [interactive comparisons](shot-lab.html) from a local copy of this repository.

## How to work with Iris

[![Iris guides visual development, casting and storyboards, modeling and rigging, a short performance test, and final delivery.](images/iris-workflow.svg)](images/iris-workflow.svg)

For a character-led film, ask to see the work at three points. You can start at whichever one suits your project.

| When | What to look for | Something to try saying |
| --- | --- | --- |
| [Designs and boards](#choose-what-feels-real) | Recognizable characters, a clear sequence and lighting that draws your eye to the right place. | “Keep the middle design. Show me the reveal from the dog’s height.” |
| [First performance](#build-what-the-drawings-ask-for) | A readable expression and a body, costume and hair that move together. | “Try the same reach in both outfits. Stop after that test.” |
| [Delivery](testing.md#check-the-film) | A movie that plays as intended and an editable scene that reopens. | “Keep the quieter take. Finish the sequence and check the exported movie.” |

You can also request a timed edit of the drawings to check pacing before committing to a full 3D sequence. Iris will keep the work to the scope you approve.

## The lighthouse keeper

The keeper has spent years waiting for a ship. Her dog sees the light first. That small lead in timing affects the design of both characters and the order of four shots.

### Choose what feels real

[![Three chest-up character drawings of the lighthouse keeper](images/keeper-studies.png)](images/keeper-studies.png)

**Iris** “The painted version on the left tells us how she feels with one sharp eyebrow. The middle keeps the big eyes and lets us see the weight of a wet collar. On the right, I can imagine a thumb moving that little wooden chin. Which details should survive into the model?”

**You** “The middle. Keep the curls and the crooked smile. Her dog is old, but his ears still work.”

That gives us an acting test. The audience should recognize the instant she realizes what the dog heard. The rain can be convincing without changing the shape of her face.

### Study both leads

[![Full-length keeper and terrier together, with profile and expression studies for each](images/keeper-cast.png)](images/keeper-cast.png)

Look at the difference between the terrier’s ears at rest and on alert. He needs to lift one independently, with a small delay in the softer tip. The keeper needs a squint that can soften into a smile without losing the shape of her cheeks. We can check their relative height and where each would have to look to meet the other’s eyes.

These drawings still leave decisions open. Her hands are in her pockets. Before building a shot where she blows the whistle, I’d draw her grip and decide how the cord pulls against the coat. We also need the back of the coat and a clear side view of the dog standing.

### Talk through the cuts

[![Four storyboard panels showing a wide view, the dog's reaction, the distant light and the keeper's smile](images/keeper-storyboard.png)](images/keeper-storyboard.png)

| Panel | View and light | What the viewer learns |
| --- | --- | --- |
| 1 · 3 seconds | A high wide view. Cold light spreads across the wet floor. | The pair share a long watch. Leave room on the right for the sea. |
| 2 · 1 second | Cut to the dog's height. Catch a warm glint in one eye. | His ears move before she reacts. We know something has changed. |
| 3 · 2 seconds | Look over her shoulder at a single amber point through the rain. | We see the signal and understand his attention. |
| 4 · 2 seconds | Stay close as a warmer light travels across her cheek. | A lifted brow becomes a smile. Hold long enough to see recognition. |

**Iris** “If we swap the last two panels, we’ll see her smile before we know why. Do you want us searching the sea with her, or searching her face for an answer?”

There's a lighting question too. That distant point is too small to explain the strong light on her face. We could establish a rotating lamp in the room and time its sweep to her smile, or keep the portrait cool and let only the reflection in her eyes change. I’d compare those drawings before lighting the scene.

### Build what the drawings ask for

Once the designs and boards work, start with editable character masters. Build the keeper’s anatomy through the whole body and check shoulder movement, balance and hands. Fit the coat over a separate sweater. Test the same reach in both outfits. The cuffs should slide, the elbow should crease, and the curls should clear the collar. Keep covered body geometry available for another costume.

For the keeper’s close-up, Iris [checks the performance](../skills/blender-cinematographer/references/face-review.md) before asking you to judge it. She matches the camera and gaze to the middle drawing and compares the two faces side by side. Cover the keeper’s mouth. Can you still tell she’s trying to hold back a laugh? If the smile stops at the lips, Iris checks how the cheek lifts the lower lid. Then she watches the turn again to see whether the glance still lands.

Give the dog a weight shift, an ear flick and a wet coat that settles a little later than his head. Test both characters together under the light we chose. Reopen each master in a fresh scene and try a new pose before calling it reusable. The drawings above are visual targets. These Blender tests are still to be done.

An edit of the drawings can answer a pacing question early. For a longer film, review the remaining sequences and test every lead before investing in a full 3D render.

## Stillness

**You** “A robot in a workshop. A butterfly comes in. I want that animated feature feeling.”

**Iris** “Imagine a robot built to handle heavy tools trying to land one butterfly on a fingertip. When it gets close, do you want to laugh or hold your breath?”

**You** “Hold my breath. And he's been fixing things in this shop for years.”

**Iris** “Then I’d let the eyes do the chasing. Animators call it a moving hold. He looks frozen, but his gaze gives him away. If the tools distract us from the landing, I’d soften them until we can follow his eyes straight to his finger. Shall I make a short preview to test that?”

**You** “Yes, just the landing.”

### 1. Find the performance

![A wide view of the robot and workbench](images/shot-lab/Stillness-0.jpg)

In a chase, the director would need room for the robot to move. Here we want the smallest possible movement to mean something. The butterfly approaches, the hand stays planted and the head tips a little further after contact. The first wide setup shows the workshop clearly. It also spends a lot of the image on the bench.

### 2. Get close enough to see the thought

**Iris** “If we lose the bottom of the workbench to get closer to his eyes, will we lose anything you care about?”

**You** “Keep his hand. I want to see the exact second it lands.”

![The lower camera holds both eyes and the raised finger](images/shot-lab/Stillness-1.jpg)

Move the camera down and in. The wider setup used a 47 mm lens. The second uses 50 mm. The physical move changes the perspective. The small lens change trims the frame. The robot's arm can leave the bottom edge because the fingertip stays visible.

### 3. Decide what you could touch

**Iris** “Has he been polished for display or patched up by whoever owns the shop?”

**You** “Patched up, but somebody loves him.”

![Light glances off rounded edges and the shop behind the robot stays sharp](images/shot-lab/Stillness-2.jpg)

Look at the top left edge of his head. A **bevel** rounds the edge and gives the window light somewhere to land. Broad painted panels, metal bands around the eyes, a red cable and inset screws make him feel assembled. A little variation breaks up the reflection on the enamel. A roughness control changes how sharp a reflection is. Making everything equally shiny would give the rubber and brass the same finish.

Now the line behind the wings is competing with them. One more question earns its place.

### 4. Choose what stays sharp

**Iris** “If the shelves melt into patches of light, do you still know where he is?”

![The same shot with the background softened](images/shot-lab/Stillness-3.jpg)

The windows and warm bulbs still suggest a room. **Depth of field** controls how much of it appears sharp. Compare the two frames above at the crossing between a wing and the shelf. Only camera depth of field changes between these renders. The subject is large in Blender units, so copying this aperture into a life-size set would produce a different result.

[Watch Stillness](../examples/Stillness.mp4) · [Open Stillness.blend](../examples/Stillness.blend)

**Try a different take.** Save a working copy. Scrub frames 48–56. Ask the director to shift focus to the fingertip a little earlier and show you the same frames. If you stop noticing the eyes before the visitor lands, keep the first take.

## Night Mail

**You** “A steam train sends stars pouring out of its chimney. Please keep the wheels on the rails.”

**Iris** “Do you want the thrill of almost missing it, or the feeling of being carried home while you sleep?”

**You** “The second. Like a miniature Christmas village that comes alive after everyone goes to bed.”

### 1. Give the magic a rule

![A broadside setup showing the viaduct and the winter valley](images/shot-lab/Night-Mail-0.jpg)

The physical rule is simple. Wheels turn with distance along the track. Each burst starts at the moving chimney. Once free, the sparks rise, spin and lose speed as the engine rolls on. The broadside setup makes the smaller sparks difficult to see against the snow.

### 2. Find a place to stand

**Iris** “Would you like to see the whole railway laid out, or feel the engine coming toward you?”

![The train from a lower three-quarter camera angle](images/shot-lab/Night-Mail-1.jpg)

The lower three-quarter angle puts the spray of stars against open sky. As the camera moves, the nearby tree slides across the carriages faster than the distant mountains. That's **parallax**. Keep the stone arches in view so we can see what supports the train.

### 3. Decide where the eye goes at night

**Iris** “Should the moon be the brightest thing here, or should you wish you were sitting by one of those little windows?”

![Cold mountains behind the warm train with the light materials capped](images/shot-lab/Night-Mail-2.jpg)

The moon was tangent to a peak in an early test. Moving it into the open gap gives it a clean silhouette. The trees have overlapping layers of snow, while softer distant ridges keep them separate. The engine now reads, but the sparks look faint.

### 4. Let the windows light the way

![The same frame with luminous windows and a shower of stars](images/shot-lab/Night-Mail-3.jpg)

**Emission** makes a surface give off light. **Glow** spreads some of the bright image around it. For the previous frame we capped four warm emission materials at strength one. Here we restored their strengths with the same camera, lights and compositor. Keep the little sparks distinct even at the brightest part of the burst.

[Watch Night Mail](../examples/Night-Mail.mp4) · [Open Night-Mail.blend](../examples/Night-Mail.blend)

### 5. Follow one star

[Compare the first take and the revision at half speed](../examples/Night-Mail-motion.mp4). In the upper view the stars ride along with the engine. The lower view shows the new bursts. Both use the same train and camera timing.

In the Blender scene, select `Nova +059`. Scrub from frame 59 to 63 as it leaves the chimney. By frame 83 the engine has pulled ahead. The short jets, larger stars and glowing embers each have their own keyed paths and lifetimes. They work without a particle cache.

**Try a different take.** Keep the wheels and bridge locked. Ask for the same shot without the foreground trees. Compare frames 1, 63 and 96, then watch both moves. Does the valley still feel deep?

## When the world feels empty

Imagine a baker unlocking a shop in an empty square. A wide view of ten immaculate storefronts might tell us where we are. How do we show that this particular morning matters?

**Iris** “What if the baker opens one shutter and waits? Across the square, a second shutter opens in reply. Is this an everyday greeting or the first time in years that anyone’s answered?”

**You** “The first time. I want to feel it before we see who’s there.”

**Iris** “I’d let sunlight bounce off the second shutter and travel across the baker’s face. That’s indirect light. The baker’s hand could tighten on the latch before we cut across the square. The risk is that it looks like a passing cloud. Shall we compare the reflection with a version where we see the opposite shutter first?”

A few seconds can settle that decision. Play both versions without dialogue. Ask someone when they realized the baker had company. For a longer film, put the stronger version into a rough timed cut, called an animatic, and check that the earlier scenes make the wait meaningful.

## Work with your own scene

1. **Describe the idea.** Iris starts with what you already know. Give her a fragment, correct her suggestion or ask her to choose. She’ll offer a concrete next step. Tell her when to build and how far to go.
2. **Choose the scene.** A new shot or saved copy uses local Blender Python by default. For live edits, follow the [community Blender MCP setup](https://github.com/ahujasid/mcp-for-blender) for your host and identify the open project. Iris checks the file, scene and unsaved changes before editing. A separate Blender process can only see what you saved.
3. **Preview.** “Show me two frames with the same camera and timing. Only change the finish on the casing.” Keep experiments reversible. Ask for a short sequence if timing matters.
4. **Deliver.** Ask for an editable project, a playable movie and a still. Have the director reopen the scene and check the encoded movie. Use Python 3.11+, [FFmpeg and FFprobe](https://ffmpeg.org/download.html) for [the media checks](testing.md).

These shots use keyframed motion, including the insect landing and the bursts of stars. They are compact demonstrations of acting and lighting. A feature production would need further animation, simulation, art direction and review. The [earlier tests](built-with-toolsmith.md) cover a different question, how well the director listens.
