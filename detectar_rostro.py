import cv2
import time
import json

# Cargar clasificador
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + 'haarcascade_frontalface_default.xml'
)

# Abrir cámara
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: No se pudo abrir la cámara")
    exit()

print("Cámara iniciada correctamente")
print("Presiona 'q' para salir")

inicio_deteccion = None

while True:

    ret, frame = cap.read()

    if not ret:
        print("Error al capturar imagen")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(30, 30)
    )

    rostro_detectado = len(faces) > 0
    segundos = 0
    alerta = False

    if rostro_detectado:

        if inicio_deteccion is None:
            inicio_deteccion = time.time()

        segundos = int(time.time() - inicio_deteccion)

        if segundos >= 10:
            alerta = True

    else:
        inicio_deteccion = None

    # Dibujar rostros
    for (x, y, w, h) in faces:

        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        cv2.putText(
            frame,
            "Rostro Detectado",
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (0, 255, 0),
            2
        )

    # Mostrar contador
    cv2.putText(
        frame,
        f"Tiempo: {segundos}s",
        (10, 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 255),
        2
    )

    if alerta:
        cv2.putText(
            frame,
            "ALERTA ACTIVADA",
            (10, 70),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 0, 255),
            2
        )

    # Guardar estado para Flask
    datos = {
        "rostro": rostro_detectado,
        "segundos": segundos,
        "alerta": alerta
    }

    with open("estado.json", "w") as archivo:
        json.dump(datos, archivo)

    cv2.imshow("Deteccion de Rostros", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()