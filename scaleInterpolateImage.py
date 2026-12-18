import cv2 as cv
import os
import matplotlib.pyplot as plt

ROOT = os.getcwd()

def imageResize():

    imgpath = os.path.join(ROOT, 'demoImgs/cat.jpg')
    frame = cv.imread(imgpath)
    frame = cv.cvtColor(frame, cv.COLOR_BGR2RGB)
    frame = frame[205:237, 252:300]

    height, width, _ = frame.shape
    scale = 2

    interpMethods = [
        cv.INTER_AREA, 
        cv.INTER_LINEAR, 
        cv.INTER_NEAREST, 
        cv.INTER_CUBIC, 
        cv.INTER_LANCZOS4       #better one to go with for scaling up
    ]

    interpTitle = ['area', 'linear', 'nearest', 'cubic', 'Lanczos']

    plt.figure()
    plt.subplot(231)
    plt.imshow(frame)

    for i in range(len(interpMethods)):
        plt.subplot(2, 3, i+2)
        frameResize = cv.resize(frame, (int(width*scale), int(height*scale)), interpolation= interpMethods[i])
        plt.imshow(frameResize)
        plt.title(interpTitle[i])

    plt.show()



if __name__ == '__main__':
    imageResize()