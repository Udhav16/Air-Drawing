import cv2
import mediapipe as mp
import numpy as np

mpHands = mp.solutions.hands
hands = mpHands.Hands(max_num_hands=1)
mpDraw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0, cv2.CAP_MSMF)

cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

if not cap.isOpened():
    print("Camera failed to open")
    exit()


canvas = None
color = (255,0,0)

xp, yp = 0,0

while True:

    ret, frame = cap.read()

    if not ret or frame is None:
        continue

    frame = cv2.flip(frame,1)

    if canvas is None:
        canvas = np.zeros_like(frame)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    cv2.rectangle(frame,(0,0),(100,60),(255,0,0),-1)
    cv2.rectangle(frame,(110,0),(210,60),(0,255,0),-1)
    cv2.rectangle(frame,(220,0),(320,60),(0,0,255),-1)
    cv2.rectangle(frame,(330,0),(430,60),(0,0,0),-1)

    cv2.putText(frame,"Blue",(10,40),cv2.FONT_HERSHEY_SIMPLEX,0.6,(255,255,255),2)
    cv2.putText(frame,"Green",(120,40),cv2.FONT_HERSHEY_SIMPLEX,0.6,(255,255,255),2)
    cv2.putText(frame,"Red",(240,40),cv2.FONT_HERSHEY_SIMPLEX,0.6,(255,255,255),2)
    cv2.putText(frame,"Eraser",(340,40),cv2.FONT_HERSHEY_SIMPLEX,0.6,(255,255,255),2)

    if result.multi_hand_landmarks:

        for handLms in result.multi_hand_landmarks:

            h,w,c = frame.shape

            x = int(handLms.landmark[8].x * w)
            y = int(handLms.landmark[8].y * h)

            if y < 60:

                if 0 < x < 100:
                    color = (255,0,0)

                elif 110 < x < 210:
                    color = (0,255,0)

                elif 220 < x < 320:
                    color = (0,0,255)

                elif 330 < x < 430:
                    color = (0,0,0)

            else:

                if xp == 0 and yp == 0:
                    xp, yp = x,y
                
                thickness = 15 if color == (0,0,0) else 5

                cv2.line(frame,(xp,yp),(x,y),color,thickness)
                cv2.line(canvas,(xp,yp),(x,y),color,thickness)

                xp, yp = x,y

            mpDraw.draw_landmarks(frame,handLms,mpHands.HAND_CONNECTIONS)

    frame = cv2.add(frame,canvas)

    cv2.imshow("Air Drawing",frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.realease()
cv2.destroyAllWindows()
        