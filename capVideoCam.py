import os
import cv2 as cv

def captureFromCam():

    cap = cv.VideoCapture(0)

    if not cap.isOpened():
        exit()

    while True:
        status, frame = cap.read()      #return types [bool, frameMatrix(mxnx3)]
        if not status: break
        cv.imshow('camFeed', frame)

        if cv.waitKey(1) == ord('q'): break

    cap.release()
    cv.destroyAllWindows()

if __name__ == '__main__':

    captureFromCam()