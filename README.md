# ROI-Based Intelligent Surveillance and Alert System

A Python computer-vision project for monitoring user-defined regions of interest (ROIs) in video. The application combines object detection, tracking, temporal confirmation and optional pose estimation with event logging and a local dashboard.

## Features

- Draw and save named polygon regions on a video frame.
- Process a video file or webcam with YOLOv5 and optional ByteTrack tracking.
- Configure temporal confirmation, dwell thresholds and optional pose estimation.
- Record event metadata and evidence, with optional email and audible alerts.
- Explore events and ablation results in a Flask dashboard.

## Getting started

Python 3.10 is the version targeted by the pinned application dependencies. The commands below use PowerShell from the repository root.

~~~powershell
cd mpit
py -3.10 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pytest tests -q
~~~

The full installation includes PyTorch and MediaPipe and may take several minutes. The detector uses Torch Hub to load YOLOv5, so an internet connection may be needed on the first run even though weights are included. The pinned dependencies target Windows and CPU usage.

## Run the application

From `mpit/`, start with the included sample video and disable outgoing alerts for a demonstration.

~~~powershell
python phy.py --dry-run
~~~

On the first run, draw a region with left clicks, press **S** to save it, and press **Q** to continue. Right-click clears the current polygon. Use **N** to begin another region after saving. The application saves regions to `rois.json` in the working directory.

Other examples

~~~powershell
python phy.py --source 0 --dry-run
python phy.py --source "path\to\video.mp4" --dry-run
python phy.py --headless --dry-run
python phy.py --sim-time 22:00 --dry-run
python phy.py --demo --dry-run
~~~

Headless runs require a previously saved ROI file. Regions are stored in resized frame coordinates, so redraw them when switching to a source with a different aspect ratio or inference size. Press **Q** in the video window to quit.

## Dashboard and experiments

~~~powershell
python dashboard.py
python ablation.py --list
python ablation.py --profiles baseline full
python ablation.py --report
~~~

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) for the dashboard. Use `python dashboard.py --port 8080` to select another port. Ablation runs require saved regions and a usable video source. Use `--source` to select a different video. Reported event counts are observations and do not establish accuracy without ground-truth labels.

## Configuration and data

Edit `mpit/config.py` for feature flags, thresholds and paths. To enable email alerts, copy `.env.example` to `.env` inside `mpit/` and supply your own email settings. Use `--dry-run` to disable email and alarm playback.

Runtime files such as `events.db`, `evidence/`, `detected_photos/`, `rois.json` and demo recordings are generated locally and excluded from Git. Video and evidence can contain personal information. Use footage you are authorized to process and manage retention appropriately.

## Project layout

| Path | Purpose |
| --- | --- |
| `mpit/phy.py` | Video processing entry point |
| `mpit/config.py` | Settings and feature flags |
| `mpit/detector.py`, `tracker.py`, `pose_estimator.py` | Detection and tracking components |
| `mpit/roi_manager.py`, `confirmation.py`, `severity.py` | Region and event processing |
| `mpit/alerts.py`, `evidence.py`, `event_db.py` | Alerts, evidence and SQLite storage |
| `mpit/dashboard.py`, `ablation.py` | Dashboard and experiment runner |
| `mpit/tests/` | Unit tests |

## Testing

For unit tests alone, install the lightweight test dependencies from `mpit/`.

~~~powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
~~~

The tests do not require model weights or a camera. The GitHub Actions workflow runs the unit suite on Python 3.10. A full video demonstration additionally requires the application dependencies and a working model load.

The included diagrams and sample media are in `mpit/`. The older `project_guide.md`, `project_review.md` and user manual provide historical project context. Use this README for current setup commands.
