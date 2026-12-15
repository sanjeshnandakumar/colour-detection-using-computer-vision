import cv2 as cv
import numpy as np

def get_limits(color):
    c=np.uint8([[color]])
    hsvC=cv.cvtColor(c,cv.COLOR_BGR2HSV)
    lowerlmt = hsvC[0][0][0] - 10,100,100
    upperlmt = hsvC[0][0][0] + 10,255,255

    lowerlmt = np.array(lowerlmt,dtype=np.uint8)
    upperlmt = np.array(upperlmt,dtype=np.uint8)

    return lowerlmt,upperlmt