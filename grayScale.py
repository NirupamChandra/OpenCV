import cv2 as cv
import os

# grayscale_pixel = 0.299R + 0.587G + 0.114B

ROOT = os.getcwd()

def toGrayScale():
    imgpath = os.path.join(ROOT, 'demoImgs/cat.jpg')
    frame = cv.imread(imgpath)
    grayFrame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    cv.imshow('gray',grayFrame)
    cv.waitKey(0)

def readGrayScale():
    imgpath = os.path.join(ROOT, 'demoImgs/cat.jpg')
    frame = cv.imread(imgpath, cv.IMREAD_GRAYSCALE)
    cv.imshow('gray', frame)
    cv.waitKey(0)

if __name__ == '__main__':
    toGrayScale()
    #readGrayScale()