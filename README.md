![Blender Cinematographer. Concept art for a night train stitching stars together.](docs/images/banner.png)

# Blender Cinematographer

**Made with [BMad Toolsmith](https://docs.bmad-method.org/toolsmith/toolsmith/), part of the [BMad v7 ecosystem](https://github.com/bmad-code-org/BMAD-METHOD).** [How Smithy helped us build and test a director](docs/built-with-toolsmith.md).

> “I want a little robot and a butterfly. Something that feels like a scene from an animated feature.”
>
> “Is he trying to catch it, or trying very hard to stay still so it won't leave?”

[![Stillness. A little workshop robot holds a glowing butterfly on one finger.](docs/images/shot-lab/Stillness-3.jpg)](examples/Stillness.mp4)

**[Watch Stillness](examples/Stillness.mp4)** · [Open the full frame](docs/images/shot-lab/Stillness-3.jpg) · [Download the Blender scene](examples/Stillness.blend)

That second idea gives the robot something to do with every part of his body. The hand stays still. The eyes follow the wings. Only after the butterfly lands does he dare to tilt his head a little further.

Blender Cinematographer is an Agent Skill for directing original 3D animation. Bring a vague idea, a finished brief or a shot that feels wrong. The director helps you find the moment, builds it in Blender and checks whether it reads in motion. If you want the expressive acting and polished lighting you love in a Pixar film, start by deciding what the audience should notice and feel.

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

For best results, pair **[Blender MCP](https://github.com/ahujasid/mcp-for-blender)** with [GPT‑6.3 Astra](https://openai.com/index/introducing-gpt-6-3-astra/), [Claude Opus 5.6](https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6) or the [latest Gemini Neon in Google Antigravity](https://antigravity.google/blog/gemini-4-neon-in-google-antigravity/). As newer models arrive, try one that can inspect images, use tools and carry your notes through several revisions. We recommend these as starting points. We haven’t ranked them against each other.

Install in a workspace with an agent that supports [Agent Skills](https://agentskills.io/).

```sh
npx skills add bmad-code-org/bmad-blender-cinematographer --skill blender-cinematographer
```

Or copy [the skill folder](skills/blender-cinematographer) into your agent's skills directory with its references, scripts and assets. Toolsmith is optional. You can plan in chat. To produce a shot, connect the community MCP bridge to [Blender](https://www.blender.org/download/) or use local Blender Python. We made the examples with the Python route.

In a fresh chat invoke `blender-cinematographer` and try this.

> A wind-up bird keeps falling asleep on the night shift. I know how it should feel but I don't know how to shoot it. Show me two ways it could end. Ask one question at a time. Wait before building.

[Director's guide](docs/directors-guide.md) · [How we built it with Smithy](docs/built-with-toolsmith.md) · [Test the director](docs/testing.md) · [Build your first skill](https://docs.bmad-method.org/toolsmith/build-your-first-skill/)
