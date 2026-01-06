import math

def calculate_angle(a, b, c):
    """
    Calculate the angle (in degrees) at point b
    given three MediaPipe landmarks a, b, c.
    """

    a = (a.x, a.y)
    b = (b.x, b.y)
    c = (c.x, c.y)

    angle = abs(
        math.degrees(
            math.atan2(c[1] - b[1], c[0] - b[0]) -
            math.atan2(a[1] - b[1], a[0] - b[0])
        )
    )

    if angle > 180:
        angle = 360 - angle

    return angle
