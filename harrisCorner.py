import cv2 as cv
import os
import matplotlib.pyplot as plt
import numpy as np

ROOT = os.getcwd()

def harrisCorner():

    imgpath = os.path.join(ROOT, 'demoImgs/car.jpg')
    frame = cv.imread(imgpath)
    height, width, _ = frame.shape
    scale = 1/3
    s_height = int(scale*height)
    s_width = int(scale*width)
    frame = cv.resize(frame, (s_width, s_height))
    rgbFrame = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    grayFrame = cv.cvtColor(frame, cv.COLOR_BGR2GRAY)
    grayFrame = np.float32(grayFrame)

    plt.figure()
    plt.subplot(131)
    plt.imshow(grayFrame, cmap='gray')

    plt.subplot(132)
    blockSize = 5
    sobelSize = 3
    k = 0.04
    harris = cv.cornerHarris(grayFrame, blockSize, sobelSize, k)
    plt.imshow(harris)

    plt.subplot(133)
    rgbFrame[harris > 0.05*harris.max()] = [0, 255, 255]  #we marked those spots with Red
    plt.imshow(rgbFrame, cmap='gray')
    plt.show()

    cv.destroyAllWindows()



if __name__ == '__main__':
    
    harrisCorner()
    print('Hello')