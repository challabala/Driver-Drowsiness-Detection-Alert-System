from flask import Flask, render_template, Response, jsonify
import cv2

app = Flask(__name__)

camera = cv2.VideoCapture(0)

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
eye_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_eye.xml")

drowsy_counter = 0
alert_active = False
alert_threshold = 15

def generate_frames():
    global drowsy_counter, alert_active

    while True:
        if camera is None or not camera.isOpened():
            break

        success, frame = camera.read()
        if not success:
            break
        else:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = face_cascade.detectMultiScale(gray, 1.3, 5)

            if len(faces) == 0:
                drowsy_counter = 0
                alert_active = False

            for (x, y, w, h) in faces:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (255, 0, 0), 2)
                roi_gray = gray[y:y+h, x:x+w]

                eyes = eye_cascade.detectMultiScale(roi_gray)

                if len(eyes) == 0:
                    drowsy_counter += 1
                else:
                    drowsy_counter = 0

                if drowsy_counter > alert_threshold:
                    alert_active = True
                    cv2.putText(frame, "DROWSINESS ALERT!", (50,50),
                                cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 3)
                else:
                    alert_active = False

            ret, buffer = cv2.imencode('.jpg', frame)
            if not ret:
                continue
            frame = buffer.tobytes()

            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video')
def video():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/camera/start', methods=['POST'])
def camera_start():
    global camera, drowsy_counter, alert_active

    if camera is None or not camera.isOpened():
        camera = cv2.VideoCapture(0)

    is_running = camera is not None and camera.isOpened()
    if is_running:
        drowsy_counter = 0
        alert_active = False

    return jsonify({
        "running": is_running
    })

@app.route('/camera/stop', methods=['POST'])
def camera_stop():
    global camera, drowsy_counter, alert_active

    if camera is not None and camera.isOpened():
        camera.release()
    camera = None
    drowsy_counter = 0
    alert_active = False

    return jsonify({
        "running": False
    })

@app.route('/status')
def status():
    camera_running = camera is not None and camera.isOpened()
    return jsonify({
        "alert": alert_active,
        "counter": drowsy_counter,
        "camera_running": camera_running
    })

if __name__ == "__main__":
    app.run(debug=True)
