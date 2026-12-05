from pathlib import Path
import subprocess
import wave
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 900
OUT_W, OUT_H = 1280, 720
WORK = Path("tutorial_video_work")
WORK.mkdir(exist_ok=True)
OUT = Path("PlaylistDownloadManager_Tutorial.mp4")
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
NAVY = (12, 39, 77)
BLUE = (13, 104, 197)
TEXT = (20, 44, 72)
MUTED = (79, 102, 128)
WHITE = (255, 255, 255)
GREEN = (30, 162, 91)

def F(size, bold=False):
    return ImageFont.truetype(BOLD if bold else REG, size)

def rr(draw, box, radius, fill, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)

def wrap(draw, text, f, width):
    lines, line = [], ""
    for word in text.split():
        test = word if not line else line + " " + word
        if draw.textbbox((0, 0), test, font=f)[2] <= width:
            line = test
        else:
            if line: lines.append(line)
            line = word
    if line: lines.append(line)
    return lines

def draw_text_block(draw, x, y, text, f, color, width, gap=10):
    for line in wrap(draw, text, f, width):
        draw.text((x, y), line, font=f, fill=color)
        y += f.size + gap
    return y

def render_slide(step, title, subtitle, bullets, panel_title, panel_lines, caption, path):
    im = Image.new("RGB", (W, H), (231, 241, 253))
    d = ImageDraw.Draw(im)
    # soft background and header
    d.ellipse((1230, -240, 1830, 360), fill=(218, 235, 253))
    d.ellipse((-220, 690, 270, 1180), fill=(221, 238, 255))
    d.rectangle((0, 0, W, 160), fill=NAVY)
    logo = Image.open("app_icon.ico").convert("RGBA")
    logo.thumbnail((105, 105), Image.Resampling.LANCZOS)
    im.paste(logo, (45, 26), logo)
    d = ImageDraw.Draw(im)
    d.text((185, 32), "PLAYLIST DOWNLOAD MANAGER", font=F(23, True), fill=(175, 211, 249))
    d.text((185, 72), title, font=F(39, True), fill=WHITE)
    rr(d, (1330, 52, 1535, 108), 26, (25, 84, 147))
    d.text((1432, 80), "QUICK START" if step == 0 else f"STEP {step} OF 6",
           font=F(17, True), fill=WHITE, anchor="mm")

    # instruction card
    rr(d, (48, 194, 720, 748), 24, WHITE, (205, 222, 241), 2)
    if step:
        d.ellipse((82, 226, 150, 294), fill=BLUE)
        d.text((116, 260), str(step), font=F(39, True), fill=WHITE, anchor="mm")
        d.text((174, 244), f"STEP {step}", font=F(17, True), fill=BLUE)
    else:
        d.text((82, 244), "WELCOME", font=F(20, True), fill=BLUE)
    d.text((82, 325), subtitle, font=F(26, True), fill=NAVY)
    y = 392
    for item in bullets:
        d.ellipse((88, y+8, 103, y+23), fill=BLUE)
        y = draw_text_block(d, 126, y, item, F(20), TEXT, 540, 8) + 22

    # simplified UI mockup
    rr(d, (758, 194, 1552, 748), 24, WHITE, (205, 222, 241), 2)
    d.text((800, 226), "APP WALKTHROUGH", font=F(17, True), fill=BLUE)
    rr(d, (790, 278, 1520, 700), 15, (250, 252, 255), (174, 195, 220), 2)
    rr(d, (790, 278, 1520, 330), 15, (237, 244, 252))
    d.rectangle((790, 310, 1520, 330), fill=(237, 244, 252))
    d.text((815, 293), panel_title, font=F(20, True), fill=TEXT)
    yy = 356
    for line in panel_lines:
        if line.startswith("[button]"):
            label = line.replace("[button]", "", 1)
            rr(d, (820, yy, 1080, yy+46), 10, BLUE)
            d.text((950, yy+23), label, font=F(17, True), fill=WHITE, anchor="mm")
            yy += 66
        elif line.startswith("[green]"):
            label = line.replace("[green]", "", 1)
            rr(d, (820, yy, 1080, yy+46), 10, GREEN)
            d.text((950, yy+23), label, font=F(17, True), fill=WHITE, anchor="mm")
            yy += 66
        else:
            rr(d, (820, yy, 1488, yy+48), 9, WHITE, (204, 217, 233), 2)
            d.text((840, yy+13), line, font=F(17), fill=TEXT)
            yy += 62

    # voiceover caption
    rr(d, (48, 778, 1552, 866), 18, NAVY)
    d.text((78, 795), "NARRATION", font=F(14, True), fill=(121, 199, 255))
    draw_text_block(d, 232, 796, caption, F(17), WHITE, 1270, 3)
    d.rounded_rectangle((48, 880, 1552, 891), radius=5, fill=(188, 211, 238))
    if step:
        d.rounded_rectangle((48, 880, 48 + int(1504*step/6), 891), radius=5, fill=BLUE)
    else:
        d.rounded_rectangle((48, 880, 210, 891), radius=5, fill=BLUE)
    im.save(path)

