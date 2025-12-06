import cv2
from random import randrange

a=cv2.CascadeClassifier('haarcascade_frontalface_default1.xml')

webcam=cv2.VideoCapture(0)


while True:
    sucframeread,frame=webcam.read()

    grayphoto=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    face_coordinates=a.detectMultiScale(grayphoto)
    for (x,y,w,h) in face_coordinates:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(randrange(256),randrange(256),randrange(256)),2)

    cv2.imshow('display',frame)
    key = cv2.waitKey(1)
    if key==81 or key==113:
        break


webcam.release()


print("done!!")
    









