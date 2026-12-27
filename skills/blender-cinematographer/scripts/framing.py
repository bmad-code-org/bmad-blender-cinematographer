# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Check one visible mesh's projected bounds in a saved Blender shot."""
import argparse
import json
import math
import sys


def check(args):
    import bpy
    from bpy_extras.object_utils import world_to_camera_view
    from mathutils import Vector

    s = bpy.context.scene
    obj = s.objects.get(args.object)
    if obj is None or obj.type != 'MESH':
        raise ValueError('Expected a mesh in the active scene')
    if not s.frame_start <= args.first <= args.last <= s.frame_end:
        raise ValueError('Expected an ordered range inside the shot')
    if s.render.use_border:
        raise ValueError('Full frame only')
    tight, small = (math.inf, None), (math.inf, None)
    depth = []
    scale = s.render.resolution_percentage / 100
    for frame in range(args.first, args.last + 1):
        s.frame_set(frame)
        graph = bpy.context.evaluated_depsgraph_get()
        mesh = obj.evaluated_get(graph)
        cam = s.camera and s.camera.evaluated_get(graph)
        if not cam or cam.data.type not in ('ORTHO', 'PERSP') or not mesh.data.vertices:
            raise ValueError(f'Need a perspective or orthographic camera and geometry at {frame}')
        points = [world_to_camera_view(s, cam, mesh.matrix_world @ Vector(v)) for v in mesh.bound_box]
        if any(not math.isfinite(t) for p in points for t in p):
            raise ValueError(f'Invalid projection at {frame}')
        if any(not cam.data.clip_start < p.z < cam.data.clip_end for p in points):
            depth.append(frame)
        x, y, _ = zip(*points)
        tight = min(tight, (min(min(x), min(y), 1-max(x), 1-max(y)), frame))
        small = min(small, (scale * min((max(x)-min(x))*s.render.resolution_x,
                                        (max(y)-min(y))*s.render.resolution_y), frame))
    return dict(object=args.object, frames=args.last-args.first+1,
                margin=tight[0], margin_frame=tight[1], min_side_px=small[0],
                size_frame=small[1], depth_clipped=depth,
                passed=not depth and tight[0]>=args.margin and small[0]>=args.pixels)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('object')
    parser.add_argument('first', type=int)
    parser.add_argument('last', type=int)
    parser.add_argument('--margin', type=float, default=0)
    parser.add_argument('--pixels', type=float, default=0)
    args = parser.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else None)
    try:
        if not 0 <= args.margin < .5 or not 0 <= args.pixels < math.inf:
            raise ValueError('Use a fractional margin in [0, .5) and nonnegative pixels')
        result = check(args)
    except Exception as error:
        print(json.dumps(dict(passed=False, error=str(error))))
        sys.exit(1)
    print(json.dumps(result))
    if not result['passed']:
        sys.exit(2)


if __name__ == '__main__':
    main()
