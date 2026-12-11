## Playlist Download Manager v1.0.3

Standalone 64-bit Windows desktop build for Windows 10/11.

### What's new
- **Futuristic dark interface:** midnight-navy backgrounds, layered dark panels, cyan highlights and improved contrast.
- Styled toolbar buttons, menus, labels, input fields, dropdowns, checkboxes, tabs, category sidebar, queue table, download-status panel, speed graph, log and status bar.
- Existing downloader controls and behavior are retained.
- The supplied blue download-folder logo remains embedded as the Windows executable icon.
- Audio thumbnail artwork remains exactly **1280 × 720 pixels (16:9)** when embedded.

### Download
- `PlaylistDownloadManager.exe` — single-file Windows application.
- `PlaylistDownloadManager.exe.sha256` — SHA-256 checksum.

### Build
Produced on a GitHub-hosted Windows runner with Python 3.12 and PyInstaller. The build applies the 16:9 artwork patch and the dark-theme patch before packaging.

### Security notice
This executable is unsigned. Some antivirus engines may flag packed or newly built PyInstaller applications. This is not evidence by itself of either malware or a false positive. Do not disable endpoint protection or bypass warnings to run it. Review antivirus findings independently.
