import cv2
import mediapipe as mp

# Inicializa o módulo de detecção de rostos do MediaPipe
mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils

# Configura a captura de vídeo da webcam
cap = cv2.VideoCapture(0)

# Cria uma instância do detector de rostos
with mp_face_detection.FaceDetection(
        model_selection=1, min_detection_confidence=0.5) as face_detection:
    # Loop principal para processar o vídeo
    while cap.isOpened():
        success, image = cap.read()
        if not success:
            print("Ignorando frame vazio da câmera.")
            continue

        # Vira a imagem horizontalmente
        image = cv2.flip(image, 1)

        # Converte a imagem BGR para RGB
        image.flags.writeable = False
        image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)

        # Processa a imagem para encontrar os rostos
        results = face_detection.process(image)

        # Converte a imagem de volta para BGR para exibição
        image.flags.writeable = True
        image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

        # Verifica se algum rosto foi detectado
        if results.detections:
            for detection in results.detections:
                # --- Acessando e Desenhando a Bounding Box Manualmente ---

                # # Obtém os dados da bounding box
                # bbox_data = detection.location_data.relative_bounding_box
                #
                # # Obtém as dimensões da imagem
                # image_h, image_w, _ = image.shape
                #
                # # Converte as coordenadas relativas para coordenadas de pixel
                # xmin = int(bbox_data.xmin * image_w)
                # ymin = int(bbox_data.ymin * image_h)
                # width = int(bbox_data.width * image_w)
                # height = int(bbox_data.height * image_h)
                #
                # # Desenha a caixa delimitadora usando o OpenCV
                # # O `(255, 0, 0)` é a cor azul no formato BGR
                # # O `2` é a espessura da linha
                # cv2.rectangle(image, (xmin, ymin), (xmin + width, ymin + height), (255, 0, 0), 2)
                #
                # # Opcional: Desenha os pontos-chave (olhos, nariz, etc)
                # mp_drawing.draw_detection(image, detection)

                # Pegamos apenas o keypoint do nariz (índice 2)
                keypoints = detection.location_data.relative_keypoints
                nose = keypoints[2]  # Nariz

                # Converte coordenadas relativas em pixels
                image_h, image_w, _ = image.shape
                nose_x = int(nose.x * image_w)
                nose_y = int(nose.y * image_h)

                # Desenha uma bolinha no nariz
                cv2.circle(image, (nose_x, nose_y), 5, (0, 255, 0), -1)  # verde

                # Escreve texto com as coordenadas do nariz
                texto = f"Nariz: X={nose_x}, Y={nose_y}"
                cv2.putText(image, texto, (nose_x + 10, nose_y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

        # Exibe o frame processado
        cv2.imshow('Detector de Rostos com MediaPipe', image)

        # Pressione 'q' para sair
        if cv2.waitKey(5) & 0xFF == ord('q'):
            break

# Libera os recursos da câmera e fecha as janelas
cap.release()
cv2.destroyAllWindows()