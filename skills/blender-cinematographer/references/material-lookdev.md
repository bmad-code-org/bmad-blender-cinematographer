# Diagnose hero surfaces under moving light

Use this for a material that carries the shot. Establish the actual scale, render engine, color management and closest view first. A grazing highlight can reveal a missing bevel, a tangent seam and a reflection problem in the same crop. Isolate them before changing the shader.

## Build a small controlled test

1. In a working copy freeze the camera at the hardest angle. Save a baseline crop at output pixel density. Include an edge, a flat area, a joint and some background. Keep the display transform fixed.
2. Temporarily simplify the surface. Move a long bright reflection card across it with a dark card adjacent. Check whether the highlight bends at a real lip and continues across smooth surfaces. If it breaks at a polygon boundary, correct normals and curvature first.
3. Sweep one material parameter at a time. For example, compare roughness 0.18, 0.34 and 0.52 on one finish under the same card. These are diagnostic trials. Choose the spread and contrast that explain the reference under the shot's actual light.
4. Restore the production light and motion. Inspect direct and grazing views, the fastest highlight and a quiet interval. Remove any layer that only contributes shimmer.

## Material decisions

| Intended finish | Blender construction | Diagnostic |
|---|---|---|
| Brushed bare metal | Metallic conductor, tangent field following the tool path, directional roughness and fine groove normals | Turn the tangent field a quarter turn in a duplicate. The elongated highlight should respond. Verify radial versus straight brushing at seams |
| Enamel over metal | Dielectric paint and a separate exposed conductor beneath chips. Keep primer distinct where visible | Worn spots reflect the room differently from intact paint. A shiny clear coat alone should not make the paint metallic |
| Painted wood | Dielectric paint over wood. Align grain to the cut piece. Expose a lighter, rougher edge at grips and impacts | Rotate the toy. Scratches remain attached and chips expose wood rather than chrome |
| Molded plastic | Show a plausible parting line, lip, wall and radius. Vary polish where fingers touch | Inspect the back edge against a dark flag. A rectangular reflection should narrow continuously around the corner |
| Polished stone | Establish slab-scale veining before pores. Maintain a broad reflected shape across color changes | Move the camera. The reflected subject should slide over fixed veins with convincing contact |
| Glass or liquid | Build thickness and consistent normals. Separate interfaces deliberately. Put a known shape behind the glass and cards to either side | Compare transmission, rim width and distortion. Check for duplicate walls, black bounces and a false liquid gap before changing tint |
| Woven cloth or felt | Form folds and compression first, weave at a stable scale and fibers only where they affect the profile | Compare a backlit silhouette with and without fuzz. Look for crawling threads during focus changes |

## Scale, color and ownership

Choose texture resolution from the most demanding visible patch. Along an axis-aligned edge, density in pixels per metre equals texture width times occupied U fraction divided by length in metres. A two-metre edge occupying half a 2048 map gets 512 pixels per metre.

If a 10 cm label fills 300 output pixels, its source footprint at that density is only about 51 pixels. Give it a dedicated decal or more UV area. For distorted islands compare both axes with a grid.

Use color-managed images for color, data interpretation for roughness, masks, normals and height. Confirm the normal map convention in raking light. Avoid putting a display-referred swatch directly into a linear socket. Anchor moving detail to UVs or a stable local space. Use real geometry for a changing outline and preserve quiet stretches between worn areas.

Before local edits inspect linked geometry, material slots, node groups and actions. Copy only the data that must diverge. A new material on a shared mesh slot can still change every instance. For temporary overrides capture all original owners and links before changing the first one, restore them on failure, and recheck an untouched sibling.
