import cv2
from PIL import Image
from utlis import get_limits
colors = {
    "yellow": [0,255,255],
    "blue": [255,0,0],
    "green": [0,255,0],
    "red": [0,0,255]
}
cap=cv2.VideoCapture(0)
while True:
    ret,frame=cap.read()
    hsvimg=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    for name,color in colors.items():
            lower,upper=get_limits(color=color)

                
            mask=cv2.inRange(hsvimg,lower,upper)
            mask_=Image.fromarray(mask)
            box=mask_.getbbox()
            
            if box is not None:
                x1,y1,x2,y2=box
                cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),5)
                cv2.putText(frame,name,(x1,y1-10),cv2.FONT_HERSHEY_SIMPLEX,0.8,(0,255,0),2)
        
    cv2.imshow("frame",frame)
    if cv2.waitKey(1) & 0xff == ord('q'):break
    
    
    
    
cap.release()
cv2.destroyAllWindows()







"""import cv2

cap=cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT,720)
cap.set(cv2.CAP_PROP_FRAME_WIDTH,1280)

while True:
        
    _, frame=cap.read()
    hsv_frame=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    
    height, width,_=frame.shape
    
    centerx=int(width/2)
    centery=int(height/2)
    
    pixel_center=hsv_frame[centery,centerx]
    print(pixel_center)
    
    cv2.circle(frame,(centerx,centery),5,(255,0,0),3)
    
    
    cv2.imshow("Frame",frame)
    key=cv2.waitKey(1)
    if key==27:break
    
cap.release()
cv2.destroyAllWindows()"""