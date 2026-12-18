import cv2 as cv
import os
import numpy as np
import matplotlib.pyplot as plt

ROOT = os.getcwd()

def showPlot(var):
    plt.figure()
    plt.imshow(var)
    plt.show()
    return

def readAndWriteSinglePixel():

    imgpath = os.path.join(ROOT, 'demoImgs/cat.jpg')
    imgFrame = cv.imread(imgpath)  
    #note that imgFrame (mxnx3) will be in BGR channel format. not RGB...
    imgRGB = cv.cvtColor(imgFrame, cv.COLOR_BGR2RGB)

    showPlot(imgRGB)
    eyePixel = imgRGB[210, 278]     #[y, x] x,y from pyplot...
    print(eyePixel)

    imgRGB[210, 278] = [255, 0, 0]
    imgRGB[210, 277] = [0, 255, 0]
    
    showPlot(imgRGB)

def readWritePixelRegion():

    imgpath = os.path.join(ROOT, 'demoImgs/cat.jpg')
    imgFrame = cv.imread(imgpath)
    imgRGB = cv.cvtColor(imgFrame, cv.COLOR_BGR2RGB)

    showPlot(imgRGB)

    eyeRegion = imgRGB[200:230, 257:290]

    dx = 290-257
    dy = 230-200

    startX = 310
    startY = 190

    imgRGB[startY: startY+dy, startX: startX+dx] = eyeRegion

    showPlot(imgRGB)

if __name__ == '__main__':

    print('hello')
    readAndWriteSinglePixel()
    readWritePixelRegion()