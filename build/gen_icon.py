from pathlib import Path

from PIL import Image, ImageDraw


SIZES = (16, 24, 32, 48, 64, 128, 256)
GRID = 24
SUPERSAMPLE = 8
PANEL = "#121620"
BORDER = "#323A4A"
INK = "#E8E6E1"
BRANCHES = ((13, 6, "#E07A55"), (18, 12, "#6E9BFF"), (13, 18, "#3FC8B4"))


def draw_icon(size: int) -> Image.Image:
    pixels = size * SUPERSAMPLE
    image = Image.new("RGBA", (pixels, pixels))
    draw = ImageDraw.Draw(image)

    def point(x: float, y: float) -> tuple[int, int]:
        return round(x * pixels / GRID), round(y * pixels / GRID)

    def circle(x: float, y: float, radius: float, color: str) -> None:
        draw.ellipse((point(x - radius, y - radius), point(x + radius, y + radius)), fill=color)

    if size > 16:
        draw.rounded_rectangle(
            (0, 0, pixels - 1, pixels - 1),
            radius=point(5, 0)[0],
            fill=PANEL,
            outline=BORDER,
            width=SUPERSAMPLE,
        )

    hub = (7, 12)
    line_width = max(SUPERSAMPLE, point(1.5, 0)[0])
    for x, y, _ in BRANCHES:
        draw.line((point(*hub), point(x, y)), fill=INK, width=line_width)
    circle(*hub, 2.35, INK)
    for x, y, color in BRANCHES:
        circle(x, y, 1.85, color)

    return image.resize((size, size), Image.Resampling.LANCZOS)


def main() -> None:
    frames = [draw_icon(size) for size in SIZES]
    frames[-1].save(
        Path(__file__).with_name("orch.ico"),
        format="ICO",
        sizes=[frame.size for frame in frames],
        append_images=frames[:-1],
    )


if __name__ == "__main__":
    main()
