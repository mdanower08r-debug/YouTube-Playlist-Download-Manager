# YouTube Playlist Download Manager

A Windows desktop application for managing video and playlist downloads.

## Download the Windows application

Open the [latest GitHub Release](https://github.com/mdanower08r-debug/YouTube-Playlist-Download-Manager/releases/latest) and download `PlaylistDownloadManager.exe`.

Target: Windows 10/11, 64-bit. The executable is packaged as a single file; a separate Python installation is not required.

## Interface theme

Version 1.0.3 introduces a futuristic dark interface with midnight-navy surfaces, cyan highlights, high-contrast text, dark queue and log panels, styled menus, tabs, fields and dropdowns. The existing downloader controls and behavior are preserved.

## Mobile music-player thumbnail artwork

When **Embed thumbnail as album cover** is enabled for MP3, M4A, FLAC, or OPUS downloads, the app converts the YouTube artwork to a JPEG canvas of exactly **1280 × 720 pixels (16:9)** before embedding it in the audio file.

The full thumbnail is preserved. Non-16:9 artwork is fitted inside the 16:9 canvas and padded with black bars rather than being cropped. A mobile music player may still crop or display embedded artwork differently depending on that player's own UI.

## Application icon

The blue download-folder logo supplied for this project is included in the Windows build. It is embedded as the executable's Windows icon and bundled for the app window icon. The source icon data is stored in `app_icon64_b64/` and reconstructed by the Windows build workflow.

## Build

GitHub Actions builds the application on a Windows runner:

1. Restore the base Python source from `source_parts/`.
2. Apply `apply_build_patch.py` for 1280 × 720 (16:9) audio artwork.
3. Apply `apply_dark_theme.py` for the midnight dark UI.
4. Restore the supplied Windows icon.
5. Install the application and packaging dependencies.
6. Build a single-file Windows executable with PyInstaller.
7. Generate a SHA-256 checksum and publish both files to GitHub Releases.

To start a new build, open **Actions → Build Windows executable → Run workflow**.

## Verify the download

The release includes `PlaylistDownloadManager.exe.sha256`. On Windows PowerShell, run:

```powershell
Get-FileHash .\PlaylistDownloadManager.exe -Algorithm SHA256
```

Compare the result with the hash in the checksum file.

## Security

This application is unsigned. New or packed PyInstaller applications can receive antivirus detections, but a small number of detections is not proof that a file is safe or malicious. Do not disable antivirus protection or bypass warnings to run the application. Review detections independently.
