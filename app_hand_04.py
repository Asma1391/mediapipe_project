import cv2
import mediapipe as mp


mp_Hands = mp.solutions.hands
hands = mp_Hands.Hands(max_num_hands=2)

draw_utils = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)
finger_counetr = 0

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
                '''
            if finger_counetr == 0:
                cv2.putText(frame, 'OK', (100,100),
                cv2.FONT_HERSHEY_SIMPLEX, 3, (0,255,0), 3)
            else:
                cv2.putText(frame, 'NOT OK', (100,100),
                cv2.FONT_HERSHEY_SIMPLEX, 3, (0,255,0), 3)
                '''
            draw_utils.draw_landmarks(frame, hand, mp_Hands.HAND_CONNECTIONS)
        if finger_counetr == 0:
            file_name = '' \
            './images/test.png'
            cv2.imwrite(file_name, frame)
            msg = 'OK'
        else:
            msg = 'NOT OK'
            

    cv2.putText(frame, str(finger_counetr), (50, 100),
                cv2.FONT_HERSHEY_SIMPLEX, 3, (0,255,0), 3)
    cv2.imshow('CAMERA' , frame)
    cv2.waitKey(1)

cap.release()
cv2.destroyAllWindows()