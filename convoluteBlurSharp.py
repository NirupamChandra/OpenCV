import cv2 as cv
import os
import matplotlib.pyplot as plt
import numpy as np

ROOT = os.getcwd()

def convoluteImg(kernel):
    imgpath = os.path.join(ROOT, 'demoImgs/cat.jpg')
    frame = cv.imread(imgpath)
    frameRGB = cv.cvtColor(frame, cv.COLOR_BGR2RGB)

    convFrame = cv.filter2D(frameRGB, -1, kernel)   #filter2D used for convolution

    plt.figure()
    plt.subplot(121)
    plt.imshow(frameRGB)
    plt.subplot(122)
    plt.imshow(convFrame)
    plt.show()

def convlBlurring():
    # we need a kernel which slides across all the 
    # nearby pixels to give a new pixel value...
    n = 25
    blur_kernel = np.ones((n,n), dtype=np.float32) / (n*n)
    convoluteImg(blur_kernel)
    return

def convlSharpen():

    sharpen_kernel = np.array([
        [0, -1, 0],
        [-1, 5, -1],
        [0, -1, 0]
    ], dtype=np.float32)

    convoluteImg(sharpen_kernel)
    return

if __name__ == '__main__':
    print('Hello')
    convlBlurring()
    convlSharpen()