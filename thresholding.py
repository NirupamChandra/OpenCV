import cv2 as cv
import os
import matplotlib.pyplot as plt
import numpy as np

ROOT = os.getcwd()

def setThresholding():

    threshOpt = [
        cv.THRESH_BINARY,
        cv.THRESH_BINARY_INV,
        cv.THRESH_TOZERO,
        cv.THRESH_TOZERO_INV,
        cv.THRESH_TRUNC
    ]
    threshNames = ['binary', 'bin_Inv', 'toZero', 'toZero_Inv', 'truncated']

    imgpath = os.path.join(ROOT, 'demoImgs/car.jpg')
    frame = cv.imread(imgpath)
    grayFrame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)

    plt.figure()
    plt.subplot(231)
    plt.imshow(grayFrame, cmap='gray')

    for i in range(len(threshOpt)):
        plt.subplot(2, 3, i+2)
        status, threshFrame = cv.threshold(grayFrame, 70, 255, threshOpt[i])
        plt.imshow(threshFrame, cmap='gray')
        plt.title(threshNames[i])

    plt.show()


if __name__ == '__main__':
    print('Hello')
    setThresholding()
