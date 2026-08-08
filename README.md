# 📸 FotoKitaBlur

**FotoKitaBlur** adalah aplikasi **Computer Vision berbasis Python** yang menggunakan kamera laptop untuk mendeteksi gestur tangan **Peace / V Sign (✌️)** secara real-time.

Ketika gestur Peace terdeteksi, aplikasi akan mendeteksi wajah yang terlihat pada kamera dan memberikan efek **Gaussian Blur** pada area wajah tersebut.

Project ini menggabungkan **OpenCV, MediaPipe, NumPy, dan Pygame** dalam satu aplikasi pemrosesan kamera secara real-time.

---

## ✨ Fitur

- 📷 Menggunakan kamera laptop secara real-time
- ✋ Deteksi landmark tangan menggunakan **MediaPipe Hand Landmarker**
- ✌️ Deteksi gestur **Peace / V Sign**
- 👤 Deteksi wajah menggunakan **OpenCV Haar Cascade**
- 🔒 Gaussian Blur pada wajah ketika gestur Peace terdeteksi
- 🪞 Tampilan kamera menggunakan mirror view
- 🎵 Background music menggunakan **Pygame**
- 🔄 Mencoba beberapa indeks kamera untuk menemukan kamera laptop
- 🖥️ Menampilkan status aplikasi secara real-time
- ⌨️ Keluar menggunakan tombol `Q` atau `ESC`

---

## 🧠 Cara Kerja

Secara sederhana, alur aplikasi adalah:

```text
Kamera Laptop
      ↓
Capture Frame
      ↓
Mirror / Flip Frame
      ↓
MediaPipe Hand Landmarker
      ↓
Deteksi Gestur Peace ✌️
      ↓
OpenCV Face Detection
      ↓
Peace Terdeteksi?
   ↙           ↘
 YA             TIDAK
 ↓               ↓
Blur Wajah      Normal
 ↓               ↓
Tampilkan Frame Kamera
```

Aplikasi memproses setiap frame kamera. MediaPipe digunakan untuk mendapatkan landmark tangan, kemudian sistem memeriksa posisi jari untuk menentukan apakah tangan membentuk gestur Peace.

Jika gestur Peace terdeteksi, seluruh wajah yang berhasil ditemukan oleh Haar Cascade akan diberi efek Gaussian Blur.

---

## ✌️ Deteksi Gestur Peace

Fungsi `is_peace_sign()` pada `blur.py` menentukan gestur Peace berdasarkan posisi landmark jari.

Kondisinya:

- Telunjuk terangkat
- Jari tengah terangkat
- Jari manis tertekuk
- Kelingking tertekuk

Secara konsep:

```text
Telunjuk     ↑
                             ✌️
              /
Jari Tengah  ↑

Jari Manis   ↓
Kelingking   ↓
```

Gestur akan dianggap sebagai Peace apabila seluruh kondisi tersebut terpenuhi.

---

## 🔒 Face Blur

Deteksi wajah menggunakan file:

```text
haarcascade_frontalface_default.xml
```

Ketika gestur Peace aktif, area setiap wajah yang terdeteksi akan diproses menggunakan:

```python
cv2.GaussianBlur()
```

Project menggunakan kernel blur:

```text
99 × 99
```

sehingga wajah terlihat buram pada tampilan kamera.

---

## 🛠️ Teknologi yang Digunakan

| Teknologi | Fungsi |
|---|---|
| Python | Bahasa pemrograman utama |
| OpenCV | Kamera, image processing, face detection, dan Gaussian Blur |
| MediaPipe | Hand Landmark Detection |
| NumPy | Pemrosesan data numerik |
| Pygame | Background music |
| Haar Cascade | Deteksi wajah |

---

## 📂 Struktur Project

```text
FotoKitaBlur/
│
├── assets/
│   └── lagu.mp3
│
├── blur.py
├── haarcascade_frontalface_default.xml
├── hand_landmarker.task
├── requirements.txt
├── .gitignore
├── .vscode/
├── .claude/
└── README.md
```

### Penjelasan File

#### `blur.py`

File utama aplikasi yang menangani:

- Inisialisasi MediaPipe
- Deteksi landmark tangan
- Deteksi gestur Peace
- Inisialisasi kamera
- Deteksi wajah
- Gaussian Blur
- Tampilan status
- Background music
- Penghentian kamera dan audio

#### `hand_landmarker.task`

File model yang digunakan oleh **MediaPipe Hand Landmarker** untuk melakukan deteksi landmark tangan.

#### `haarcascade_frontalface_default.xml`

File model **Haar Cascade** yang digunakan OpenCV untuk mendeteksi wajah.

#### `assets/lagu.mp3`

File audio yang digunakan sebagai background music. Program mencari file audio dengan ekstensi:

