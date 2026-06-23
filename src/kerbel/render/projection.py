from __future__ import annotations

from kerbel.math3d.vector import Vector3
from kerbel.render.camera import Camera

ProjectedPoint = tuple[int, int]

NEAR_PLANE = 0.1
FOCAL_LENGTH = 1.6


def project_point(point: Vector3, camera: Camera, width: int, height: int) -> ProjectedPoint | None:
    forward = (camera.target - camera.position).normalized()
    right = forward.cross(camera.up).normalized()
    up = right.cross(forward).normalized()

    relative = point - camera.position
    camera_x = relative.dot(right)
    camera_y = relative.dot(up)
    camera_z = relative.dot(forward)

    if camera_z <= NEAR_PLANE:
        return None

    aspect = width / max(height, 1)
    projected_x = (camera_x / camera_z) * FOCAL_LENGTH * aspect
    projected_y = (camera_y / camera_z) * FOCAL_LENGTH

    screen_x = int((width / 2) + (projected_x * width / 2))
    screen_y = int((height / 2) - (projected_y * height / 2))
    return screen_x, screen_y
