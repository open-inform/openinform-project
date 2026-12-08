"""Render the OpenInform launch title, overview, and captioned screen presentation."""

from pathlib import Path
import shutil
import subprocess

from PIL import Image, ImageDraw, ImageFont, ImageOps

ROOT = Path(__file__).resolve().parents[2]
ASSETS = ROOT / "docs" / "assets"
WORK = ROOT / "openinform" / "tests" / "fixtures" / "fixcaps" / "launch-demo" / "rendered"
FONT = "/System/Library/Fonts/Supplemental/Arial.ttf"
BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
BACKGROUND = "#0b1620"
TEXT = "#f2f7f7"
MUTED = "#d0e1e5"
ACCENT = "#55c7a5"


def font(size, bold=False):
    return ImageFont.truetype(BOLD if bold else FONT, size)


def title_card():
    image = Image.new("RGB", (1440, 900), BACKGROUND)
    draw = ImageDraw.Draw(image)
    draw.rounded_rectangle((90, 90, 1350, 810), radius=30, fill="#112532", outline="#2b4c58", width=2)
    links = [((1130, 300), point) for point in [(1220, 240), (1230, 340), (1130, 415), (1030, 250), (1020, 365)]]
    for start, end in links:
        draw.line((start, end), fill=ACCENT, width=4)
    for x, y in [(1130, 300)] + [end for _, end in links]:
        draw.ellipse((x - 14, y - 14, x + 14, y + 14), fill=ACCENT)
    draw.text((145, 175), "OpenInform", font=font(92, True), fill=TEXT)
    draw.text((150, 305), "Independent, self-hosted network control", font=font(40), fill=MUTED)
    draw.text((150, 390), "Switch + wireless controller", font=font(30), fill="#a6c3cd")
    draw.text((150, 440), "Optional NetBox inventory", font=font(30), fill="#a6c3cd")
    draw.rounded_rectangle((145, 550, 600, 620), radius=16, fill="#1b4c48")
    draw.text((175, 567), "0.1.1 | Initial technical release", font=font(27, True), fill="#e5f5ed")
    draw.text((150, 715), "DeviceSim demonstration - no physical device shown", font=font(28), fill=MUTED)
    image.save(ASSETS / "openinform-title.png", optimize=True)
    return image


def overview():
    image = Image.new("RGB", (1440, 900), BACKGROUND)
    draw = ImageDraw.Draw(image)
    draw.text((55, 35), "OpenInform", font=font(62, True), fill=TEXT)
    draw.text((58, 112), "Independent controller + optional NetBox inventory", font=font(30), fill=MUTED)
    for filename, x in [("controller-dashboard.png", 35), ("netbox-inventory.png", 735)]:
        screen = Image.open(ASSETS / filename).convert("RGB")
        screen = ImageOps.fit(screen, (670, 419), method=Image.Resampling.LANCZOS)
        image.paste(screen, (x, 195))
    draw.text((55, 655), "Synthetic DeviceSim adoption and provisioning", font=font(25, True), fill=ACCENT)
    draw.text((755, 655), "Read-only snapshots and manual synchronization", font=font(25, True), fill=ACCENT)
    draw.text((55, 725), "Captured model profiles only. Test exact hardware and firmware in isolation.", font=font(27), fill=MUTED)
    draw.text((55, 785), "Version 0.1.1 | Initial technical release", font=font(26), fill="#a6c3cd")
    image.save(ASSETS / "openinform-overview.png", optimize=True)


def caption_slide(source, destination, caption):
    image = Image.new("RGB", (1440, 900), BACKGROUND)
    screen = Image.open(ASSETS / source).convert("RGB")
    screen = ImageOps.contain(screen, (1440, 810), method=Image.Resampling.LANCZOS)
    image.paste(screen, ((1440 - screen.width) // 2, 0))
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 810, 1440, 900), fill="#112532")
    draw.text((45, 835), caption, font=font(28, True), fill=TEXT)
    image.save(destination, optimize=True)


def video(title):
    slides = [
        ("title.png", 8),
        ("dashboard.png", 14),
        ("models.png", 12),
        ("configuration.png", 11),
        ("netbox.png", 16),
        ("inventory.png", 9),
        ("closing.png", 5),
    ]
    title.save(WORK / "title.png")
    caption_slide("controller-dashboard.png", WORK / "dashboard.png", "Synthetic DeviceSim data - no physical device shown")
    caption_slide("controller-supported-models.png", WORK / "models.png", "Captured model profiles only; test exact hardware and firmware")
    caption_slide("controller-configuration.png", WORK / "configuration.png", "Generated configuration - evaluate in isolation with a recovery path")
    caption_slide("netbox-controller.png", WORK / "netbox.png", "Read-only inventory snapshots and manual synchronization")
    caption_slide("netbox-inventory.png", WORK / "inventory.png", "One simulated device synchronized and linked to an existing NetBox device")
    closing = title.copy()
    draw = ImageDraw.Draw(closing)
    draw.rectangle((120, 675, 1320, 790), fill="#112532")
    draw.text((150, 690), "Evaluate in isolation. Report exact versions and results.", font=font(28, True), fill=TEXT)
    draw.text((150, 740), "github.com/open-inform/openinform-project", font=font(27), fill=ACCENT)
    closing.save(WORK / "closing.png")

    concat = WORK / "demo.ffconcat"
    lines = ["ffconcat version 1.0"]
    for filename, duration in slides:
        lines.extend([f"file '{(WORK / filename).as_posix()}'", f"duration {duration}"])
    lines.append(f"file '{(WORK / slides[-1][0]).as_posix()}'")
    concat.write_text("\n".join(lines) + "\n", encoding="ascii")
    subprocess.run(
        [
            "ffmpeg", "-hide_banner", "-loglevel", "warning", "-y",
            "-f", "concat", "-safe", "0", "-i", str(concat),
            "-t", str(sum(duration for _, duration in slides)),
            "-vf", "fps=30,format=yuv420p", "-c:v", "libx264",
            "-preset", "medium", "-crf", "20", "-movflags", "+faststart",
            "-an", str(ASSETS / "openinform-demo.mp4"),
        ],
        check=True,
    )


def main():
    if shutil.which("ffmpeg") is None:
        raise SystemExit("ffmpeg is required")
    ASSETS.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)
    title = title_card()
    overview()
    video(title)


if __name__ == "__main__":
    main()
