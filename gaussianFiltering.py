import cv2 as cv
import os
import matplotlib.pyplot as plt
import numpy as np

ROOT = os.getcwd()

def gaussianFilter():

    imgpath = os.path.join(ROOT, 'demoImgs/cat.jpg')
    frame = cv.imread(imgpath)

    n = 51      # size of kernel i.e nxn matrix must have odd rows and cols...
    sigma = 8

    frameFilter = cv.GaussianBlur(frame, (n,n), sigma)
    cv.imshow('Gauss', frameFilter)
    cv.waitKey(0)

if __name__ == '__main__':
    print('Hello')
    gaussianFilter()