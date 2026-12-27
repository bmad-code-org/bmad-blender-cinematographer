# Shape depth, weather and practical lights

Choose where the viewer should see clearly. Keep a clean comparison frame. Add one atmospheric effect at a time and check the darkest moment, the strongest effect and the release. Use the same exposure and color transform. For moving shots include the longest and shortest paths through the effect.

## Night and local light

Draw a quick map of visible emitters, their receivers and a dark area to protect. Start with the practical that tells the story. A reading lamp should illuminate a book, the hand beside it and part of the table. Add a cooler window only where it separates an important edge. Keep enough ambient response to see what moves before the light turns on.

Compare the luminous surface, illumination and lens effect separately. A bright shade with a dark table needs incident light. A washed-out table and a blank shade need separate control of source appearance and illumination. When supplementing a glowing mesh with a hidden area or point light, count the mesh contribution too. Give independent emitters their own animation data. Scrub the frame before the cue to catch early glow or other objects sharing the material.

## Haze and shafts

Measure distance along the camera ray in world units. For a uniform medium use direct transmittance T = exp(−σd) to estimate a starting extinction coefficient. To retain half the direct light after 10 scene units, start near 0.069 per unit. At one tenth the path length, the same optical depth needs ten times the coefficient. Scattering, color, lighting and the node's density mapping affect the rendered contrast. Calibrate with a near and far card before trusting the number.

Use a bounded volume for a local shaft. Provide an actual opening, occluder and back or side light. If the beam paints the entire frame gray, shorten the path through foreground haze or move the source off axis. If the silhouette vanishes at the far end of a dolly, reduce density there before raising exposure. Keep the camera from crossing a visible volume boundary.

## Weather with a scale cue

| Cue | Make it physical | Check across frames |
|---|---|---|
| Rain at a window | Fix beads to glass coordinates. Let larger drops merge and leave paths. Separate exterior streaks from foreground beads | During a rack focus the beads stay on the pane. The figure behind it still reads when required |
| Wet pavement | Break roughness and water depth by slope and drainage. Reflect a source with a known position | Reflections move with the camera. Puddles remain fixed. Check grazing angles for missing offscreen sources |
| Dust in light | Backlight a sparse, bounded layer. Use depth to vary point size and defocus | Check for abrupt births at the frame edge and sparkling single pixels after denoising |
| Snow or drifting ash | Use a world-space wind field, varied fall rates and several depth layers | Near particles cross faster in screen space. Check for a visible repeating sheet or material swimming |
| Flash | Establish source direction, reflected light and recovery as separate beats | Compare the unlit frame, peak and return. Protect any simultaneous action from clipping |

For a rough motion-blur estimate, multiply screen travel per frame by the fraction of a frame the shutter is open. A drop moving 30 pixels per frame at half-frame exposure makes about a 15-pixel streak under constant velocity. Compare this to the smallest feature the audience must see. For noisy volumes, test a short moving crop with the volume disabled before spending samples on the whole scene.
