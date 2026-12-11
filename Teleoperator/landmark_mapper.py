import math

FIXED_ORIENT = [0.0, 0.0, 0.0]  # tool pointing down (axis-angle, rad) — verify for your tool

IS_RUNNING_REAL = True

# this comes in after filter
def wrist_map_to_robot(d):

    rx = 0
    ry = 0
    rz = 0

    if IS_RUNNING_REAL:

        rx = d[0]
        ry = d[1]
        rz = d[2]

        min_dist = 0.15
        max_dist = 0.8

        dist_from_base = math.sqrt((rx*rx)+(ry*ry)+(rz*rz))
        if (dist_from_base >max_dist):
            rx = (rx / dist_from_base) * max_dist
            ry = (ry / dist_from_base) * max_dist
            rz = (rz / dist_from_base) * max_dist
        elif (dist_from_base < min_dist):
            rx = (rx / dist_from_base) * min_dist
            ry = (ry / dist_from_base) * min_dist
            rz = (rz / dist_from_base) * min_dist
    else:
        rx = d[0]
        ry = d[1]
        rz = d[2]

    return [-rz, rx, -ry, *FIXED_ORIENT]