scenes = [
    (0, "Your quick-start video guide", "Videos, playlists and music — one simple workflow",
     ["Add YouTube video or playlist URLs.", "Choose audio or video format and quality.", "Save your files and optionally add mobile-ready music cover art."],
     "Playlist Download Manager", ["Add URLs • choose options • start the queue"],
     "Welcome. This guide shows you how to add YouTube video or playlist links, choose audio or video settings, select a save folder, enable optional music cover art, and run your download queue."),
    (1, "Open the application", "Launch the Windows desktop app",
     ["Double-click PlaylistDownloadManager.exe.", "The main window opens with your download queue and toolbar.", "Use Add URL, Start, Stop and Open folder to manage downloads."],
     "Main window", ["[button]＋ Add URL", "[green]▶ Start", "Queue • Title • Type • Progress • Status"],
     "First, open the application. Double-click PlaylistDownloadManager dot exe. The main window shows your download queue and toolbar. Use Add URL to add content, Start to run the queue, and Open folder to view saved files."),
    (2, "Add a video or playlist", "Paste one or more links",
     ["Click Add URL and paste video or playlist links — one URL per line.", "Use Load .txt to import a text file containing links.", "Playlist items is optional: enter a range such as 1-10, then click OK."],
     "Add URL", ["Paste playlist or video URLs (one per line):", "https://www.youtube.com/watch?v=VIDEO_ID", "Playlist items (optional): 1-10", "[button]OK"],
     "Next, click Add URL. Paste one or more YouTube video or playlist addresses, with each URL on its own line. You can also load a text file. For a playlist, the optional Playlist items field lets you choose entries such as one through ten. Click OK to add the items to the queue."),
    (3, "Choose audio or video", "Select the format and quality",
     ["Set Type to Audio or Video.", "Audio formats: MP3, M4A, FLAC, WAV, OPUS and AAC. Bitrates: 128, 192, 256 or 320 kbps.", "Video formats: MP4, MKV and WEBM. Choose Best or a resolution up to 2160p."],
     "Download options", ["Save to: C:\\Users\\You\\Music", "Type: Audio", "Format: MP3", "Bitrate (kbps): 320"],
     "Now choose what you want to download. Set Type to Audio or Video, then select a format and quality. Audio formats include MP3, M4A, FLAC, WAV, OPUS and AAC, with bitrate options from 128 to 320 kilobits per second. Video formats include MP4, MKV and WEBM, with Best or a resolution up to 2160p."),
    (4, "Choose where files are saved", "Set the output folder and optional settings",
     ["Use Save to and Browse to pick your destination folder.", "Optional: Skip already downloaded and Folder per playlist.", "If YouTube requests sign-in, choose the browser under Use browser cookies."],
     "Optional settings", ["Save to: choose your destination folder", "✓ Skip already downloaded", "✓ Folder per playlist", "Use browser cookies: None / Firefox / Edge / Chrome / Brave"],
     "Choose a destination using Save to or Browse. You can enable Skip already downloaded to avoid duplicates, or Folder per playlist to keep downloads organized. Use browser cookies only when YouTube asks you to sign in, and select the browser where you are already signed in."),
    (5, "Enable music cover art", "Optional 16:9 artwork for supported audio",
     ["For MP3, M4A, FLAC or OPUS, tick Embed thumbnail as album cover.", "Version 1.0.2 prepares artwork at exactly 1280 × 720 pixels — a 16:9 canvas.", "The whole image is preserved; non-16:9 art is padded rather than square-cropped."],
     "Mobile music cover art", ["✓ Embed thumbnail as album cover", "1280 × 720 pixels", "16:9 aspect ratio", "Music players may still crop art in their own interface"],
     "For music downloads, enable Embed thumbnail as album cover. This option applies to MP3, M4A, FLAC and OPUS. Version 1.0.2 prepares a 1280 by 720 pixel sixteen-by-nine image. The full artwork is preserved, with padding when needed rather than a square crop. A mobile player may still crop artwork in its own display."),
    (6, "Start and monitor downloads", "Run the queue and find your files",
     ["Click Start to begin the queue. Track each item in the download list and log.", "Use Stop if you need to halt the active queue.", "When finished, click Open folder to find your downloaded files."],
     "Download queue", ["Example download • Audio • MP3", "Progress: 72%", "[green]▶ Start", "[button]📁 Open folder"],
     "Finally, click Start to run your download queue. Follow each item and the log to see progress and status. Use Stop if you need to halt the queue. When downloads finish, click Open folder to find your files. Only download content you own or have permission to download. Thanks for watching.")
]

