
from PIL import Image, ImageDraw, ImageFont
import math


# ==================================================
# 1. HEAD SHAPE DEFINITIONS
# ==================================================

PROFILE_Y = [
    0.00, 0.08, 0.22, 0.42, 0.60,
    0.76, 0.90, 0.97, 1.00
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
# 2. HEAD BEZIER CONTROL GENERATOR
# ==================================================

def create_bezier_controls(points, chin_curve=0.8):

    segments = []

    for i in range(len(points) - 1):

        p0 = points[i]
        p3 = points[i + 1]

        previous = points[max(0, i - 1)]
        following = points[min(len(points) - 1, i + 2)]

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
# 4. HEAD DRAWING FUNCTION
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

    if shape not in HEAD_SHAPES:
        raise ValueError("Invalid head shape")

    if width <= 0 or height <= 0:
        raise ValueError("Width and height must be positive")

    if not 0 <= chin_curve <= 1:
        raise ValueError("chin_curve must be between 0 and 1")

    if stroke_width <= 0:
        raise ValueError("stroke_width must be positive")

    profile = HEAD_SHAPES[shape]["profile"].copy()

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

    anchors = []

    for px, py in zip(profile, PROFILE_Y):

        px = max(0, min(1, px))

        point_x = x + px * width / 2
        point_y = y + (py - 0.5) * height

        anchors.append((point_x, point_y))

    segments = create_bezier_controls(anchors, chin_curve)

    right_side = []

    for p0, c1, c2, p3 in segments:

        for step in range(samples):

            t = step / samples

            right_side.append(
                bezier_point(p0, c1, c2, p3, t)
            )

    right_side.append(anchors[-1])

    left_side = [
        (2 * x - px, py)
        for px, py in reversed(right_side[1:-1])
    ]

    outline_points = right_side + left_side

    angle = math.radians(rotation)

    final_points = []

    for px, py in outline_points:

        dx = px - x
        dy = py - y

        rx = dx * math.cos(angle) - dy * math.sin(angle)
        ry = dx * math.sin(angle) + dy * math.cos(angle)

        final_points.append((x + rx, y + ry))

    if fill is not None:
        draw.polygon(final_points, fill=fill)

    draw.line(
        final_points + [final_points[0]],
        fill=outline,
        width=stroke_width,
        joint="curve"
    )

    return final_points


# ==================================================
# 5. EAR SHAPE DEFINITIONS
# ==================================================

# Coordinates are normalized.
# X: attachment side (left) to outer edge (right).
# Y: top to bottom.

EAR_SHAPES = {

    "oval": {
        "name": "Oval",
        "points": [
            (0.05, 0.08),
            (0.38, 0.00),
            (0.75, 0.12),
            (0.98, 0.40),
            (0.96, 0.72),
            (0.72, 0.96),
            (0.42, 1.00),
            (0.18, 0.82),
            (0.08, 0.52)
        ]
    },

    "round": {
        "name": "Round",
        "points": [
            (0.05, 0.20),
            (0.35, 0.00),
            (0.72, 0.08),
            (1.00, 0.38),
            (1.00, 0.68),
            (0.78, 0.94),
            (0.45, 1.00),
            (0.15, 0.82),
            (0.05, 0.50)
        ]
    },

    "pointed": {
        "name": "Pointed",
        "points": [
            (0.05, 0.18),
            (0.28, 0.08),
            (0.62, -0.08),
            (0.88, 0.18),
            (1.00, 0.48),
            (0.88, 0.78),
            (0.62, 0.98),
            (0.28, 1.00),
            (0.08, 0.72)
        ]
    },

    "long": {
        "name": "Long",
        "points": [
            (0.05, 0.04),
            (0.42, 0.00),
            (0.70, 0.12),
            (0.85, 0.40),
            (0.80, 0.72),
            (0.65, 0.98),
            (0.38, 1.00),
            (0.15, 0.78),
            (0.05, 0.45)
        ]
    },

    "broad": {
        "name": "Broad",
        "points": [
            (0.05, 0.22),
            (0.30, 0.02),
            (0.68, 0.02),
            (1.00, 0.28),
            (1.00, 0.65),
            (0.82, 0.92),
            (0.48, 1.00),
            (0.18, 0.82),
            (0.05, 0.50)
        ]
    },

    "simple": {
        "name": "Simple",
        "points": [
            (0.05, 0.12),
            (0.40, 0.00),
            (0.75, 0.18),
            (0.88, 0.45),
            (0.80, 0.72),
            (0.58, 0.94),
            (0.32, 0.96),
            (0.12, 0.75),
            (0.05, 0.45)
        ]
    }
}


# ==================================================
# 6. EAR CURVE GENERATOR
# ==================================================

def create_ear_curve(points, samples=16):

    result = []

    count = len(points)

    for i in range(count):

        p0 = points[i]
        p1 = points[(i + 1) % count]

        previous = points[(i - 1) % count]
        following = points[(i + 2) % count]

        c1 = (
            p0[0] + (p1[0] - previous[0]) / 6,
            p0[1] + (p1[1] - previous[1]) / 6
        )

        c2 = (
            p1[0] - (following[0] - p0[0]) / 6,
            p1[1] - (following[1] - p0[1]) / 6
        )

        for step in range(samples):

            t = step / samples

            result.append(
                bezier_point(p0, c1, c2, p1, t)
            )

    return result


# ==================================================
# 7. EAR DRAWING FUNCTION
# ==================================================

def draw_ear(
    draw,
    x,
    y,
    width=65,
    height=105,
    shape="oval",
    side="right",
    rotation=0,
    stroke_width=4,
    outline="black",
    fill=None,
    samples=16
):

    if shape not in EAR_SHAPES:
        raise ValueError("Invalid ear shape")

    if side not in ("left", "right"):
        raise ValueError("side must be left or right")

    if width <= 0 or height <= 0:
        raise ValueError("Ear dimensions must be positive")

    points = EAR_SHAPES[shape]["points"]

    # Convert normalized points to canvas coordinates.

    local_points = []

    for px, py in points:

        if side == "left":
            px = -px

        local_points.append((
            x + px * width,
            y + (py - 0.5) * height
        ))

    # Smooth closed Bezier contour.

    outline_points = create_ear_curve(
        local_points,
        samples
    )

    # Rotate around ear attachment position.

    angle = math.radians(rotation)

    final_points = []

    for px, py in outline_points:

        dx = px - x
        dy = py - y

        rx = dx * math.cos(angle) - dy * math.sin(angle)
        ry = dx * math.sin(angle) + dy * math.cos(angle)

        final_points.append((x + rx, y + ry))

    if fill is not None:
        draw.polygon(final_points, fill=fill)

    draw.line(
        final_points + [final_points[0]],
        fill=outline,
        width=stroke_width,
        joint="curve"
    )

    return final_points


# ==================================================
# 8. ATTACH EARS TO HEAD
# ==================================================

def draw_head_with_ears(
    draw,
    x,
    y,
    width,
    height,
    head_shape,
    ear_shape,
    ear_width=65,
    ear_height=105,
    stroke_width=4
):

    # Ear position relative to head dimensions.
    # The inner portion overlaps the head outline.

    ear_x_offset = width * 0.43
    ear_y_offset = height * 0.05

    ear_x_left = x - ear_x_offset
    ear_x_right = x + ear_x_offset

    ear_y = y + ear_y_offset

    # Draw ears FIRST so the head outline overlaps
    # the inner attachment edges.

    draw_ear(
        draw,
        x=ear_x_left,
        y=ear_y,
        width=ear_width,
        height=ear_height,
        shape=ear_shape,
        side="left",
        stroke_width=stroke_width
    )

    draw_ear(
        draw,
        x=ear_x_right,
        y=ear_y,
        width=ear_width,
        height=ear_height,
        shape=ear_shape,
        side="right",
        stroke_width=stroke_width
    )

    # Draw head after ears.

    draw_head(
        draw,
        x=x,
        y=y,
        width=width,
        height=height,
        shape=head_shape,
        stroke_width=stroke_width
    )


# ==================================================
# 9. PREVIEW SIX EAR TYPES ON THE SAME HEAD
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

    for ear_shape, (cx, cy) in zip(
        EAR_SHAPES.keys(),
        positions
    ):

        draw_head_with_ears(
            draw=draw,

            x=cx * SCALE,
            y=cy * SCALE,

            width=210 * SCALE,
            height=270 * SCALE,

            head_shape="oval",
            ear_shape=ear_shape,

            ear_width=55 * SCALE,
            ear_height=105 * SCALE,

            stroke_width=4 * SCALE
        )

        label = EAR_SHAPES[ear_shape]["name"]

        draw.text(
            (
                (cx - 50) * SCALE,
                (cy + 165) * SCALE
            ),
            label,
            fill="black",
            font=font
        )

    # Antialiasing.

    image = image.resize(
        (CANVAS_WIDTH, CANVAS_HEIGHT),
        Image.Resampling.LANCZOS
    )

    image.save("head_with_six_ear_types.png")
    image.show()

    print("Six head + ear previews generated!")
    print("Saved: head_with_six_ear_types.png")


if __name__ == "__main__":
    main()
