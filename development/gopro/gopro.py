import asyncio
import cv2                              # OpenCV, same as before
from ultralytics import YOLO        # the YOLO wrapper; loads .pt files and runs inference
from open_gopro import WiredGoPro



def open_camera():
    for i in range(5):                              # try camera indices 0,1,2,3,4
        cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)    # attempt to open the device at index i
        if cap.isOpened():                          # True if Windows handed us a working device
            ok, frame = cap.read()                  # try to actually pull one frame off it
            if ok:                                  # a device can open but still give nothing
                print(i, frame.shape)               # print index and (height, width, channels)
                return cap                          # keep this one open and hand it back
        cap.release()                               # didn't work out, release and try the next index
    print("open_camera(): failed to open cap")    
    return None


def use_model(model, cap):
    while True:                                 # loop forever, each pass handles one frame
        ok, frame = cap.read()                  # grab the next frame, ok=False means the grab failed

        if not ok:
            break

        results = model(frame, verbose=False)   # run detection on frame, vebose=False stops it printing a line per frame

        cv2.imshow("GoPro", results[0].plot())  # plot() draws boxes+labels onto a copy of the frame, imshow puts it in a window titled "GoPro"

        if cv2.waitKey(1) == ord("q"):          # wait 1ms for a keypress, ord("q") is the key code for q
            break

    cap.release()                               # hand the camera back to Windows
    cv2.destroyAllWindows()


def show_camera(cap):
    while True:                                 # loop forever, each pass handles one frame
        ok, frame = cap.read()                  # grab the next frame, ok=False means the grab failed

        if not ok:
            break

        cv2.imshow("GoPro", frame)

        if cv2.waitKey(1) == ord("q"):          # wait 1ms for a keypress (opencvs function for reading keyboard input), ord("q") is the key code for q
            break

    cap.release()                               # hand the camera back to Windows
    cv2.destroyAllWindows()



















async def open():
    gopro = WiredGoPro()
    await gopro.open()
    print("Yay! I'm connected via USB, opened, and ready to send / get data now!")



    




def main():
    #cap = open_camera()
    open()




if __name__ == "__main__":
    main()





