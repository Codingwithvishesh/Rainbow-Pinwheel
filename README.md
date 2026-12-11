# Rainbow Pinwheel

A growing rainbow pinwheel coded in pure Python. Black-filled arcs and tiny curls unfold into a wheel.

Part of the **100 Days of Code** series by **Coding with Vishesh** (@codingwithvishesh).

## Tech
turtle + colorsys

## Setup
pip install pillow numpy imageio imageio-ffmpeg

## Run
```bash
python main.py
```

## Video (auto-saved)
When the drawing finishes, a vertical 1080x1920 (9:16) video named **rainbow_pinwheel.mp4** is saved in this same folder, ready to upload as an Instagram Reel.
Recording makes the run take about a minute longer than normal. You can tune it inside `main.py`:
`recorder.start("rainbow_pinwheel", every=1)` where a bigger `every` means a shorter video, and `zoom=` makes the drawing bigger or smaller.

## How it works
Each round the turtle draws a bigger arc filled with black, so it hides what is behind it, then adds three small curls. The arcs keep growing and the color keeps shifting, so a rainbow pinwheel unfolds.

## Follow
Instagram: @codingwithvishesh
