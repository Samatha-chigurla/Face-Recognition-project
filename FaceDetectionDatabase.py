import cv2
import os

dataset="datasets"
sub_data = "Samatha"

path = os.path.join("datasets","Samatha")
if not os.path.isdir(path):
    os.makedirs(path,exist_ok=True)
(width,height) = (130, 100)

haar_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)


cam = cv2.VideoCapture(0)


count=1

while count < 31:
    print(count)
    _,img = cam.read()
    grayImg = cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
    face = haar_cascade.detectMultiScale(grayImg,1.3,4)
    for (x,y,w,h)in face:
        cv2.rectangle (img, (x,y),(x+w,y+h),(0,255,0),2)
        faceOnly = grayImg[y:y+h,x:x+h]
        resizeImg = cv2.resize(faceOnly,(width,height))

        cv2.imwrite("%s/%s.jpg" %(path,count),faceOnly)
        count+=1
        
    cv2.imshow("FaceDetection",img)
    key=cv2.waitKey(1)&0xff
    if key == 27:
        break
print("Image Captures succesfully")
cam.release()
cv2.destroyAllWindows()
