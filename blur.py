import os
import cv2
import time
import numpy as np
import mediapipe as mp

from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# ==================================================
# LOKASI MODEL
# ==================================================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "hand_landmarker.task")
FACE_MODEL = os.path.join(BASE_DIR, "haarcascade_frontalface_default.xml")

print("Memuat model hand landmark:", MODEL_PATH)
if not os.path.isfile(MODEL_PATH):
    raise FileNotFoundError(f"Model hand landmark tidak ditemukan:\n{MODEL_PATH}")

if not os.path.isfile(FACE_MODEL):
    raise FileNotFoundError(f"Model face cascade tidak ditemukan:\n{FACE_MODEL}")

# ==================================================
# INITIALIZE MEDIAPIPE HAND LANDMARKER
# ==================================================
base_options = python.BaseOptions(model_asset_path=MODEL_PATH)
options = vision.HandLandmarkerOptions(
    base_options=base_options,
    running_mode=vision.RunningMode.VIDEO,
    num_hands=2,
    min_hand_detection_confidence=0.5,
    min_hand_presence_confidence=0.5,
    min_tracking_confidence=0.5
)
detector = vision.HandLandmarker.create_from_options(options)
print("MediaPipe Hand Landmarker berhasil dimuat.")

# ==================================================
# INITIALIZE MUSIK BACKGROUND (PYGAME MIXER)
# ==================================================
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
os.makedirs(ASSETS_DIR, exist_ok=True)

# Cari file audio (.mp3, .wav, .ogg) di dalam folder assets/ (termasuk subfolder)
audio_files = []
for root, _, files in os.walk(ASSETS_DIR):
    for file in files:
        if file.lower().endswith(('.mp3', '.wav', '.ogg')):
            audio_files.append(os.path.join(root, file))

music_playing = False

try:
    import pygame
    pygame.mixer.init()
    if audio_files:
        audio_path = audio_files[0]
        pygame.mixer.music.load(audio_path)
        pygame.mixer.music.set_volume(0.6)  # Volume 60%
        pygame.mixer.music.play(-1)  # Loop terus menerus
        music_playing = True
        print(f"🎵 Memutar musik background: {os.path.basename(audio_path)}")
    else:
        print("💡 [INFO MUSIK] Belum ada lagu di folder 'assets/'.")
        print("   -> Simpan file lagu (.mp3 atau .wav) ke folder 'assets/' agar musik terputar otomatis!")
except Exception as e:
    print("Peringatan: Gagal memuat sistem audio:", e)

# ==================================================
# INITIALIZE OPENCV FACE CASCADE
# ==================================================
face_cascade = cv2.CascadeClassifier(FACE_MODEL)
if face_cascade.empty():
    raise RuntimeError("Gagal memuat Haar Cascade wajah.")
print("Face Detector berhasil dimuat.")

# ==================================================
# LOGIKA DETEKSI GESTUR PEACE (✌️)
# ==================================================
def is_peace_sign(landmarks):
    """
    Mengecek apakah gestur tangan adalah Peace Sign (✌️):
    - Jari Telunjuk (tip 8, pip 6) terangkat (y tip < y pip)
    - Jari Tengah (tip 12, pip 10) terangkat (y tip < y pip)
    - Jari Manis (tip 16, pip 14) tertekuk (y tip > y pip)
    - Jari Kelingking (tip 20, pip 18) tertekuk (y tip > y pip)
    """
    index_up = landmarks[8].y < landmarks[6].y
    middle_up = landmarks[12].y < landmarks[10].y
    ring_down = landmarks[16].y > landmarks[14].y
    pinky_down = landmarks[20].y > landmarks[18].y

    return index_up and middle_up and ring_down and pinky_down

