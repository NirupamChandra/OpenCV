import cv2 as cv
import os
import matplotlib.pyplot as plt
import numpy as np

ROOT = os.getcwd()

def scaleInvariantFeatureTransformation():

    imgpath = os.path.join(ROOT, 'demoImgs/cat.jpg')
    frame = cv.imread(imgpath)
    grayFrame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)

    sift = cv.SIFT_create()
    keypoints = sift.detect(grayFrame, None)
    grayFrame = cv.drawKeypoints(grayFrame, keypoints, grayFrame, flags=cv.DRAW_MATCHES_FLAGS_DRAW_RICH_KEYPOINTS)

    plt.figure()
    plt.imshow(grayFrame)
    plt.show()

if __name__ == '__main__':
    
    print('Hello')
    scaleInvariantFeatureTransformation()