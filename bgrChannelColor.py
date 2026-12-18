import os
import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt

ROOT = os.getcwd()

def bgrChannelColor():
    imgPath = os.path.join(ROOT, 'demoImgs/cat.jpg')
    frame = cv.imread(imgPath)

    b, g, r = cv.split(frame)   #split into 3 channels each like 2d matrix...
    zeros = np.zeros_like(b)

    bImg = cv.merge((b, zeros, zeros))
    bImgRGB = cv.cvtColor(bImg, cv.COLOR_BGR2RGB)
    gImg = cv.merge((zeros, g, zeros))
    gImgRGB = cv.cvtColor(gImg, cv.COLOR_BGR2RGB)
    rImg = cv.merge((zeros, zeros, r))
    rImgRGB = cv.cvtColor(rImg, cv.COLOR_BGR2RGB)

    plt.figure()
    plt.subplot(131)
    plt.imshow(bImgRGB)
    plt.subplot(132)
    plt.imshow(gImgRGB)
    plt.subplot(133)
    plt.imshow(rImgRGB)
    plt.show()
    

if __name__ == '__main__':
    bgrChannelColor()

    