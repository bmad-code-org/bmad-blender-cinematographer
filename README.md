![Blender Cinematographer. Concept art for a night train stitching stars together.](docs/images/banner.png)

# Blender Cinematographer

**Made with [BMad Toolsmith](https://docs.bmad-method.org/toolsmith/toolsmith/), part of the [BMad v7 ecosystem](https://github.com/bmad-code-org/BMAD-METHOD).** [How Smithy helped us build and test a director](docs/built-with-toolsmith.md).

**Iris is your Blender cinematographer.** This Agent Skill helps you develop an idea, direct an original 3D animation and check the result in motion. Bring a sketch, a finished brief or a shot that feels wrong.

[See the workflow](#how-iris-guides-a-film) · [Install the skill](#recommended-setup) · [Try a first shot](#try-it-with-iris)

> “I want a little robot and a butterfly. Something that feels like a scene from an animated feature.”
>
> **Iris** “Is he trying to catch it, or trying very hard to stay still so it won't leave?”

[![Stillness. A little workshop robot holds a glowing butterfly on one finger.](docs/images/shot-lab/Stillness-3.jpg)](examples/Stillness.mp4)

**[Watch Stillness](examples/Stillness.mp4)** · [Open the full frame](docs/images/shot-lab/Stillness-3.jpg) · [Download the Blender scene](examples/Stillness.blend)

That second idea gives the robot something to do with every part of his body. The hand stays still. The eyes follow the wings. Only after the butterfly lands does he dare to tilt his head a little further.

## How Iris guides a film

[![Choose the look, develop the cast and storyboard together, then model, rig and test the performances before rendering and checking the film.](docs/images/iris-workflow.svg)](docs/directors-guide.md#the-lighthouse-keeper)

Iris starts with one creative possibility and a question you can answer by picturing the scene. As you talk, she explains what a technique changes on screen. You decide when to move from drawings to Blender and how much to build.

For a longer film, Iris suggests drawing the shots while you design the cast. A close-up might call for a more expressive face rig. A short acting test might show that the scene works better from the dog’s point of view. You can revise the storyboard while it’s still easy to change.

Already have a scene? Jump straight to a lighting comparison, a rig fix or a critique. **“Show me just the landing”** keeps the work to a preview. **“Skip the discussion and render the whole shot now”** goes straight to production.

## Start with the cast

> “I want an adventure about a lighthouse keeper and her dog. I want them to feel real.”
>
> **Iris** “I’d love to see rain collecting on her collar while the dog shakes himself dry. Do you have a picture that captures the look, or shall I draw a few directions?”

[![Three designs of a lighthouse keeper, from graphic illustration to stylized realism and a carved puppet](docs/images/keeper-studies.png)](docs/directors-guide.md#the-lighthouse-keeper)

If you love the expressive acting and polished lighting of a Pixar film, try the middle direction. The face has exaggerated features while the curls and wet collar catch the light convincingly. For photographic realism, Iris carries that intent through the whole body, hair, clothing, setting and movement. You can bring references, ask for original studies using your agent’s image generator, or work in words.

[Meet both leads and see the four-shot storyboard](docs/directors-guide.md#the-lighthouse-keeper). These are concept images. The next step in Blender is to build the cast, rig each character and test the performances before taking on the full film. You can also stop with reusable characters for future projects.

## What does the skill add to a capable model?

You can ask a strong model to animate a robot directly. The skill gives it a repeatable way to direct the shot, remember your corrections and inspect its own work. Here's what that buys you when you say **“I keep looking at the shelves.”**

| Before · Every drawer is sharp | After · Follow his gaze |
| --- | --- |
| [![Deep focus on the shelves and character](docs/images/shot-lab/Stillness-2.jpg)](docs/images/shot-lab/Stillness-2.jpg) | [![Selective focus preserves the eyes and fingertip](docs/images/shot-lab/Stillness-3.jpg)](docs/images/shot-lab/Stillness-3.jpg) |

Both images show frame 76. The director changed the camera's depth of field, kept the eyes and fingertip near the same focus plane, then checked the landing at frame 53. You can make that call without knowing an f-stop. [Walk through all four passes](docs/directors-guide.md#stillness) or [try the same brief with and without the skill](docs/testing.md#try-it-with-and-without-the-skill).

## Same director, different scale

> “I want a train sewing stars into the sky. Keep the train on the bridge.”
>
> “Should we be racing to catch it or wishing we were tucked up inside?”

[![Night Mail. Stars burst from the chimney and scatter over a moonlit valley.](docs/images/shot-lab/Night-Mail-3.jpg)](examples/Night-Mail.mp4)

**[Watch Night Mail](examples/Night-Mail.mp4)** · [Open the full frame](docs/images/shot-lab/Night-Mail-3.jpg) · [Download the Blender scene](examples/Night-Mail.blend)

We chose a bedtime story. Each puff of the chimney sends a fresh burst of stars into the cold air. Watch one rise, drift and fade as the train leaves it behind. The camera tracks alongside the engine so the nearest trees rush past while the mountains hardly move. [See the camera and lighting passes](docs/directors-guide.md#night-mail) or [compare the two takes in slow motion](examples/Night-Mail-motion.mp4).

**Try the interactive screening room.** Download or clone this repository and open [docs/shot-lab.html](docs/shot-lab.html) locally. Watch both films, step through the setups and drag across the final two passes. Everything runs offline. GitHub shows the HTML source.

Both films are silent four-second shots rendered at **2560 × 1200, 24 fps** in Blender 5.3.1. The dialogue illustrates the directing process. The comparisons are renders from the same scene at different stages. The banner is concept art.

## Recommended setup

For a new film, start with **local [Blender](https://www.blender.org/download/)** and an agent that can run it. You can develop the story and plan shots in chat with no Blender installation.

For the model, try [GPT‑6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/), [Claude Opus 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) or the [latest Gemini Neon in Google Antigravity](https://antigravity.google/blog/gemini-4-neon-in-google-antigravity/). As newer models arrive, try one that can inspect images, use tools and carry your notes through several revisions. We recommend these as starting points. We haven’t ranked them against each other.

Install in a workspace with an agent that supports [Agent Skills](https://agentskills.io/).

```sh
npx skills add bmad-code-org/bmad-blender-cinematographer --skill blender-cinematographer
```

Or copy [the skill folder](skills/blender-cinematographer) into your agent's skills directory with its references, scripts and assets. Toolsmith is optional.

### Do I need Blender MCP?

**No.** For new scenes and saved project copies, Iris defaults to Blender’s built-in Python API (`bpy`) in a separate process. That’s how we made the example films.

Use **[Blender MCP](https://github.com/ahujasid/mcp-for-blender)** when you want Iris to work in the scene you have open, especially if it has unsaved changes. Connect the bridge to your agent and tell Iris which scene to use. MCP can run Python too. The difference is which Blender session Iris can see. If the connection is missing, Iris will ask how to proceed.

## Try it with Iris

Start a fresh chat and select `blender-cinematographer` from your agent’s skills. In Codex, type `$blender-cinematographer` before your idea. This loads Iris up front. With automatic discovery, some hosts check local tools while they load the skill.

> Make me a Blender short about a wind-up bird that keeps falling asleep on the night shift.

**Iris** “What if the bird’s eyes close but its key keeps turning? Are we worried it’ll get caught or relieved it finally gets to sleep?”

**You** “Relieved. It’s been trying to stay awake for hours.”

**Iris** “Then I’d stay close. Its head sinks into its feathers, the key winds down, and one last tooth slips with a click. Animators call that little bit of movement after the body stops *follow-through*. Let’s see whether the click feels like a sigh or wakes the bird up again. Shall I try just that last beat?”

Try changing one detail. “The bird is trying to stay awake for someone. Keep the last click, but let it open one eye.” See how that changes the timing Iris suggests.

[Director's guide](docs/directors-guide.md) · [How we built it with Smithy](docs/built-with-toolsmith.md) · [Test the director](docs/testing.md) · [Build your first skill](https://docs.bmad-method.org/toolsmith/build-your-first-skill/)
