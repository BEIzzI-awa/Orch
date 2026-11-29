from pathlib import Path
from shutil import copyfile

from PIL import Image, ImageDraw, ImageFilter


BUILD = Path(__file__).resolve().parent
BRAND = BUILD.parent / "assets" / "brand"
SUPERSAMPLE = 8
SMALL_SIZES = (16, 24, 32)
LARGE_SIZES = (48, 64, 128, 256)
PANEL = "#101320"
DOTS = (
    (8, 3.3, "#E07A55"),
    (3.3, 8, "#C9C3F0"),
    (8, 12.7, "#9B7BFF"),
    (12.7, 8, "#3E6FDB"),
)


def draw_icon(size: int) -> Image.Image:
    """Draw a high-contrast version of the master on a 16-unit grid."""
    pixels = size * SUPERSAMPLE
    scale = pixels / 16
    image = Image.new("RGBA", (pixels, pixels))
    draw = ImageDraw.Draw(image)

    def grid(*coordinates: float) -> tuple[int, ...]:
        return tuple(round(value * scale) for value in coordinates)

    def stroke(width: float) -> int:
        return max(1, round(width * scale))

    def dot(x: float, y: float, radius: float, fill: str) -> None:
        draw.ellipse(grid(x - radius, y - radius, x + radius, y + radius), fill=fill)

    draw.rounded_rectangle(
        grid(1, 1, 15, 15),
        radius=stroke(3.25),
        fill=PANEL,
        outline="#B88E5B" if size > 16 else None,
        width=stroke(0.45),
    )
    draw.arc(grid(3.3, 3.3, 12.7, 12.7), start=0, end=359, fill="#EFC58D", width=stroke(1.1))
    draw.line((grid(4.1, 11.9), grid(11.7, 4.3)), fill="#C79556", width=stroke(2.0))
    dot(4.1, 11.9, 1.0, "#C79556")
    dot(11.7, 4.3, 0.95, "#FFF3D4")
    draw.line((grid(4.7, 11.3), grid(11.7, 4.3)), fill="#FFF3D4", width=stroke(1.15))
    for x, y, color in DOTS:
        dot(x, y, 0.96, color)

    return image.resize((size, size), Image.Resampling.LANCZOS)


def scale_icon(master: Image.Image, size: int) -> Image.Image:
    resized = master.resize((size, size), Image.Resampling.LANCZOS)
    # Sharpen the artwork while preserving the resampled transparency.
    sharpened = resized.convert("RGB").filter(ImageFilter.UnsharpMask(radius=0.7, percent=55, threshold=2))
    sharpened.putalpha(resized.getchannel("A"))
    return sharpened


def wizard_side(master: Image.Image, width: int, height: int) -> Image.Image:
    scaled_height = round(master.height * width / master.width)
    if scaled_height > height:
        raise ValueError("The wizard artwork is too tall to fit without cropping.")
    artwork = master.resize((width, scaled_height), Image.Resampling.LANCZOS)
    top = (height - scaled_height) // 2
    panel = Image.new("RGB", (width, height))
    panel.paste(artwork, (0, top))

    for edge_y, padding, start_y, step in (
        (0, top, top - 1, -1),
        (scaled_height - 1, height - top - scaled_height, top + scaled_height, 1),
    ):
        edge = artwork.crop((0, edge_y, width, edge_y + 1))
        # Match the edge at the seam and blend out to its background color.
        corners = (edge.getpixel((0, 0)), edge.getpixel((width - 1, 0)))
        color = tuple((left + right) // 2 for left, right in zip(*corners))
        background = Image.new("RGB", edge.size, color)
        for offset in range(padding):
            amount = offset / max(1, padding - 1)
            panel.paste(Image.blend(edge, background, amount), (0, start_y + offset * step))
    return panel


def main() -> None:
    with Image.open(BRAND / "icon-master.png") as original:
        master = original.convert("RGBA")
    if master.width != master.height:
        raise ValueError("The icon master must be square.")
    frames = {size: draw_icon(size) for size in SMALL_SIZES}
    frames.update({size: scale_icon(master, size) for size in LARGE_SIZES})

    ico = BUILD / "orch.ico"
    frames[256].save(ico, sizes=[frame.size for frame in frames.values()],
                     append_images=[frames[size] for size in frames if size != 256])
    copyfile(ico, BRAND / "orch.ico")
    for size in (16, 32, 64, 256):
        frames[size].save(BRAND / f"icon-{size}.png")
    draw_icon(64).save(BRAND / "tray-base.png")

    with Image.open(BRAND / "wizard.png") as original:
        wizard = original.convert("RGB")
    wizard_side(wizard, 164, 314).save(BUILD / "wizard-side.bmp")
    wizard_side(wizard, 328, 628).save(BUILD / "wizard-side-2x.bmp")
    small = Image.new("RGB", (55, 58), PANEL)
    badge = scale_icon(master, 52)
    small.paste(badge, ((small.width - badge.width) // 2, (small.height - badge.height) // 2), badge)
    small.save(BUILD / "wizard-small.bmp")


if __name__ == "__main__":
    main()
