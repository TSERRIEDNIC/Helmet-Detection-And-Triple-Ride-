<div align="center">
  
# Helmet Detection & Triple Ride Detection

</div>

![Python](https://img.shields.io/badge/python-3.12-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## Project Description
This repository contains a bike violation detection system. It processes video frames using YOLOv8 to identify riders without helmets and triple rides, saving violation frames and logs locally. A Flask web dashboard displays violations with timestamps, vehicle info, and images.

---

## Key Features
- Detects riders without helmets.
- Detects triple rides.
- Saves violation frames locally in `violations/`.
- Web dashboard shows timestamps, vehicle info, and violation images.

---

## Demo

### Web Dashboard
![Dashboard Preview](screenshots/dashboard.png)  
*Detected violations with timestamps and vehicle info.*

### Violation Frames
![Violation Example](screenshots/violation_example.jpg)  
*Example frame saved when a violation occurs.*

---

## How It Works
1. Video is processed frame by frame using **OpenCV**.
2. YOLOv8 detects **bikes and helmets** in each frame.
3. Violations like `Without Helmet` or `Triple Ride` are flagged.
4. Each violation frame is saved in `violations/` and logged in `violations.json`.
5. Flask web app reads the JSON file and displays a **dashboard** for users to view all violations.

---

## Table of Contents
* [Installation](#installation)
* [Usage](#usage)
* [Folder Structure](#folder-structure)
* [Dependencies](#dependencies)

---

## Installation
1. Clone the repository:
```bash
git clone https://github.com/TSERRIEDNIC/Helmet-Detection-And-Triple-Ride-.git
cd Helmet-Detection-And-Triple-Ride-
```
2.Create a virtual environment (recommended):
```bash
python -m venv .venv
```

3.Activate the virtual environment:
```bash
Windows
.venv\Scripts\activate

Linux / MacOS:
source .venv/bin/activate
```
4.Install required packages:
```bash
pip install -r requirements.txt

```


## Usage

1.Run helmet & triple ride detection on video:
```bash
python helmet.py
```

2.Start the Flask web dashboard:
```bash
python app.py
```

3.Open your browser at:
```bash
http://127.0.0.1:5000/
```


4.Folder Structure

``` bash
Helmet-Detection-Project/
│
├─ helmet.py                  # Main detection script
├─ app.py                     # Flask web app
├─ templates/                 # HTML templates
│   └─ index.html
├─ static/                    # CSS & static files
│   └─ styles.css
├─ violations/                # Saved violation frames & JSON
│   └─ violations.json
├─ Weights/                   # YOLOv8 model weights
│   └─ best.pt
├─ screenshots/               # Demo screenshots for README
├─ requirements.txt
└─ README.md
````

## Dependencies

* Python 3.12+
* Python packages:
* opencv-python
* cvzone
* Flask
* ultralytics
* numpy
