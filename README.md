# AgriBot 2.0 — Plant Health & Irrigation Robot

> Co-authored paper on **[IEEE Xplore](https://ieeexplore.ieee.org/document/10896026/)** · Bachelor's Engineering Team Project (ML Model & Web Dashboard)

AgriBot 2.0 is a remote-controlled agricultural robot, powered by a Raspberry Pi, that combines computer vision and IoT sensing to monitor plant health, classify leaf diseases in real time, and control irrigation through a dual-server Flask web interface. The dashboard shows whether the soil is wet or dry; a person starts the pump with a button.

---

## Core Features

- **Dual-Port Flask Web Interface (`RaspberryPi/app.py`)**
  - **Port `8080`:** Real-time robot control dashboard with live OpenCV video streaming, GPIO motor control, soil moisture monitoring, and irrigation control.
  - **Port `8088`:** Leaf disease detection web app powered by a trained CNN (`model.h5`) classifying **Healthy**, **Powdery**, and **Rust** leaf conditions.
- **Hardware & IoT Integration (Raspberry Pi `GPIO.BOARD`)**
  - Motor driver control via pins `29`, `31`, `33`, `35`
  - Relay-controlled water pump on pin `7`
  - Soil moisture sensor input on pin `12`
- **Machine Learning Pipeline (`Model_Training.py`)**
  - Custom CNN trained with Keras `ImageDataGenerator` augmentation (zoom, flip, shear), achieving **87% validation accuracy** and exported to `model.h5`.

---

## Repository Structure

```text
AgriBot2.0/
├── AgriBot 2.0 .mp4        # Hardware & dashboard demonstration video
├── Model_Training.py       # CNN training pipeline with data augmentation
├── model.h5                # Pre-trained Keras leaf disease model
└── RaspberryPi/
    ├── app.py              # Dual-port Flask server (ports 8080 & 8088)
    ├── static/             # Frontend CSS/JS assets
    ├── templates/          # HTML dashboard templates
    └── about.txt           # Original Raspberry Pi setup notes
```

---

## Setup & Usage (Raspberry Pi)

1. Clone with [Git LFS](https://git-lfs.com) so the trained model is downloaded (about 140 MB):
   ```bash
   git lfs install
   git clone https://github.com/akashscherian/AgriBot2.0.git
   cd AgriBot2.0
   ```
2. Install dependencies:
   ```bash
   pip install flask tensorflow opencv-python pillow numpy RPi.GPIO
   ```
3. Run the Flask server from `RaspberryPi/`:
   ```bash
   cd RaspberryPi
   python app.py
   ```
4. Open the dashboards in your browser:
   - **Robot Control & Irrigation:** `http://<RPi_IP>:8080`
   - **Leaf Disease Detector:** `http://<RPi_IP>:8088`
