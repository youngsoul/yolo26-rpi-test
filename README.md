# Raspberry PI with Ultralytics YOLO26

How to run YOLO26 on a Raspberry PI

## Ultralytics Docs

https://docs.ultralytics.com/guides/raspberry-pi/

This repo is working through the ultralytics docs on how to deploy a model to the raspberry pi.

## Raspberry PI

IP:  192.168.1.47
5G network

You should use Trixie or later version of RPI OS

* sudo apt update
* sudo apt install libcap-dev 

Install libcamera and picamera2 as part of the operating system.  Then when creating a virtual environment allow it to use the system level packages.

* sudo apt install python3-libcamera python3-picamera2

Install uv
* curl -LsSf https://astral.sh/uv/install.sh | sh

* uv init .
* uv venv --system-site-packages
* uv add ultralytics


## Mac OS
uv add ultralytics ncnn pnnx 