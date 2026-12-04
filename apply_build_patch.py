"""Apply the v1.0.2 mobile-player thumbnail changes to the bundled app source."""
import re
from pathlib import Path

source_path = Path("Download_Manager.py")
source = source_path.read_text(encoding="utf-8")

# Bump the app's visible About/version string without assuming which source
# package revision was originally archived.
source, version_count = re.subn(
    r'(?m)^APP_VERSION\s*=\s*["\'][^"\']+["\']$',
    'APP_VERSION = "1.0.2"',
    source,
)
if version_count != 1:
    print("Version-related source lines:")
    for line in source.splitlines():
        if "VERSION" in line.upper() or "Version " in line:
            print(line[:240])
    print("Thumbnail-related source lines:")
    for line in source.splitlines():
        if any(term in line.lower() for term in ("thumbnail", "postprocessor_args", "crop=", "square jpg")):
            print(line[:260])
    raise SystemExit(f"Expected one APP_VERSION assignment, found {version_count}")

# Clarify the dimensions in the audio artwork option.
new_label = 'text="Embed 1280 × 720 (16:9) thumbnail as album cover (mobile player)"'
old_label = r'text="Embed thumbnail as album cover[^"]*"'
source, label_count = re.subn(old_label, lambda _: new_label, source, count=1)
if label_count != 1 and new_label not in source:
    raise SystemExit(f"Expected the audio artwork checkbox label, found {label_count}")

# Replace the previous square center-crop with a fixed 16:9 canvas.
legacy_filter = "crop='min(iw,ih)':'min(iw,ih)'"
target_filter = (
    "scale=1280:720:force_original_aspect_ratio=decrease,"
    "pad=1280:720:(ow-iw)/2:(oh-ih)/2:color=black"
)
if legacy_filter in source:
    source = source.replace(legacy_filter, target_filter, 1)
elif target_filter not in source:
    raise SystemExit("Could not find the old square crop or the new 1280x720 filter.")

# Keep the source comment aligned with the actual behavior.
source = source.replace("square jpg", "1280x720 (16:9) JPEG")

if 'APP_VERSION = "1.0.2"' not in source:
    raise SystemExit("Version patch failed")
if target_filter not in source:
    raise SystemExit("Thumbnail filter missing after patch")
if legacy_filter in source:
    raise SystemExit("Legacy square-crop thumbnail logic remains")

source_path.write_text(source, encoding="utf-8", newline="")
print("Applied v1.0.2 patch: audio artwork is 1280x720 (16:9).")
