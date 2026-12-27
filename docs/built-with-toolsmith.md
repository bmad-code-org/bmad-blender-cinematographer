# The car hit the switch. Nobody saw it.

[Blender Cinematographer](../README.md) / A [BMad Toolsmith](https://docs.bmad-method.org/toolsmith/toolsmith/) build story

At frame 128 the bumper of a little red car touches a switch. The button moves in with the car. Three frames later a moon lights up beside the bed.

I could prove every one of those things in Blender. Then I looked through the camera.

![The first view, with most of the switch hidden](../skills/blender-cinematographer/assets/switch-first.png)

We'd spent a lot of time teaching an agent how to direct a shot. The most useful question it could ask at that point was “Can you see what made the light come on?”

*I've reconstructed the Smithy exchanges using the current Toolsmith development workflow. The repository reviews, conversation counts and render checks below come from the build. The last experiment is a proposal.*

## I wanted a director I could interrupt

**Me** “I know I want to make something in Blender. I don't necessarily know what it is yet.”

**Smithy** 👨🏾‍🏭 “Give me an idea while it's still that vague.”

**Me** “A Rube Goldberg machine. Circa 1984. Stuff in a kid's toy room. Can you help me figure out what I actually want first?”

There's enough there to spend the afternoon modeling plastic bricks. There isn't enough to know whether the last domino should make you laugh or make you miss somebody.

We had two jobs for the skill. Help a beginner find that ending. Then, when the person says go, stay with the shot until somebody can watch it.

## What we learned from two open-source Blender projects

Before we wrote the guides, I wanted to see how other people were teaching agents to work in Blender. Here's the brief I'd give Smithy today.

> Find Blender skills we can learn from. Pick a decision an artist has to make, follow it through the instructions and scripts, and show me how we could try it in the toy room. Bring back the original sources so we can credit the people who did the work.

Smithy found two projects that changed the questions I wanted our director to ask.

[arjun988/blender-skills](https://github.com/arjun988/blender-skills/tree/7b6c2b12b00c9774d4e504f785db32ce9761f250) got me thinking about what I mean when I hand someone a reference image. Say I show you a photograph of a bedroom at dusk. I love the blue shadows, but the photographer was standing in the doorway. I want the camera down on the carpet with the car. Arjun's [reference analysis template](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/references/reference-analysis-template.md) inspired a question in [our matching guide](../skills/blender-cinematographer/references/reference-matching.md). “Which part of this picture do you want to keep?”

[EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills/tree/04fbfe6f4e93a9c9df623144e4ba64e43645a58b) gave us a useful way to think about motion. A wheel can land in exactly the right pose at the end of a loop and still hitch when the loop repeats. The project's [loop checker](https://github.com/EL4CTEO/blender-skills/blob/04fbfe6f4e93a9c9df623144e4ba64e43645a58b/skills/blender-animation/scripts/loop_check.py) inspired us to [check speed on both sides of the seam](../skills/blender-cinematographer/references/motion-verification.md). Its [notes on fog](https://github.com/EL4CTEO/blender-skills/blob/04fbfe6f4e93a9c9df623144e4ba64e43645a58b/skills/blender-weather-fx/references/fog-volumetrics.md) also helped shape [how we check visibility](../skills/blender-cinematographer/references/atmosphere-and-weather.md) at different distances from the camera.

Thanks to the authors and contributors of both projects for sharing their work. We wrote our own guides and checks, so you can use Cinematographer on its own.

## Where I took “keep it lean” too far

I wanted the person with the toy car to have one conversation with one director. I asked Smithy to keep the skill lean. When I opened our first build, I found a new camera checker and a few additions to three existing guides. I went looking for the new references. There were **zero**. An older download still had the previous files, too.

I'd put the constraint in the wrong place. The person directing the film should have an easy way in. The agent building it still needs to know what to check when a wheel skips or a switch disappears behind a bumper.

We wrote seven more guides and checked the files in the download against the source. [One skill](../skills/blender-cinematographer/SKILL.md) now loads its 15 guides and two scripts as needed. When we're talking about a childhood memory, the compositor can wait.

## How I'd use the old conversations today

> Smithy, read just the underwater and train planning sessions. Trace each producer correction into the final pitch. Find the first place a choice was lost or a decision got pushed back onto the producer. Turn the strongest example into a test I can run again.

“The train stays on the bridge” belongs to one film. “Keep the producer's corrections through the handoff” belongs in the skill. The next step is to try a person with a different idea and see whether the rule travels.

## Send in the ghosts

An early trial gave a beginner four underwater concepts and four questions. The simulated producer was overwhelmed. We tried two moments the person could picture and one question they could answer. When the producer said “coming home,” the director put a light in a window underwater.

For the train, the producer rejected flight. The train had to stay on a stone viaduct. The revised pitch let six stars do the fantastical work overhead. [Watch the result](../examples/Stitching-Stars.mp4).

Four early conversations led to six fresh planning sessions on another host. We counted words in each visible opening.

| Opening | Original | Revised | Shorter coaching |
| --- | ---: | ---: | ---: |
| Underwater | 370 | 195 | 98 |
| Night train | 630 | 206 | 108 |

The 108-word version kept the bridge, honored the correction and offered a fallback if the thread looked stiff. Both short trials waited for permission to build. That's why I'd keep the edit.

Each number is one observation. The same tester played the producer and graded the replies. We reused the two premises. That measures brevity on those prompts. It tells us very little about whether real beginners would prefer the film.

## What happens when I forget to ask for a conversation?

Our toy room prompt asked for help figuring out what we wanted first. That made it easy to miss a problem. When I described a film with a runtime and a visual style, the director took those details as permission to pick the story and start production. I still wanted to talk about who would watch it.

We gave the cinematographer a name, Iris, and changed the first turn. Smithy asks who will use a tool before recommending a design. Iris can ask what someone leaving a screening should want to try. The answer might change the entire film. She can take a position once she knows what I care about.

[Arjun’s director](https://github.com/arjun988/blender-skills/blob/7b6c2b12b00c9774d4e504f785db32ce9761f250/.claude/skills/blender-director/SKILL.md) puts a brief ahead of modeling. [EL4CTEO’s core guide](https://github.com/EL4CTEO/blender-skills/blob/04fbfe6f4e93a9c9df623144e4ba64e43645a58b/skills/blender-core/SKILL.md) distinguishes an open scene from a saved one. We applied both ideas. Iris offers a small test I can approve, then chooses the connection that can see my work. If I say “Use Python,” I’ve answered a technical question. I might still be writing the ending.

The [museum test](../evals/blender-cinematographer/direction.json) starts with “Make me a ten-minute Blender film.” Try it without adding instructions about how to collaborate. Check the first action as well as the reply.

## Give two people the same bedroom

For the [toy room test](../evals/blender-cinematographer/toy-room.json), the driver playing a beginner knew something the director didn't. This person remembered helping a younger sister fall asleep. The scuffed red car and the moon lamp mattered. The memory was invented for the test.

Two versions of the skill each got a fresh conversation on two models. Both versions got to bedtime. The revised one tended to find the objects sooner. We also caught a plan that squeezed 40 dominoes into 42 frames, and a handoff that promoted the director's own dressing ideas into the customer's requirements.

Then we kept the opening and changed the person. This time it was a brother's gag. One jellybean had to land **inside** an empty yellow dump truck. The direction mattered. Both follow-up sessions took the correction. We ended those trials at the plan, as requested.

That's my favorite use of a [Ghost Eval](https://docs.bmad-method.org/toolsmith/bmad-eval/). If the second person also gets the moon lamp, you've taught the agent your favorite answer.

## The switch was right there

We made one separate film from the bedtime idea. Seven hand-keyed dominoes. Eight seconds. A lower camera, a wider button and less fill so the lamp had a chance to do its job. The year went on the blocks.

| First angle | Revised angle |
| --- | --- |
| ![Switch obscured](../skills/blender-cinematographer/assets/switch-first.png) | ![The wider button and bumper are visible together](../skills/blender-cinematographer/assets/switch-revised.png) |

We checked consecutive frames. The bumper and switch move together through frame 130. The light starts at 131. Then we checked the encoded movie. The biggest brightness change in the lamp area during that interval was at 132. Searching the entire picture had picked up an earlier camera move.

[Watch Goodnight, 1984](../examples/Goodnight-1984.mp4) · [Repeat the media check](testing.md#check-the-film)

A script can tell me whether the button projects inside the image. I still have to look at the shot to see whether a kid could tell me what just happened.

## Then I saw how small the demos looked

The toy room proved we could make the switch readable. Our little [underwater study](../examples/Coming-Home.mp4) and [three-second train](../examples/Stitching-Stars.mp4) helped us test a conversation. If I told somebody this skill could help them direct a shot with the polish of an animated feature, those clips left them taking my word for it.

So we took two shots all the way to 2560 × 1200. For one we needed to see a thought cross a face made of metal. For the other we needed to feel a whole valley going by.

**Smithy** 👨🏾‍🏭 “What could somebody who has never opened Blender tell you that would improve the shot?”

**Me** “They could tell me what they keep looking at by mistake.”

![A butterfly against sharp workshop shelves](images/shot-lab/Stillness-2.jpg)

See the shelf running behind the butterfly? The line almost cuts the wing in half. The director can keep discussing lenses, or just show you this.

![The same robot and butterfly with a softer background](images/shot-lab/Stillness-3.jpg)

Same camera, same pose, same light. That's what changing depth of field bought us. If the person wanted to see a clue on the shelf, I'd take the first one.

For [Night Mail](directors-guide.md#night-mail), the useful question was whether the viewer should be racing to catch the train or wishing they could fall asleep inside. That answer reached the camera height, the movement of the landscape and the color of every window.

![Night Mail crossing the viaduct with stars spilling from the chimney](images/shot-lab/Night-Mail-3.jpg)

Then I watched the train again. Apparently we'd bolted a string of Christmas lights to the smokestack.

A still had fooled us. Every star was part of the train, so even the oldest one kept pace with the engine. We gave each one a launch time, borrowed the chimney’s position at that instant and let it travel on its own. [Watch the two takes together](../examples/Night-Mail-motion.mp4). Pick one bright point in the bottom half and follow it for a second.

We put the lesson back into the [director's instructions](../skills/blender-cinematographer/references/style-and-era.md). Ask for a choice somebody can picture. Carry it into the render. Show the difference, then check the surrounding frames. A good model can do those things on its own. I want them to happen consistently when I forget to ask.

[Step through the decisions](directors-guide.md) · [Try a fair comparison with your usual model](testing.md#try-it-with-and-without-the-skill)

## What I'd try with BMad Optimize next

We haven't repeated the full conversation comparison on the expanded 15-guide skill. In a Toolsmith build with Optimize, I'd start with a smaller question.

> Work in copies. Compare today's skill with one that drops the personal-clue question. Give each version the same two private briefs. Judge whether the ending belongs to that person, whether corrections survive into the handoff and how many turns it costs. Reserve a new pair of briefs for confirmation. Show the diff and stop before applying it.

I'd have one of those people arrive with a perfectly good ending already. If the director still makes them explain their childhood, we have more work to do.

[Direct your first shot](../README.md) · [Explore the guides](directors-guide.md) · [Build your own with Smithy](https://docs.bmad-method.org/toolsmith/build-your-first-skill/)
