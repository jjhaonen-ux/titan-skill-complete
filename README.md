# Titan – Video Editing & Promotional Montage Project

This video editing and montage project, Titan, was developed entirely by the DarkPs Organization.

Official links:
- GitHub: https://github.com/dark-ps
- Website: https://dark.ps
- Telegram: https://t.me/darku1

Developer: #𝙳𝙰𝚁𝙺

All project rights, ownership, and licensing belong exclusively to #𝙳𝙰𝚁𝙺, the original developer and owner. He retains full authority over the project's distribution, modification, licensing, and usage permissions, as well as the right to determine the terms under which the project may be used, redistributed, or developed further.

--------------------------------------------------

TECHNICAL SPECIFICATIONS

Duration: 61 seconds
Resolution: 1920x1080 (Full HD)
Frame rate: 30 FPS

REQUIREMENTS

- Python 3
- FFmpeg
- playwright
- numpy
- Chromium browser (Playwright)

INSTALLATION

pip install playwright numpy
playwright install chromium

EXECUTION COMMANDS

# Render the complete video
python3 t.py

# Generate audio only
python3 t.py --audio out.wav

# Generate specific still frames
python3 t.py --stills 1 2.5

# Re-capture the Titan UI
python3 c.py

OUTPUT

The full video is rendered to:
out/titan_promo.mp4

Still frames are saved in:
out/stills/

UI CAPTURE WORKFLOW

1. Place Titan's webui/static directory inside static/.
2. Run python3 c.py to re-capture the UI.
3. Copy the resulting clips into a/u/.
4. Copy each captured still frame (0001.jpg) into a/u/st/ using the appropriate filename.

PROJECT STRUCTURE

s.html       - Scene composition and structure
c.json       - Settings, texts, sound effects, and voice configuration
v/           - Voice assets
x/           - Sound effects (SFX)
m/           - Background music
m.wav        - Supported WAV music file
m.mp3        - Supported MP3 music file
a/           - Fonts and UI frames
a/u/         - Captured UI clips
a/u/st/      - Captured still images
static/      - Titan UI static assets
out/         - Rendered outputs

PROJECT DESCRIPTION

The project is designed to render the complete Titan promotional montage programmatically using Python, FFmpeg, and browser-based UI captures.

All project rights, ownership, and licensing remain exclusively with #𝙳𝙰𝚁𝙺.