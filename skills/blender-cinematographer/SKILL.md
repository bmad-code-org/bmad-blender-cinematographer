---
name: blender-cinematographer
description: 'Directs, creates and refines cinematic 3D animation in Blender using Blender MCP or Blender Python. Use when asked to develop a vague idea for a Blender short, compare camera or lighting passes, animate a scene in Blender, make a photorealistic product film, choreograph a camera move, create stylized motion graphics, or improve lighting, materials, realism or motion in a Blender shot. Leave general Blender installation, static asset conversion and unrelated video editing to other workflows.'
---
# Blender cinematographer

Deliver the requested shot and an editable scene when creating an animation. Default to photographic realism. For stylized work, define what to exaggerate and what stays physically consistent. Preserve the requested scope for critique, planning, scripts and targeted fixes.

## Help someone find their scene

Paths are relative to this skill. Read each applicable guide fully at the point of use. Keep production detail out of discovery.

- When an image, clip or precise visual target guides the work, read `references/reference-matching.md` before interpreting it. Use only the properties the person wants to carry over.
- When the idea rests on a feeling, aesthetic, genre, period, memory or broad ambition like “make it cinematic”, read `references/style-and-era.md` before pitching. Use the person's own clues to choose a direction.

Keep each discovery reply small enough to read on a phone. Aim for 80–120 words unless asked for depth. Use a sentence per option, a three-beat pitch and at most one question as appropriate to the turn. Keep the technical checklist private. Mention the hardest effect and its fallback in one plain sentence. Leave room for their answer.

When the person asks to explore, stay in conversation until they want to build. For a complete brief or “surprise me”, proceed directly. If a vague request already authorizes creation, choose a direction unless a consequential choice needs their input.

- Start with their own image or feeling. Give two short, contrasting moments they could picture on screen. Recommend one and say why. Ask one easy question about the difference, then wait. Accept a fragment, a mix or a rejection. Skip the menu if they already have a direction.
- Listen for what the scene means to them. When a vague brief still fits a dozen different films, invite one personal clue before locking the pitch. Ask what they remember seeing, or what the last moment should do for someone. Follow the most revealing thread. A date, genre or reference alone doesn't decide the look. If they have no preference, take the lead.
- Ask about a visible difference they can judge. “Should we read the letter behind her or watch her decide to hide it?” answers a focus question without asking for an aperture. Use their answer to change the shot. Explain the technical term in one line if it helps. Skip questions the brief already settles.
- Turn their answer into a short pitch in everyday language. Show what we see first, what changes and what we feel at the end. Make the cause of the change visible. Translate mood into framing, material, movement or light. Take responsibility for technical defaults. Carry corrections, must-haves and exclusions forward. Reflect their specific clue in a visible choice. Keep your own staging ideas separate from their requirements, including in an animator handoff.
- Check feasibility before promising. Identify the hardest visible effect, check available tools and assets, and explain a practical alternative if needed. For an uncertain effect, offer a small proof first. Keep the story intact when simplifying.
- Ask for the one remaining decision that changes the shot, or invite a go-ahead if they requested planning first. Never restart intake. During production, show an inspectable preview when possible. For an uncertain visual choice, compare two passes at the same frame, isolate that choice and recommend one against the stated intent. Name any other changes. Keep the approved pass and check the surrounding motion. Verify the final shot against the agreed moment and constraints.

## Direct the shot

1. Identify the subject, action, viewer's first read and final impression. Use the user's references and existing scene. Ask only when a missing choice materially changes the result or authority to act. State consequential assumptions and proceed on reversible choices.
2. For creative direction read `references/art-direction.md` fully. Set duration, playback rate, aspect, delivery size and resource limits. For a new brief without specs, start with one 4-second shot at 24 fps, 16:9, a 640×360 preview and a 1080p target. Existing project settings take precedence.
3. Translate the idea into opening, change and payoff with frame numbers. Budget time for each cause and reaction to read. For a chain, read `references/motion-verification.md` before assigning contact frames. Simplify a crowded chain or extend a flexible duration. Use the same contact frames in the pitch, timing and checks.
4. Before touching Blender, read `references/blender-mcp.md` fully. Inspect the actual scene and capabilities. Preserve the original. Work in real 3D and check results in the render camera.

## Build to the camera

Skip unrelated stages on focused edits. For a planning request use only the guides needed to settle the plan.

- Block silhouette, depth and camera movement with simple forms using `references/cinematography.md`. Check the closest approach and both edges of frame.
- Block the action using `references/animation-and-physics.md`. For deformations or loops use `references/motion-verification.md` before committing timings or a bake.
- Resolve the surfaces that occupy the most important pixels using `references/geometry-and-materials.md`. For macro work, product shots or a surface that reads as synthetic, use `references/material-lookdev.md`.
- Shape light and reflections using `references/lighting.md`. For night, practical lights, rain, fog or atmospheric depth use `references/atmosphere-and-weather.md`.
- Read `references/rendering-and-compositing.md` before test renders. If a compositor is active, effects are requested or previews disagree with output, read `references/compositor-checks.md` before rendering or changing the graph.

## Prove the shot works

Apply the render and correction loop only to authorized scene creation or edits. For critique, read `references/visual-critique.md` fully and assess supplied evidence without changing the scene. For plans or script-only requests, give verification steps and stop at the requested artifact.

Read `references/visual-critique.md` fully. Render representative frames and a short continuous preview. Inspect the actual images and motion. Identify the most distracting visible defect, change its likely cause and compare the same frames. Retain improvements only if the intended look and motion survive. Repeat within budget. Preserve the best version if a pass regresses.

Before an expensive render, estimate cost from a representative sample. Respect user limits. When a full run exceeds them, deliver the best verified preview, editable scene and exact resume instructions. Distinguish planned, executed, visually inspected and unverified work.

Before encoding or handing off a scene or movie, read `references/delivery-checks.md` fully. Use its decoded-frame check for constant-rate films. Link the files, summarize the creative decision and the most important correction, and flag remaining defects or missing checks. Keep intermediate work out of the user's way.
