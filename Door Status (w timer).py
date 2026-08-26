import cv2
import time
import requests
camera = cv2.VideoCapture(0)
first_frame = None
open_start = None
prev_status = "Door Closed"
esp32_ip = "192.168.1.17"
status = "Door Closed"

while True:
    ret, frame = camera.read()

    if not ret:
        print("Live Feed Unavailable")
        break
    
    frame = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY) #changes the frame to grey scale to reduce noise



    x1=225 #parameters for ROI (door)
    y1=60
    x2=400
    y2=425

    cv2.rectangle(frame, (x1,y1), (x2,y2), (255, 0, 255), 2) #creates ROI around door
    
    roi = frame[y1:y2, x1:x2] #stores all the pixels in an array

    if first_frame is None:
        first_frame = roi.copy() #makes first frame the first frame
    
    difference = cv2.absdiff(first_frame,roi) #compares first frame and ROI (an array of how much each pixel changed)

    threshold = cv2.threshold(difference, 25, 255, cv2.THRESH_BINARY)[1] 

    #difference- array to look at 
    #25 indicates that the change must be greater than 25 
    #255 value of pixels that have a greater difference than 25
    #cv2.THRESH_BINARY ensures its 0 or 255 (white or black)
    #[1] gives us the threshold image (0 gives value)

    changed_pixels = cv2.countNonZero(threshold) #counts all the pixels at 255
    cv2.putText(frame, str(changed_pixels) , (30,100), cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,255),2)
    if changed_pixels > 40000:

        if open_start is None:
            open_start = time.time()

        elapsed = time.time() - open_start

        if(elapsed>=5 and elapsed<=5.1): #add the range since python cant accuraetly get it down to the millisecond
             print(elapsed)

        if elapsed >= 5:
            status = "Door Open"
            
    else:

        open_start = None
        status = "Door Closed"

    
    if status != prev_status: # this is so that an infinite amount of signals arent sent and only when the signal changes its sent

        print("Status Changed:", status)
        if status == "Door Open":
                    requests.get("http://"+esp32_ip+"/open")
                     
        else:
                    requests.get("http://"+esp32_ip+"/closed")
                    
        prev_status = status 
      

    cv2.putText(
        frame,
        status,
        (20,40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (255, 0, 255),
        2
    )
    cv2.imshow("Live Feed", frame)
    

    
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break
camera.release()
cv2.destroyAllWindows()
