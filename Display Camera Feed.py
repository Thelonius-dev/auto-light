import cv2 #package to handle video/image processing

camera = cv2.VideoCapture(0) #access to live feed 

while True: #loop needed since the camera is a loop of frames essentially
    ret, frame = camera.read() #ret- grabs the frame and tells you whether u recieved it or not
                               #frame- actual image

    if not ret: #if the frame wasnt recieved
        print("Camera unavailable")
        break
    cv2.imshow("Live Feed", frame) #imshow displays the frame, "live feed" is the window name

    if cv2.waitKey(1) & 0xFF == ord('q'): #waitkey means it waits 1ms for a keystroke, 0xFF checks if key was q (ord converts q into hexa)
        break

camera.release() #releases connection with cam
cv2.destroyAllWindows() #terminates windows