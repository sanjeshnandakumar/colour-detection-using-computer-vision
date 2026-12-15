import cv2 as cv
from getlimit import get_limits
from PIL import Image
yellow = [0,255,255]
capture = cv.VideoCapture(0)
while True:
    isTrue, frame = capture.read()
    blur = cv.GaussianBlur(frame,(7,7),0)
    hsv_frame=cv.cvtColor(blur,cv.COLOR_BGR2HSV)

    lowerlmt,upperlmt = get_limits(color=yellow)
    mask = cv.inRange(hsv_frame,lowerlmt,upperlmt)
    
    mask_=Image.fromarray(mask) #imgtopillow
    bbox =  mask_.getbbox() #bounded box

    if bbox is not None:
        x1,y1,x2,y2 = bbox
        cv.rectangle(frame,(x1,y1),(x2,y2),(255,255,255),5)

    cv.imshow('Video',mask)
    cv.imshow('Video1',frame)

    if cv.waitKey(20) & 0xFF==ord('d'):
        break
capture.release()
cv.destroyAllWindows()