```text
.mp3
.wav
.ogg
```

di dalam folder `assets/`.

#### `requirements.txt`

Berisi dependency Python yang dibutuhkan:

```text
opencv-python
mediapipe
numpy
pygame
```

---

## 💻 Requirements

Sebelum menjalankan project, pastikan komputer sudah memiliki:

- Python
- Kamera laptop
- Pip / Python Package Manager

Project ini membutuhkan library:

```text
opencv-python
mediapipe
numpy
pygame
```

---

## 🚀 Installation

### 1. Clone Repository

```bash
git clone https://github.com/Dzikri22/FotoKitaBlur.git
```

Masuk ke folder project:

```bash
cd FotoKitaBlur
```

> Jika nama repository atau username GitHub berbeda, sesuaikan URL clone dengan repository kamu.

### 2. Buat Virtual Environment

Windows:

```bash
python -m venv venv
```

Aktifkan:

```bash
venv\Scripts\activate
```

Untuk PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 3. Install Dependency

```bash
pip install -r requirements.txt
```

---

## ▶️ Menjalankan Aplikasi

Setelah dependency selesai di-install, jalankan:

```bash
python blur.py
```

Kemudian:

1. Pastikan kamera laptop memiliki izin untuk digunakan.
2. Arahkan wajah ke kamera.
3. Tunjukkan gestur **Peace / V Sign (✌️)**.
4. Ketika gestur terdeteksi, wajah akan otomatis diberi efek blur.
5. Hilangkan gestur Peace untuk kembali ke kondisi normal.
6. Tekan `Q` atau `ESC` untuk keluar.

---

## 📷 Sistem Kamera

Project mencoba membuka kamera dengan beberapa indeks:

```python
camera_indices = [1, 0, 2, 3]
```

Program akan mencoba beberapa indeks tersebut sampai menemukan kamera yang dapat digunakan.

Program juga mencoba backend **MSMF** terlebih dahulu dan kemudian **DirectShow (DSHOW)** dengan konfigurasi MJPG sebagai fallback pada Windows.

---

## 🎵 Background Music

Aplikasi mencari file audio di:

```text
assets/
```

Contoh:

```text
assets/
└── lagu.mp3
```

Jika file audio ditemukan, Pygame akan:

- Memuat file audio
- Mengatur volume ke 60%
- Memutar musik secara looping

Jika tidak ada file audio, aplikasi tetap dapat berjalan dan hanya menampilkan informasi bahwa lagu belum tersedia.

---

## 🖥️ Status Aplikasi

Ketika tidak ada gestur Peace:

```text
STATUS: NORMAL
(Tunjukkan Gestur Peace/V untuk Blur)
```

Ketika gestur Peace terdeteksi:

```text
STATUS: BLUR AKTIF
(Gestur Peace Terdeteksi)
```

Area wajah yang berhasil dideteksi juga akan diberikan garis penanda pada tampilan kamera ketika blur aktif.

---

## ⌨️ Kontrol

| Tombol | Fungsi |
|---|---|
| `Q` | Keluar dari aplikasi |
| `ESC` | Keluar dari aplikasi |
| `✌️ Peace / V Sign` | Mengaktifkan face blur |

---

## 🎯 Tujuan Project

Project ini dibuat sebagai implementasi **Computer Vision dan real-time image processing** dengan menggabungkan:

- Hand Landmark Detection
- Gesture Recognition
- Face Detection
- Image Processing
- Gaussian Blur
- Real-time Camera Processing

Project ini juga menjadi contoh bagaimana input dari gestur manusia dapat digunakan sebagai trigger untuk menjalankan proses tertentu pada gambar secara real-time.

---

## 🔮 Pengembangan Selanjutnya

Beberapa pengembangan yang dapat ditambahkan:

- [ ] Pilihan tingkat blur
- [ ] Tombol ON/OFF blur
- [ ] Screenshot hasil kamera
- [ ] Video recording
- [ ] Pilihan kamera melalui interface
- [ ] Pilihan background music
- [ ] Pengaturan volume melalui interface
- [ ] Deteksi gesture lainnya
- [ ] Tampilan GUI yang lebih modern
- [ ] Peningkatan stabilitas face tracking

---

## 👨‍💻 Developer

**Dzikrie Izzy Kurniawan**

**Teknik Informatika — Universitas Pasundan**

Bidang yang sedang dikembangkan:

- Web Development
- Python
- Computer Vision
- Software Development

---

## 📌 Status Project

**Active Development**

Project masih dapat dikembangkan dengan penambahan fitur, optimasi deteksi, dan peningkatan tampilan aplikasi.

---

## 📄 License

Project ini dibuat untuk kebutuhan **pembelajaran, pengembangan, dan portfolio**.