# ==================================================
# INISIALISASI KAMERA BAWAAN LAPTOP
# ==================================================
def open_laptop_camera():
    # Coba indeks kamera: [1, 0, 2, 3]
    # Indeks 1 biasanya merupakan kamera fisik laptop jika iVCam/OBS virtual cam terinstall di index 0.
    camera_indices = [1, 0, 2, 3]

    for idx in camera_indices:
        print(f"Mencoba membuka kamera pada indeks {idx}...")
        
        # Try MSMF backend first
        cap = cv2.VideoCapture(idx)
        if cap.isOpened():
            ret, test_frame = cap.read()
            if ret and test_frame is not None and test_frame.size > 0:
                print(f"✓ Berhasil terhubung ke Kamera Indeks {idx}!")
                return cap
            cap.release()

        # Try DSHOW backend with MJPG fallback
        cap = cv2.VideoCapture(idx, cv2.CAP_DSHOW)
        if cap.isOpened():
            cap.set(cv2.CAP_PROP_FOURCC, cv2.VideoWriter_fourcc(*'MJPG'))
            ret, test_frame = cap.read()
            if ret and test_frame is not None and test_frame.size > 0:
                print(f"✓ Berhasil terhubung ke Kamera Indeks {idx} (DirectShow)!")
                return cap
            cap.release()

    return None

cap = open_laptop_camera()
if cap is None:
    raise RuntimeError("Kamera bawaan laptop tidak dapat dibuka/ditemukan. Pastikan izin kamera telah diberikan.")

print("\n--- APLIKASI DIJALANKAN ---")
print("Tunjukkan gestur 'Peace' (V sign) ke kamera untuk mem-blur wajah.")
print("Tekan 'q' atau tombol 'Esc' untuk keluar.\n")

# ==================================================
# MAIN LOOP
# ==================================================
start_time = time.time()

while True:
    ret, frame = cap.read()
    if not ret or frame is None or frame.size == 0:
        print("Gagal mengambil frame dari kamera.")
        break

    # Flip horizontal agar tampilan cermin (mirror view natural)
    frame = cv2.flip(frame, 1)

    # Preprocessing frame untuk MediaPipe
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
    timestamp_ms = int((time.time() - start_time) * 1000)

    # Deteksi Tangan
    detection_result = detector.detect_for_video(mp_image, timestamp_ms)

    peace_detected = False
    if detection_result.hand_landmarks:
        for hand_landmarks in detection_result.hand_landmarks:
            if is_peace_sign(hand_landmarks):
                peace_detected = True
                break

    # Deteksi Wajah
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5,
        minSize=(60, 60)
    )

    # Jika Gestur Peace Terdeteksi -> Apply Blur ke semua wajah yang terdeteksi
    if peace_detected:
        for (x, y, w, h) in faces:
            # ROI Wajah
            face_roi = frame[y:y+h, x:x+w]
            if face_roi.size > 0:
                # Kernel Gaussian Blur (ganjil)
                ksize = 99
                blurred_roi = cv2.GaussianBlur(face_roi, (ksize, ksize), 30)
                frame[y:y+h, x:x+w] = blurred_roi

                # Garis penanda batas area blur (Kuning Cyan)
                cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 255, 0), 2)

    # Overlay UI Status Info (Gunakan karakter ASCII agar tidak rendering ?? pada OpenCV)
    if peace_detected:
        status_text = "STATUS: BLUR AKTIF (Gestur Peace Terdeteksi)"
        status_color = (0, 255, 0)  # Hijau
    else:
        status_text = "STATUS: NORMAL (Tunjukkan Gestur Peace/V untuk Blur)"
        status_color = (0, 165, 255)  # Oranye

    # Background Banner untuk teks status
    cv2.rectangle(frame, (10, 10), (660, 55), (20, 20, 20), -1)
    cv2.putText(frame, status_text, (20, 40), cv2.FONT_HERSHEY_SIMPLEX, 0.6, status_color, 2)

    cv2.imshow("FotoKitaBlur - Kamera Laptop", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord("q") or key == 27:  # 'q' atau Esc
        break

cap.release()
cv2.destroyAllWindows()
detector.close()
try:
    import pygame
    if pygame.mixer.get_init():
        pygame.mixer.music.stop()
        pygame.mixer.quit()
except Exception:
    pass