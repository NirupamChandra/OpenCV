import os
import cv2 as cv

ROOT = os.getcwd()

def readVidFile():

    vidPath = os.path.join(ROOT, 'demoVids/scenery.mov')
    cap = cv.VideoCapture(vidPath)

    while cap.isOpened():
        status, frame = cap.read()
        if not status: 
            break
        cv.imshow('file',frame)

        if cv.waitKey(1) == ord('q'): 
            break

    cap.release()
    cv.destroyAllWindows()
    

def writeVidFile():

    pathVidOut = os.path.join(ROOT, 'demoVids/webCamFeed1.mov')
    cap = cv.VideoCapture(0)
    fourcc = cv.VideoWriter_fourcc(*'mp4v')
    target_size = (1600, 900)
    out_writer = cv.VideoWriter(pathVidOut, fourcc, 30.0, target_size)

    while cap.isOpened():

        status, frame = cap.read()
        if not status: 
            break
        frame = cv.resize(frame, target_size)
        cv.imshow('feed', frame)
        out_writer.write(frame)

        if cv.waitKey(1) == ord('q'):
            break

    cap.release()
    out_writer.release()
    cv.destroyAllWindows()

    return

if __name__ == '__main__':

    print('test')
    readVidFile()
    writeVidFile()