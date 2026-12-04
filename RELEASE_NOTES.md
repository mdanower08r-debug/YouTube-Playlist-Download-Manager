## Playlist Download Manager v1.0.2

Standalone 64-bit Windows desktop build for Windows 10/11.

### What's updated
- Audio thumbnail artwork is now normalized to exactly **1280 × 720 pixels (16:9)** before embedding.
- Non-16:9 artwork is fitted into the target canvas with black padding to preserve the whole image instead of cropping it square.
- The supplied blue download-folder logo remains embedded as the Windows executable icon and included for the app window.
- A SHA-256 checksum is included for integrity verification.

### Download
- `PlaylistDownloadManager.exe` — single-file Windows application.
- `PlaylistDownloadManager.exe.sha256` — SHA-256 checksum.

### Supported audio artwork
Embedded cover-art output applies to MP3, M4A, FLAC, and OPUS when the artwork checkbox is enabled. A mobile music player's own interface may still crop or letterbox artwork according to its design.

### Security notice
This executable is unsigned. Some antivirus engines may flag packed or newly built PyInstaller applications. This is not evidence by itself of either malware or a false positive. Do not disable endpoint protection or bypass warnings to run it. Review antivirus findings independently.
