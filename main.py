import cv2
import numpy as np
import mediapipe as mp


cap = cv2.VideoCapture(0)
cap.set(3, 1280)
cap.set(4, 720)


canvas = np.zeros((720, 1280, 3), np.uint8)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=1, min_detection_confidence=0.8)
mp_draw = mp.solutions.drawing_utils

px, py = 0, 0
draw_color = (150, 150, 150)
brush_thickness = 15
eraser_thickness = 80

while True:
    success, img = cap.read()
    if not success:
        break
    
    img = cv2.flip(img, 1)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)
    
    if results.multi_hand_landmarks:
        for hand_landmarks in results.multi_hand_landmarks:
            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)
            
            h, w, c = img.shape
            lm_list = []
            
            for id, lm in enumerate(hand_landmarks.landmark):
                cx, cy = int(lm.x * w), int(lm.y * h)
                lm_list.append([id, cx, cy])
            
            if len(lm_list) != 0:
                x1, y1 = lm_list[8][1], lm_list[8][2]
                x2, y2 = lm_list[12][1], lm_list[12][2]
                
                fingers = []
                fingers.append(1 if lm_list[8][2] < lm_list[6][2] else 0)
                fingers.append(1 if lm_list[12][2] < lm_list[10][2] else 0)
                fingers.append(1 if lm_list[16][2] < lm_list[14][2] else 0)
                
                if fingers[0] == 1 and fingers[1] == 1 and fingers[2] == 0:
                    px, py = 0, 0
                    cv2.rectangle(img, (x1, y1 - 25), (x2, y2 + 25), draw_color, cv2.FILLED)
                            
                elif fingers[0] == 1 and fingers[1] == 0 and fingers[2] == 0:
                    cv2.circle(img, (x1, y1), 15, draw_color, cv2.FILLED)
                    if px == 0 and py == 0:
                        px, py = x1, y1
                    cv2.line(canvas, (px, py), (x1, y1), draw_color, brush_thickness)
                    px, py = x1, y1
                    
                elif fingers[0] == 1 and fingers[1] == 1 and fingers[2] == 1:
                    cv2.circle(img, (x1, y1), 30, (0, 0, 0), cv2.FILLED)
                    cv2.circle(img, (x1, y1), 30, (255, 255, 255), 2)
                    if px == 0 and py == 0:
                        px, py = x1, y1
                    cv2.line(canvas, (px, py), (x1, y1), (0, 0, 0), eraser_thickness)
                    px, py = x1, y1

    img_gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
    _, img_inv = cv2.threshold(img_gray, 50, 255, cv2.THRESH_BINARY_INV)
    img_inv = cv2.cvtColor(img_inv, cv2.COLOR_GRAY2BGR)
    
    img = cv2.bitwise_and(img, img_inv)
    img = cv2.bitwise_or(img, canvas)
    
    cv2.imshow("AI Virtual Whiteboard", img)
    
    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('c'):
        canvas = np.zeros((720, 1280, 3), np.uint8)

cap.release()
cv2.destroyAllWindows()
