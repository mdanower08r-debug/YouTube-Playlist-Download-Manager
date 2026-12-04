"""Apply the v1.0.2 mobile-player thumbnail changes to the bundled app source."""
from pathlib import Path

source_path = Path("Download_Manager.py")
source = source_path.read_text(encoding="utf-8")

replacements = (
    (
        'APP_VERSION = "1.0.0"',
        'APP_VERSION = "1.0.2"',
    ),
    (
        'text="Embed thumbnail as album cover (shows in your phone\'s music player)"',
        'text="Embed 1280 × 720 (16:9) thumbnail as album cover (mobile player)"',
    ),
    (
        "# convert YouTube's webp thumbnail to a square jpg so players show it nicely",
        "# Convert YouTube artwork to a consistent 1280x720 (16:9) JPEG for mobile players.\n"
        "                # Keep the entire source image visible; pad non-16:9 images rather than cropping them.",
    ),
    (
        '''                opts["postprocessor_args"] = {
                    "thumbnailsconvertor+ffmpeg_o": ["-vf", "crop='min(iw,ih)':'min(iw,ih)'", "-q:v", "2"]}''',
        '''                opts["postprocessor_args"] = {
                    "thumbnailsconvertor+ffmpeg_o": [
                        "-vf",
                        "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2:color=black",
                        "-q:v", "2",
                    ]}''',
    ),
)

for old, new in replacements:
    count = source.count(old)
    if count != 1:
        raise SystemExit(f"Expected exactly one occurrence to patch, found {count}: {old[:100]!r}")
    source = source.replace(old, new, 1)

if 'APP_VERSION = "1.0.2"' not in source:
    raise SystemExit("Version patch failed")
if "scale=1280:720:force_original_aspect_ratio=decrease" not in source:
    raise SystemExit("Thumbnail scale filter missing after patch")
if "crop='min(iw,ih)'" in source or "square jpg" in source:
    raise SystemExit("Legacy square-crop thumbnail logic remains")

source_path.write_text(source, encoding="utf-8", newline="")
print("Applied v1.0.2 patch: audio artwork is 1280x720 (16:9).")
