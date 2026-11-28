import cv2
import mediapipe as mp
import serial
import time

arduino = serial.Serial("COM3", 9600)
time.sleep(2)

el_modeli = mp.solutions.hands.Hands(max_num_hands=1)
cizim = mp.solutions.drawing_utils
kamera = cv2.VideoCapture(0)

def bucaq_hesabla(el):
    return int(el.landmark[9].x * 180)

while True:
    ok, kadr = kamera.read()
    kadr = cv2.flip(kadr, 1)
    netice = el_modeli.process(cv2.cvtColor(kadr, cv2.COLOR_BGR2RGB))

    if netice.multi_hand_landmarks:
        el = netice.multi_hand_landmarks[0]
        bucaq = bucaq_hesabla(el)
        arduino.write(f"{bucaq}\n".encode())
        cizim.draw_landmarks(kadr, el, mp.solutions.hands.HAND_CONNECTIONS)
        cv2.putText(kadr, f"Bucaq: {bucaq}", (10, 40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("Kamera", kadr)
    if cv2.waitKey(1) == ord("q"):
        break

kamera.release()
cv2.destroyAllWindows()
arduino.close()