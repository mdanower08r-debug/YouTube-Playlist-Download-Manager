## Playlist Download Manager v1.0.1

Standalone 64-bit Windows desktop build for Windows 10/11.

### What's updated
- The supplied blue download-folder logo is embedded as the Windows executable icon.
- The same icon is bundled with the app and applied to its desktop window.
- The application is rebuilt as a single-file, windowed executable.
- The embedded Windows icon resource was checked against the icon image used in the build.
- A SHA-256 checksum is included for integrity verification.

### Download
- `PlaylistDownloadManager.exe` — single-file Windows application.
- `PlaylistDownloadManager.exe.sha256` — SHA-256 checksum.

### Build
Produced on a GitHub-hosted Windows runner with Python 3.12 and PyInstaller. The source icon data is stored in `app_icon64_b64/`; the Windows workflow reconstructs `app_icon.ico` and uses it for both the executable resource and the application window.

### Security notice
This executable is unsigned. Some antivirus engines may flag packed or newly built PyInstaller applications. This is not evidence by itself of either malware or a false positive. Do not disable endpoint protection or bypass warnings to run it. Review antivirus findings independently.
