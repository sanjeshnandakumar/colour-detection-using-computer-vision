import cv2 as cv

#imp = cv.imread('D:\AI PROJECTS\OPENCV\photos\cat1.jpg')
#cv.imshow('cat', imp)
#0:webcam
capture = cv.VideoCapture(0)
while True:
    isTrue, frame = capture.read()
    cv.imshow('Video',frame)

    if cv.waitKey(20) & 0xFF==ord('d'):
        break
capture.release()
cv.destroyAllWindows()