images, audios = [], []
for i, sc in enumerate(scenes):
    frame = WORK / f"scene_{i:02d}.png"
    wav = WORK / f"speech_{i:02d}.wav"
    padded = WORK / f"speech_padded_{i:02d}.wav"
    render_slide(sc[0], sc[1], sc[2], sc[3], sc[4], sc[5], sc[6], frame)
    subprocess.run(["espeak", "-v", "en-us", "-s", "148", "-a", "175", "-w", str(wav), sc[6]], check=True)
    with wave.open(str(wav), "rb") as wf:
        seconds = wf.getnframes() / wf.getframerate()
    duration = seconds + 1.35
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-af", "apad=pad_dur=1.35",
                    "-t", f"{duration:.3f}", "-acodec", "pcm_s16le", str(padded)], check=True)
    images.append((frame, duration))
    audios.append(padded)

manifest = WORK / "images.txt"
manifest.write_text("".join(f"file '{p.resolve()}'\nduration {d:.3f}\n" for p,d in images)
                    + f"file '{images[-1][0].resolve()}'\n", encoding="utf-8")
audio_manifest = WORK / "audio.txt"
audio_manifest.write_text("".join(f"file '{p.resolve()}'\n" for p in audios), encoding="utf-8")
video_only = WORK / "video_only.mp4"
voiceover = WORK / "voiceover.wav"

subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(manifest),
                "-vf", f"fps=3,scale={OUT_W}:{OUT_H}:flags=lanczos,format=yuv420p",
                "-r", "3", "-c:v", "libx264", "-preset", "ultrafast", "-tune", "stillimage",
                "-crf", "27", "-threads", "2", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                str(video_only)], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(audio_manifest),
                "-c:a", "pcm_s16le", str(voiceover)], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(video_only), "-i", str(voiceover),
                "-map", "0:v:0", "-map", "1:a:0", "-c:v", "copy", "-c:a", "aac", "-b:a", "128k",
                "-shortest", "-movflags", "+faststart", str(OUT)], check=True)
probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "format=duration,size:stream=codec_name,width,height,r_frame_rate,sample_rate,channels",
                        "-of", "json", str(OUT)], check=True, capture_output=True, text=True)
print(probe.stdout)
print(f"Created {OUT} ({OUT.stat().st_size/1024/1024:.2f} MiB)")
