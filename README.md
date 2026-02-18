# Driver Drowsiness Detection Alert System

A real-time, browser-based driver monitoring project built with Flask and OpenCV. The system detects face and eye activity from a live webcam stream and raises drowsiness alerts to improve road safety.

## BEST FEATURES (Professional Level)

### 1) Real-Time Face Detection
- Detects the driver's face using Haar Cascade.
- Draws a real-time rectangle around the detected face.

### 2) Real-Time Eye Detection
- Detects both eyes continuously.
- Works frame-by-frame in real time.
- Designed for high-speed processing.

### 3) Drowsiness Counter System
- If eyes are closed, the counter increases.
- If eyes are open, the counter resets.
- Counter-based logic helps prevent false alerts.

### 4) Alert System
When drowsiness is detected, the system triggers:
- Red warning text.
- Alarm sound (beep).
- Flashing screen border.
- Alert popup message.

### 5) Eye Status Indicator
Top-corner status indicator can display:
- EYES OPEN
- EYES CLOSED
- DROWSY

### 6) Live FPS Counter
Performance monitor displays:
- Frames per second (FPS).

### 7) Dashboard Panel
On-screen dashboard includes:
- Eye Status
- Drowsiness Level
- Alert Count
- System Running Status

### 8) Start / Stop Controls
Camera control actions:
- Start Camera
- Stop Camera

### 9) Clean Web Interface
- Runs directly in the browser.
- Modern UI layout.
- Responsive design for desktop and mobile.

## Professional UI Design

### Theme
Dark modern dashboard with gradient background:
- `#0f2027`
- `#203a43`
- `#2c5364`

### Suggested Layout
```text
--------------------------------------------------
| Driver Drowsiness Alert System                |
--------------------------------------------------

|   Live Camera Feed (Center Large Area)        |
|                                                |
|  ------------------------------------------    |
|  |                                          |  |
|  |         Live Webcam Stream               |  |
|  |                                          |  |
|  ------------------------------------------    |

--------------------------------------------------
|  Status Panel                                 |
|  Eye Status: OPEN / CLOSED                    |
|  Drowsiness Level: LOW / HIGH                 |
|  Alert Count: 2                               |
|  FPS: 24                                      |
--------------------------------------------------

[ Start Camera ]   [ Stop Camera ]
```

### UI Styling Targets
- Neon green status text.
- Red blinking alert states.
- Rounded cards and panel components.
- Smooth transitions and animations.
- Clean, high-readability typography.
- Cyber-security inspired visual theme.

## Alert Experience
When driver drowsiness is detected:
- Full interface border turns red.
- Large text appears: `DROWSINESS ALERT`.
- Alarm sound plays immediately.

## Optional Advanced UI Features
- Drowsiness progress bar.
- Alert history chart.
- Sleep timer detection.
- Alert counter graph.

## Tech Stack
- Python 3
- Flask
- OpenCV (`opencv-python`)
- NumPy
- HTML5 + CSS3

## Project Structure
```text
Driver_Drowsiness_Detection_FULL_WORKING_PROJECT/
|- app.py
|- requirements.txt
|- templates/
|  \- index.html
\- static/
   \- style.css
```

## Setup

### Windows (PowerShell)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### macOS/Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Run
```bash
python app.py
```
Then open:

```text
http://127.0.0.1:5000/
```

Allow camera access when prompted.

## Detection Flow (Core Logic)
1. Capture webcam frames.
2. Detect face region using Haar Cascade.
3. Detect eyes inside face region.
4. Increase drowsiness counter when eyes are not detected.
5. Reset counter when eyes are detected again.
6. Trigger alert once threshold is exceeded.

## Roadmap
- Add EAR (Eye Aspect Ratio) for more accurate blink and drowsiness scoring.
- Add audio alert and event logging module.
- Add confidence score and anti-false-positive calibration.
- Add analytics panel for long-session monitoring.
