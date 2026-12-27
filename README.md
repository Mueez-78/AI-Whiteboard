# AI Virtual Whiteboard

Draw on a virtual whiteboard in the air using your index finger. The app tracks your hand through a webcam, paints strokes onto a transparent canvas, and overlays the result on the live video feed.

It is a single-file Python script built on [OpenCV](https://opencv.org/) and [MediaPipe Hands](https://ai.google.dev/edge/mediapipe/solutions/vision/hand_landmarker).

## How it works

1. OpenCV captures frames from the default webcam at 1280×720 and mirrors them so movement feels natural.
2. MediaPipe Hands returns 21 landmarks for one hand per frame.
3. The script compares fingertip and joint heights for the index, middle and ring fingers to decide which gesture you are making.
4. Depending on the gesture, it draws on, erases, or leaves a separate `canvas` array (a black image the same size as the frame).
5. The canvas is merged with the camera frame: any canvas pixel brighter than a grey level of 50 replaces the video pixel, and the rest of the video shows through.

## Gestures

| Gesture | Fingers raised | Action |
| --- | --- | --- |
| Draw | Index only | Draws a grey line that follows your fingertip |
| Hover | Index and middle | Lifts the pen and shows a selection bar between the two fingertips. Nothing is drawn |
| Erase | Index, middle and ring | Erases a wide area around your index fingertip |

The thumb and little finger are ignored. A finger counts as raised when its tip is higher in the image than its middle joint, so keep your hand upright and facing the camera.

## Keyboard controls

| Key | Action |
| --- | --- |
| `q` | Quit |
| `c` | Clear the whole canvas |

## Requirements

- A webcam
- A desktop environment that can open an OpenCV window
- Python 3.9 to 3.12 (the MediaPipe import and hand model were checked on 3.12; the webcam UI itself was not run)
- MediaPipe 0.10.21

The script uses `mp.solutions.hands`, the legacy MediaPipe API. Recent MediaPipe releases (0.10.30 and later, including 1.x) no longer include it, and `main.py` fails with `AttributeError: module 'mediapipe' has no attribute 'solutions'`. Pin MediaPipe to 0.10.21. Python 3.13 does not work, because 0.10.21 has no wheel for it.

## Installation

```bash
git clone https://github.com/Mueez-78/AI-Whiteboard.git
cd AI-Whiteboard
python3.12 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install "mediapipe==0.10.21" opencv-python numpy
```

The repository has no `requirements.txt` yet. MediaPipe also installs `opencv-contrib-python`, which provides the window functions the script needs. If `cv2.imshow` is missing on your system, install the non-headless `opencv-python`.

## Usage

```bash
python main.py
```

A window titled **AI Virtual Whiteboard** opens with your mirrored camera feed and the detected hand skeleton. Raise your index finger to start drawing.

## Configuration

There are no command-line options. The settings are plain variables in `main.py`:

| Variable | Default | Effect |
| --- | --- | --- |
| `cv2.VideoCapture(0)` | `0` | Camera index. Change it to use another webcam |
| `cap.set(3, 1280)`, `cap.set(4, 720)` | 1280×720 | Requested capture resolution |
| `max_num_hands` | `1` | Number of hands tracked |
| `min_detection_confidence` | `0.8` | Hand detection threshold |
| `draw_color` | `(150, 150, 150)` | Pen colour in BGR. Grey by default |
| `brush_thickness` | `15` | Pen width in pixels |
| `eraser_thickness` | `80` | Eraser width in pixels |

## Known limitations

- **Resolution is hard-coded.** The canvas is always 1280×720. If your camera does not provide that size, the frame and canvas will not match and OpenCV will raise a shape error.
- **Dark colours are not drawable.** A canvas pixel with a grey level of 50 or below is treated as empty. Colours darker than that will not show up, so a black pen is not possible with the current compositing.
- **Upright hands only.** Finger detection compares vertical positions, so a rotated or sideways hand is misread.
- **One camera, one hand.** There is no camera selection at runtime and no multi-hand support.
- **No saving.** Drawings exist only while the program runs. There is no export.
- **No pen colour or size controls.** The hover gesture shows a selection bar but does not select anything yet.

## Project layout

```
.
├── main.py       # the whole application
├── .gitignore    # ignores .venv/
└── README.md
```

## Licence

No licence file is included, so all rights are reserved by default. Add a `LICENSE` file if you want others to be able to use or modify the code.
