# MediaPipe Hands + OpenCV Demo (Tutorial Code)

This folder contains **tutorial code** used for HCI Milestone 1. The goal is to
demonstrate a running webcam example that detects a hand and overlays the
**21 hand landmarks** in real time, using **MediaPipe Hands** and **OpenCV**.

## Source / Attribution

This demo was created by following the **official MediaPipe Hands documentation**
for Python and adapting the example to show a simple on-screen label and a few
quality-of-life tweaks (window title, quit hotkey, etc.). The webcam access and
drawing are based on common **OpenCV** Python examples. The code is intentionally
small and heavily commented for instructional purposes.

> Instructor note: This is tutorial-based code, not original research. It is
> included to meet the “code created while following a tutorial” requirement.

## What the demo does

- Opens your webcam (`VideoCapture`) and processes frames with **MediaPipe Hands**.
- Draws hand **landmarks and connections** onto the live video.
- Computes a **very simple heuristic** and displays a label (`Open` vs `Closed-ish`).
- Press **`q`** to quit the demo.

## Install & Run

Create a virtual environment (recommended), install dependencies, then run:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate

pip install -r requirements.txt

python demo.py
```

If you have multiple cameras, change `CAMERA_INDEX` at the top of `demo.py`
to 0, 1, 2, etc.

## Files

- `demo.py` — the tutorial demo script
- `requirements.txt` — Python packages needed to run the demo
- `README.md` — this file

## License

This educational demo is provided for coursework use. MediaPipe and OpenCV are
licensed by their respective authors and projects; consult their licenses for details.
