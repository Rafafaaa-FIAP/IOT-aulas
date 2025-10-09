import cv2
import serial
import mediapipe as mp
import time
from math import hypot

# --- Arduino setup ---
# Replace 'COM5' with the correct serial port for your Arduino.
# You can find this in the Arduino IDE under Tools > Port.
try:
    arduino = serial.Serial('COM7', 9600, timeout=1)
    time.sleep(2)  # Wait for the connection to establish
    print("Arduino conectado.")
except serial.SerialException as e:
    print(f"Erro ao conectar com o Arduino: {e}")
    exit()

# --- MediaPipe setup ---
mp_maos = mp.solutions.hands
mp_desenho = mp.solutions.drawing_utils
maos = mp_maos.Hands(min_detection_confidence=0.7, min_tracking_confidence=0.7)

# --- Camera setup ---
resolucao_x = 1280
resolucao_y = 720
camera = cv2.VideoCapture(0)
camera.set(cv2.CAP_PROP_FRAME_WIDTH, resolucao_x)
camera.set(cv2.CAP_PROP_FRAME_HEIGHT, resolucao_y)

# --- Variables ---
led_status = 'OFF'


def get_distance(ponto1, ponto2):
    """Calculates the Euclidean distance between two points."""
    return hypot(ponto1[0] - ponto2[0], ponto1[1] - ponto2[1])


status_mao = ''

while True:
    sucesso, img = camera.read()
    if not sucesso:
        continue

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    resultado = maos.process(img_rgb)

    if resultado.multi_hand_landmarks:
        for marcacoes_maos in resultado.multi_hand_landmarks:
            mp_desenho.draw_landmarks(img, marcacoes_maos, mp_maos.HAND_CONNECTIONS)

            # Get coordinates for thumb tip (4) and pinky tip (20)
            ponto_central = (int(marcacoes_maos.landmark[9].x * resolucao_x),
                             int(marcacoes_maos.landmark[9].y * resolucao_y))

            ponta_polegar = (int(marcacoes_maos.landmark[4].x * resolucao_x),
                             int(marcacoes_maos.landmark[4].y * resolucao_y))
            ponta_indicador = (int(marcacoes_maos.landmark[8].x * resolucao_x),
                             int(marcacoes_maos.landmark[8].y * resolucao_y))
            ponta_dedo_meio = (int(marcacoes_maos.landmark[12].x * resolucao_x),
                                 int(marcacoes_maos.landmark[12].y * resolucao_y))
            ponta_anelar = (int(marcacoes_maos.landmark[16].x * resolucao_x),
                                 int(marcacoes_maos.landmark[16].y * resolucao_y))
            ponta_dedo_minimo = (int(marcacoes_maos.landmark[20].x * resolucao_x),
                                 int(marcacoes_maos.landmark[20].y * resolucao_y))



            # Calculate distance to detect open palm
            distancia_p = get_distance(ponto_central, ponta_polegar)
            distancia_i = get_distance(ponto_central, ponta_indicador)
            distancia_m = get_distance(ponto_central, ponta_dedo_meio)
            distancia_a = get_distance(ponto_central, ponta_anelar)
            distancia_mi = get_distance(ponto_central, ponta_dedo_minimo)

            cv2.putText(img, f'Mao {status_mao}', (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

            # Check if hand is open (threshold may need adjustment)
            if (distancia_p > 150 and distancia_i > 150 and distancia_m > 150 and distancia_a > 150 and distancia_mi > 150) and led_status == 'OFF':
                arduino.write(b'H')  # Send 'H' to turn on the LED
                led_status = 'ON'
                status_mao = 'Aberta'
                print("LED ON")
            elif (distancia_p <= 100 and distancia_i <= 100 and distancia_m <= 100 and distancia_a <= 100 and distancia_mi <= 100) and led_status == 'ON':
                arduino.write(b'L')  # Send 'L' to turn off the LED
                led_status = 'OFF'
                status_mao = 'Fechada'
                print("LED OFF")

    cv2.imshow("Controle de LED com a mao", img)
    tecla = cv2.waitKey(1)
    if tecla == 27:
        break

# --- Cleanup ---
arduino.close()
camera.release()
cv2.destroyAllWindows()