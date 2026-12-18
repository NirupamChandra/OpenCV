import cv2 as cv
import os
import matplotlib.pyplot as plt
import numpy as np

ROOT = os.getcwd()

def callback(input):
    pass

def display(frame):

    winname = 'canny'
    cv.namedWindow(winname)
    cv.createTrackbar('minThreshold', winname, 0, 255, callback)
    cv.createTrackbar('maxThreshold', winname, 0, 255, callback)

    while True:
        if cv.waitKey(1) == ord('q'):
            break

        minThresh = cv.getTrackbarPos('minThreshold', winname)
        maxThresh = cv.getTrackbarPos('maxThreshold', winname)
        
        canny_edge = cv.Canny(frame, minThresh, maxThresh)
        cv.imshow('cannyEdges', canny_edge)

    cv.destroyAllWindows()

def cannyEdge():
    imgpath = os.path.join(ROOT, 'demoImgs/cat.jpg')
    frame = cv.imread(imgpath)
    frame = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    
    height, width, _ = frame.shape
    scale = 1

    h_scale = int(height*scale)
    w_scale = int(width*scale)
    frame = cv.resize(frame, (w_scale, h_scale), interpolation=cv.INTER_LINEAR)

    display(frame)

if __name__ == '__main__':
    print('Hello')
    cannyEdge()