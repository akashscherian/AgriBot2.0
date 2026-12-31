# AgriBot 2.0

A remote-controlled Raspberry Pi robot for checking plants: you drive it from a web page, photograph leaves to spot disease, and start the water pump with a button.

**[Try it in the browser](https://akashscherian.github.io/akash-portfolio/#agribot)** (a simulation) · [Video of the real robot](AgriBot%202.0%20.mp4) · [Paper on IEEE Xplore](https://ieeexplore.ieee.org/document/10896026/)

This was a bachelor's team project. I worked on the ML model and the web dashboard, and co-authored the paper.

## How it works

`RaspberryPi/app.py` starts two Flask pages, both with live video from the camera:

- **Port 8080, robot control.** Buttons drive the motors and start the pump. Stop, or any drive button, switches the pump off again. Another button shows whether the soil sensor reads wet or dry. The reading is only displayed, so a person decides when to water.
- **Port 8088, leaf check.** It takes a photo and a neural network labels the leaf as healthy, powdery (mildew) or rust.

`Model_Training.py` trains the leaf model:

- Custom CNN trained with Keras `ImageDataGenerator` augmentation (zoom, flip, shear), achieving **87% validation accuracy** and exported to `model.h5`.

## Run it

You need a Raspberry Pi with a camera, and [Git LFS](https://git-lfs.com) for the model and the video (about 215 MB together).

```bash
git lfs install
git clone https://github.com/akashscherian/AgriBot2.0.git
cd AgriBot2.0
pip install flask tensorflow opencv-python pillow numpy RPi.GPIO
python RaspberryPi/app.py
```

Then open `http://<RPi_IP>:8080` to drive and `http://<RPi_IP>:8088` to check leaves.

| Part | Pin (board numbering) |
|---|---|
| Motor driver | 29, 31, 33, 35 |
| Pump relay | 7 |
| Soil moisture sensor | 12 |

## Limits

- The robot doesn't drive or water on its own.
- The pages have no login, so anyone on the same network can control it.
- The model always picks one of its three labels, even if there is no leaf in the photo.
- The training images aren't in this repo, so `Model_Training.py` needs your own `Dataset/` folder.
