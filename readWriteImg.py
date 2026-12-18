import cv2 as cv
import os
import numpy as np

DEMO_CAT = 'demoImgs/cat.jpg'
ROOT = os.getcwd()

def readImage():

    in_path = os.path.join(ROOT, DEMO_CAT)
    img_data = cv.imread(in_path)
    cv.imshow('cat', img_data)
    cv.waitKey(0)

def writeImage():

    in_path = os.path.join(ROOT, DEMO_CAT)
    out_path = os.path.join(ROOT, 'demoImgs/outcat.jpg')

    img_data = cv.imread(in_path)
    cv.imwrite(out_path, img_data)

if __name__ == "__main__":

    readImage()
    writeImage()