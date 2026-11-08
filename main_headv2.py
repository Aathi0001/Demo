
from PIL import Image, ImageDraw, ImageFont
import math


# ==================================================
# 1. HEAD SHAPE DEFINITIONS
# ==================================================

# Each value is a half-width ratio.
# 0.0 = centre line
# 1.0 = maximum head width

PROFILE_Y = [
    0.00,
    0.08,
    0.22,
    0.42,
    0.60,
    0.76,
    0.90,
    0.97,
    1.00
]

HEAD_SHAPES = {

    "oval": {
        "name": "Oval",
        "profile": [
            0.00, 0.52, 0.82, 0.98, 1.00,
            0.91, 0.70, 0.38, 0.00
        ]
    },

    "round": {
        "name": "Round",
        "profile": [
            0.00, 0.60, 0.88, 1.00, 0.98,
            0.90, 0.70, 0.40, 0.00
        ]
    },

    "square": {
        "name": "Square",
        "profile": [
            0.00, 0.68, 0.92, 0.98, 1.00,
            0.98, 0.88, 0.58, 0.00
        ]
    },

    "heart": {
        "name": "Heart",
        "profile": [
            0.00, 0.72, 0.96, 1.00, 0.88,
            0.68, 0.43, 0.20, 0.00
        ]
    },

    "pear": {
        "name": "Pear / Triangle",
        "profile": [
            0.00, 0.42, 0.58, 0.72, 0.88,
            1.00, 0.95, 0.65, 0.00
        ]
    },

    "oblong": {
        "name": "Oblong / Long",
        "profile": [
            0.00, 0.50, 0.78, 0.90, 0.92,
            0.85, 0.65, 0.35, 0.00
        ]
    }
}


# ==================================================
# 2. BEZIER CONTROL POINT GENERATOR
# ==================================================

def create_bezier_controls(points, chin_curve=0.8):

    segments = []

    for i in range(len(points) - 1):

        p0 = points[i]
        p3 = points[i + 1]

        previous = points[max(0, i - 1)]
        following = points[min(len(points) - 1, i + 2)]

        # Top horizontal tangent
        if i == 0:

            c1 = (
                p0[0] + (p3[0] - p0[0]) * 0.35,
                p0[1]
            )

        else:

            c1 = (
                p0[0] + (p3[0] - previous[0]) / 6,
                p0[1] + (p3[1] - previous[1]) / 6
            )

        # Bottom horizontal tangent
        if i == len(points) - 2:

            factor = 0.15 + 0.45 * chin_curve

            c2 = (
                p3[0] - (p3[0] - p0[0]) * factor,
                p3[1]
            )

        else:

            c2 = (
                p3[0] - (following[0] - p0[0]) / 6,
                p3[1] - (following[1] - p0[1]) / 6
            )

        segments.append((p0, c1, c2, p3))

    return segments


# ==================================================
# 3. CUBIC BEZIER CALCULATION
# ==================================================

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


# ==================================================
# 4. MAIN HEAD DRAWING FUNCTION
# ==================================================

def draw_head(
    draw,

    x=500,
    y=400,

    width=300,
    height=380,

    shape="oval",

    forehead_width=None,
    cheek_width=None,
    jaw_width=None,
    chin_width=None,

    chin_curve=0.8,

    stroke_width=4,
    rotation=0,

    outline="black",
    fill=None,

    samples=40
):

    # Validate shape
    if shape not in HEAD_SHAPES:
        raise ValueError("Invalid head shape")

    if width <= 0 or height <= 0:
        raise ValueError("Width and height must be positive")

    if not 0 <= chin_curve <= 1:
        raise ValueError("chin_curve must be between 0 and 1")

    if stroke_width <= 0:
        raise ValueError("stroke_width must be positive")

    # Copy the selected shape
    profile = HEAD_SHAPES[shape]["profile"].copy()

    # Custom width controls.
    # All width inputs are full widths in pixels.

    custom_widths = {
        2: forehead_width,
        4: cheek_width,
        6: jaw_width,
        7: chin_width
    }

    for index, value in custom_widths.items():

        if value is not None:

            if not 0 <= value <= width:
                raise ValueError(
                    "Custom widths must be between 0 and head width"
                )

            profile[index] = value / width

    # Generate right-side anchor points

    anchors = []

    for px, py in zip(profile, PROFILE_Y):

        px = max(0, min(1, px))

        point_x = x + (px * width / 2)
        point_y = y + ((py - 0.5) * height)

        anchors.append((point_x, point_y))

    # Generate Bezier segments

    segments = create_bezier_controls(
        anchors,
        chin_curve
    )

    # Calculate right-side outline

    right_side = []

    for p0, c1, c2, p3 in segments:

        for step in range(samples):

            t = step / samples

            right_side.append(
                bezier_point(p0, c1, c2, p3, t)
            )

    right_side.append(anchors[-1])

    # Mirror the right side

    left_side = [
        (2 * x - px, py)
        for px, py in reversed(right_side[1:-1])
    ]

    outline_points = right_side + left_side

    # Rotate around the centre

    angle = math.radians(rotation)

    final_points = []

    for px, py in outline_points:

        dx = px - x
        dy = py - y

        rx = dx * math.cos(angle) - dy * math.sin(angle)
        ry = dx * math.sin(angle) + dy * math.cos(angle)

        final_points.append((x + rx, y + ry))

    # Draw fill if requested

    if fill is not None:

        draw.polygon(
            final_points,
            fill=fill
        )

    # Draw outer boundary

    draw.line(
        final_points + [final_points[0]],
        fill=outline,
        width=stroke_width,
        joint="curve"
    )

    return final_points


# ==================================================
# 5. PREVIEW ALL SIX HEAD SHAPES
# ==================================================

def main():

    SCALE = 2

    CANVAS_WIDTH = 1200
    CANVAS_HEIGHT = 900

    image = Image.new(
        "RGB",
        (
            CANVAS_WIDTH * SCALE,
            CANVAS_HEIGHT * SCALE
        ),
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

    try:

        font = ImageFont.truetype(
            "DejaVuSans.ttf",
            20 * SCALE
        )

    except OSError:

        font = ImageFont.load_default()

    # Generate six previews

    for shape, (cx, cy) in zip(
        HEAD_SHAPES.keys(),
        positions
    ):

        draw_head(
            draw=draw,

            x=cx * SCALE,
            y=cy * SCALE,

            width=250 * SCALE,
            height=310 * SCALE,

            shape=shape,

            stroke_width=4 * SCALE,

            rotation=0,

            outline="black",
            fill=None
        )

        label = HEAD_SHAPES[shape]["name"]

        draw.text(
            (
                (cx - 60) * SCALE,
                (cy + 185) * SCALE
            ),
            label,
            fill="black",
            font=font
        )

    # Antialiasing

    image = image.resize(
        (CANVAS_WIDTH, CANVAS_HEIGHT),
        Image.Resampling.LANCZOS
    )

    image.save("final_head_shapes.png")

    image.show()

    print("All six head shapes generated!")
    print("Saved: final_head_shapes.png")


# ==================================================
# 6. EXECUTION
# ==================================================

if __name__ == "__main__":
    main()
