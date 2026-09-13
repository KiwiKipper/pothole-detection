"""Live GoPro webcam stream over USB into OpenCV.

Turns a wired GoPro into a webcam via its HTTP API (the camera exposes it on its own
USB network address), opens the UDP stream with OpenCV and shows frames. Early
experiment from the real-time idea; the project now processes recorded rides instead.
"""
import os
os.environ["OPENCV_FFMPEG_CAPTURE_OPTIONS"] = "fflags;nobuffer|flags;low_delay|probesize;32"
import cv2    

from ultralytics import YOLO        
from open_gopro import WiredGoPro
import requests
import time

#serial = 846
BASE = "http://172.28.146.51:8080"

# def get(path, **params):
#     r = requests.get(BASE + path, params=params, timeout=5)
#     r.raise_for_status()
#     return r.json() if r.text else {}

def get(path, **params):
    r = requests.get(BASE + path, params=params, timeout=5)
    print(f"  {r.status_code} {r.url}")
    print(f"  body: {r.text}")          # ← the actual reason
    r.raise_for_status()
    return r.json() if r.text else {}

def main():
    print(get("/gopro/version"))

    get("/gopro/camera/control/wired_usb", p=0)   # release USB control
    time.sleep(1)

    get("/gopro/webcam/start", port=8554)          # no res/fov yet
    time.sleep(2)
    print(get("/gopro/webcam/status"))             # want status 2

    #input("Press enter to stop...")
    #get("/gopro/webcam/stop")

    cap = cv2.VideoCapture("udp://0.0.0.0:8554", cv2.CAP_FFMPEG)
    cap.set(cv2.CAP_PROP_BUFFERSIZE, 1)

    if not cap.isOpened():
        print("Couldn't open stream")
        get("/gopro/webcam/stop")
        return

    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                continue                      # UDP drops packets, don't quit on one miss
            cv2.imshow("GoPro", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()
        get("/gopro/webcam/stop")


if __name__ == "__main__":
    main()


