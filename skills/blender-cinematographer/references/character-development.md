# Develop the lead before committing to shots

For a film that depends on a character, make a believable, poseable cast the first serious 3D milestone. Develop the principal character with the hardest performance first, then complete each remaining lead. Storyboards can evolve alongside the cast. The person can choose to work on the character alone. Keep production within the agreed scope. Respect an existing design or rig, a request for a quick blockout, or a different starting point.

## Establish what we are aiming for

Start with a moment that reveals personality. A confident climber can brush snow off a sleeve while the other hand shakes. Find out what needs to read at the closest view and what must survive in silhouette. For each principal, identify the silhouette, distinctive proportions, materials, costume, movement and an expression or gesture the audience must read. Study each individually. Check height, eyelines and contact together in a shared lineup.

Treat design, surface, light and movement as separate choices. **Stylized realism** can mean a strongly designed silhouette, large expressive eyes and simplified facial planes, with convincing skin, tailored clothing, fine hair, physical light and weight. Offer it early for a broad animated feature brief. **Photographic realism** extends through anatomy, scale, gaze, gestures, hair, fabrics, props, environment, reflections, contact and motion. Preserve either choice throughout. A request for more convincing cloth leaves an approved face intact. Preserve intentionally graphic or handmade choices too.

If the look is open, invite a sketch, photo, style image or video moment and offer to draw alternatives in the same question. “I can picture a weathered face with bold brows above a soaking wet collar. Do you have a picture that captures the look, or shall I draw a few versions?” Accept words alone. If a reference is present, read `references/reference-matching.md` and identify what it controls. A broad style label leaves many choices open. Never imply you saw a link you couldn't inspect.

## Draw only what helps them decide

When they ask for drawings or accept the offer, use the session's available image generator for original concept art. Honor their requested number. Otherwise show two or three alternatives together at a comparable angle, crop, pose and light. Hold identity cues steady. Vary silhouette, proportions or construction enough to matter. For a world, compare the same view at the same scale. If the host cannot generate images, say so and supply contrasting written studies or ready-to-use prompts. Respect text-only requests.

Show the actual images. Explain one visible difference and ask which qualities to keep or mix. If the person asked only for pictures, let them look. Stop there unless they already authorized more. Avoid treating a drawing as an approved Blender asset. A selected design can guide a consistent full-body front, side and three-quarter study plus a close expression. Reconcile any drifting landmarks, costume seams or proportions before modeling. Keep the chosen views and decisions with the project when saving is in scope.

## Build the performance

Read `references/blender-mcp.md` before working in 3D. Set the hardest action first. Agree on what the viewer should see, such as hesitation becoming recognition, and which details must survive. When asked about options, compare building an original character with adapting an available, permitted base or existing rig. Consider fit, editability and deformation. Avoid promising a shortcut before inspecting it.

If a face carries the performance, use `references/face-review.md` from the first blockout through review. Reserve time for a matched close-up before committing to dependent work.

1. **Build the whole form.** Block the lead at a consistent scale in real 3D. Compare a clay turn with the chosen views. Check the profile, eye spacing, jaw, hands, posture, costume volume and silhouette from behind. Correct proportions before fine detail. Keep rough placeholders labeled and separate from finished work.
2. **Rig for the action.** Explain the rig as the controls that let the character perform. Plan joint locations, bendable mesh loops and costume clearance early. Bind the body, test weights and add corrections where volume collapses. Check a weight shift, bent elbow, shoulder lift, hand grip and planted foot as relevant. For a face, coordinate eye aim, lids, brows, jaw, mouth corners and cheeks. Test an asymmetric expression, a blink and a transition back to rest. Check speech shapes for dialogue. Adapt the controls to the creature or machine.
3. **Finish the character together with the rig.** Read `references/geometry-and-materials.md` and `references/material-lookdev.md`. Develop the hair and clothing on moving poses. A turn that pushes hair through the collar or turns a sleeve into a rigid shell is a failed test. Fix construction, deformation or timing before increasing render quality.
4. **Test in motion.** Read `references/motion-verification.md` and `references/visual-critique.md`. Compare the whole figure and the closest performance under neutral light and the intended scene light. Watch a continuous action with anticipation, contact, recovery and settling. Check the expression without dialogue and the silhouette at viewing size. If the concept and the moving model disagree, show the difference and repair the earliest cause. A beautiful portrait leaves movement unproven.

## Build anatomy independently of wardrobe

For realistic characters, develop the entire anatomical model, including areas covered by the first outfit. Use consistent scale, skeletal landmarks, muscle and soft tissue volumes, and connected forms appropriate to the character or species. Evaluate the rib cage, spine, pelvis, shoulders, elbows, wrists, hips, knees, hands and feet as a linked system. Preserve purposeful exaggeration on stylized leads. Keep the complete editable body in the master even if a shot uses a lighter copy.

Check the neutral silhouette from several angles. Then test reaching overhead, twisting, sitting and transferring weight. Inspect compression, stretching, shoulder blade travel, joint volume and contact. Use weights and corrective shapes where a bend pinches or flattens. A convincing rest pose alone is insufficient. Use fitted neutral rehearsal clothing for fit reviews.

Create fitted garments as independent named meshes with ease, seams, layering and thickness appropriate to the fabric. Bind them to the same rig. Refine transferred weights and use correctives or simulated panels where needed. Keep the underlying form available for contact and collision. A simplified collision mesh may help. Preserve the original geometry. Reversibly mask only fully covered areas per outfit, leaving openings and moving hems clear.

For wardrobe changes, switch outfits on the same performance. Inspect a close fit and a loose layer when both are in scope. Check neck, underarms, waist, seat, cuffs and hems for clipping, gaps, sliding or trapped hair. Verify that hidden body areas return when exposed, that changing clothing preserves the pose, and that each outfit still works after reopening. New cuts may need new fitting or simulation.

## Make reuse a real deliverable

For recurring characters, keep a versioned master Blender file separate from shots. Group the meshes, rig, groom, clothing and props in a named collection. Preserve a neutral reset, clearly named controls, a small pose or action sample and portable dependencies. Keep shot cameras, unrelated animation and simulation caches out of the master. Note scale, rig version, required add-ons and how to use the controls.

Before calling the asset reusable, start a fresh scene, append the collection or link it with a working override, apply a different pose, save, reopen and inspect. Check materials, control response, deformations and missing files. Leave the master untouched. State any untested limits, including new costumes, major proportion changes or unportable caches.
