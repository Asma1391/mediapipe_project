import cv2
import mediapipe as mp
import time

mp_Hands = mp.solutions.hands
hands = mp_Hands.Hands(max_num_hands=2)

draw_utils = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)
finger_counetr = 0

countdown_active = False
start_time = 0

while True:

    success , frame = cap.read()
    if not success:
        break

    finger_counetr = 0
    frameRGB = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(frameRGB)

    if result.multi_hand_landmarks:

        for hand in result.multi_hand_landmarks:

            landmarks = hand.landmark
            finger_tip = [8, 12, 16, 20]

    
            for tip in finger_tip:
                if landmarks[tip].y < landmarks[tip-2].y:
                    finger_counetr += 1

            
            if landmarks[4].x < landmarks[3].x:
                finger_counetr += 1

            draw_utils.draw_landmarks(frame, hand, mp_Hands.HAND_CONNECTIONS)


        if finger_counetr == 2 and not countdown_active:
            countdown_active = True
            start_time = time.time()

    if countdown_active:
        elapsed = time.time() - start_time
        remaining = 3 - int(elapsed)

        if remaining > 0:
            cv2.putText(frame, str(remaining), (200, 200),
                        cv2.FONT_HERSHEY_SIMPLEX, 4, (0,255,0), 6)
        else:
            cv2.putText(frame, "GO!", (200, 200),
                        cv2.FONT_HERSHEY_SIMPLEX, 4, (0,0,255), 6)
            countdown_active = False

    cv2.putText(frame, str(finger_counetr), (50, 100),
                cv2.FONT_HERSHEY_SIMPLEX, 3, (0,255,0), 3)

    cv2.imshow('CAMERA' , frame)

    if cv2.waitKey(1) & 0xFF == 27: 
        break

cap.release()
cv2.destroyAllWindows()
