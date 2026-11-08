
from PIL import Image, ImageDraw
import math

# ==========================================
# HEAD GEOMETRY PRESETS
# Values represent half-width ratios.
# 1.0 = maximum half-width.
# ==========================================

HEAD_SHAPES = {

    "oval": {
        "profile": [0, .55, .85, 1.00, .82, .45, .20, 0]
    },

    "round": {
        "profile": [0, .65, .92, 1.00, .94, .72, .35, 0]
    },

    "square": {
        "profile": [0, .60, .90, .99, .98, .78, .40, 0]
    },

    "heart": {
        "profile": [0, .82, .96, .90, .72, .48, .23, 0]
    },

    "triangle": {
        "profile": [0, .43, .62, .80, .96, 1.00, .50, 0]
    },

    "long": {
        "profile": [0, .52, .78, .88, .76, .48, .22, 0]
    }
}

# Vertical positions of the anchor points.

PROFILE_Y = [
    .02,
    .12,
    .30,
    .52,
    .73,
    .90,
    .98,
    .99
]


# ==========================================
# BEZIER CONTROL POINT GENERATOR
# ==========================================

def create_bezier_controls(points):

    segments = []

    for i in range(len(points) - 1):

        p0 = points[i]
        p3 = points[i + 1]

        previous = points[max(0, i - 1)]
        following = points[min(len(points) - 1, i + 2)]

        if i == 0:
            # Horizontal tangent at top
            c1 = (
                p0[0] + (p3[0] - p0[0]) * .35,
                p0[1]
            )
        else:
            c1 = (
                p0[0] + (p3[0] - previous[0]) / 6,
                p0[1] + (p3[1] - previous[1]) / 6
            )

        if i == len(points) - 2:
            # Horizontal tangent at chin
            c2 = (
                p3[0] - (p3[0] - p0[0]) * .35,
                p3[1]
            )
        else:
            c2 = (
                p3[0] - (following[0] - p0[0]) / 6,
                p3[1] - (following[1] - p0[1]) / 6
            )

        segments.append((p0, c1, c2, p3))

    return segments


# ==========================================
# BEZIER CALCULATION
# ==========================================

def bezier_point(p0, p1, p2, p3, t):

    u = 1 - t

    x = (
        u**3 * p0[0]
        + 3 * u**2 * t * p1[0]
        + 3 * u * t**2 * p2[0]
        + t**3 * p3[0]
    )

    y = (
        u**3 * p0[1]
        + 3 * u**2 * t * p1[1]
        + 3 * u * t**2 * p2[1]
        + t**3 * p3[1]
    )

    return x, y


# ==========================================
# MAIN HEAD DRAWING FUNCTION
# ==========================================

def draw_head(
    draw,
    x,
    y,
    width,
    height,
    shape="oval",
    jaw_width=None,
    chin_width=None,
    stroke_width=4,
    rotation=0,
    outline="black",
    fill=None,
    samples=40
):

    if shape not in HEAD_SHAPES:
        raise ValueError("Invalid head shape")

    if width <= 0 or height <= 0:
        raise ValueError("Width and height must be positive")

    if jaw_width is not None and not 0 <= jaw_width <= width:
        raise ValueError("Invalid jaw width")

    if chin_width is not None and not 0 <= chin_width <= width:
        raise ValueError("Invalid chin width")

    profile = HEAD_SHAPES[shape]["profile"].copy()

    # Jaw and chin overrides.
    # Both are full horizontal widths.

    if jaw_width is not None:
        profile[4] = jaw_width / width

    if chin_width is not None:
        profile[6] = chin_width / width

    # Generate right-side anchor points.

    anchors = []

    for px, py in zip(profile, PROFILE_Y):

        px = min(1.0, max(0.0, px))

        anchors.append((
            x + px * width / 2,
            y + (py - .5) * height
        ))

    # Generate smooth curves.

    segments = create_bezier_controls(anchors)

    right_side = []

    for p0, c1, c2, p3 in segments:

        for step in range(samples):

            t = step / samples

            right_side.append(
                bezier_point(p0, c1, c2, p3, t)
            )

    right_side.append(anchors[-1])

    # Mirror the right side.

    left_side = [
        (2 * x - px, py)
        for px, py in reversed(right_side[1:-1])
    ]

    outline_points = right_side + left_side

    # Rotate around head centre.

    angle = math.radians(rotation)

    final_points = []

    for px, py in outline_points:

        dx = px - x
        dy = py - y

        rx = dx * math.cos(angle) - dy * math.sin(angle)
        ry = dx * math.sin(angle) + dy * math.cos(angle)

        final_points.append((rx + x, ry + y))

    # Draw filled shape if requested.

    if fill is not None:
        draw.polygon(final_points, fill=fill)

    # Draw outer boundary.

    draw.line(
        final_points + [final_points[0]],
        fill=outline,
        width=stroke_width,
        joint="curve"
    )


# ==========================================
# DEMO
# ==========================================

def main():

    SCALE = 2

    image = Image.new(
        "RGB",
        (1200 * SCALE, 900 * SCALE),
        "white"
    )

    draw = ImageDraw.Draw(image)

    positions = [
        (200, 230),
        (600, 230),
        (1000, 230),
        (200, 670),
        (600, 670),
        (1000, 670)
    ]

    for shape, (cx, cy) in zip(
        HEAD_SHAPES.keys(), positions
    ):

        draw_head(
            draw=draw,

            x=cx * SCALE,
            y=cy * SCALE,

            width=250 * SCALE,
            height=310 * SCALE,

            shape=shape,

            jaw_width=None,
            chin_width=None,

            stroke_width=4 * SCALE,

            rotation=0,

            outline="black",
            fill=None
        )

        draw.text(
            ((cx - 35) * SCALE, (cy + 180) * SCALE),
            shape.title(),
            fill="black"
        )

    # Antialiasing

    image = image.resize(
        (1200, 900),
        Image.Resampling.LANCZOS
    )

    image.save("head_shapes_v2.png")
    image.show()

    print("Head outlines generated!")
    print("Saved: head_shapes_v2.png")


if __name__ == "__main__":
    main()
