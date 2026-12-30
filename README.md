# Traffic Vision Portfolio — Aisha Sabina

Dashboard portofolio interaktif berbasis **Streamlit** untuk menampilkan seluruh hasil eksperimen **Computer Vision & Traffic Analytics** oleh **Aisha Sabina**. Seluruh metadata, metrik, tabel, log, dan visualisasi diekstrak secara statis dari 7 berkas Jupyter Notebook (`.ipynb`) tanpa menjalankan ulang pelatihan model atau inferensi video.

## Daftar Modul & Notebook

| Modul | File Notebook | Fokus Eksperimen | Output Utama |
| :--- | :--- | :--- | :--- |
| **MODUL 01** | `Ingest.ipynb` | Video Ingestion & Frame Sampling | 3 frame sampel (`320×240`, `10.0 FPS`, `53 frames`) |
| **MODUL 02** | `model_training.ipynb` | YOLOv8n Custom Training & ONNX Export | `mAP@50: 0.897`, `mAP@50-95: 0.625`, `best.onnx` (`12.3 MB`) |
| **MODUL 03** | `object_detection.ipynb` | Custom Object Detection Inference | 3 frame teranotasi menggunakan `best.pt` + Supervision |
| **MODUL 04** | `object_tracking (2).ipynb` | Multi-Object Tracking & Density Heatmap | 7 kendaraan terlacak (`ByteTrack`), `6.8 FPS`, Density Heatmap |
| **MODUL 05** | `vehicle_counting.ipynb` | LineZone & PolygonZone Vehicle Counting | LineZone `IN=3`, `OUT=5` (`vehicles.mp4`) |
| **MODUL 06** | `Modul_06_Turn_Analytics_(3)_(1) (1).ipynb` | Intersection Turn Analytics (State Machine) | 51 belokan (`Straight: 32`, `Left: 19`), 2 visualisasi |
| **MODUL 07** | `Tugas_Modul_07_Speed_Estimation_(1) (2).ipynb` | Homography Speed Estimation & EMA Smoothing | Mean `21.02 km/h`, P85 `25.47 km/h`, 0 pelanggaran, 3 visualisasi |

## Struktur Folder

```text
traffic-analysis/
├── .streamlit/
│   └── config.toml                # Konfigurasi tema light Streamlit
├── assets/
│   └── images/                    # Seluruh gambar output hasil ekstraksi notebook
├── data/
│   └── notebooks_data.json        # Ringkasan terstruktur metadata, metrik, tabel & path gambar
├── app.py                         # Aplikasi utama Streamlit portfolio
├── extract_notebooks.py           # Skrip ekstraksi statis seluruh .ipynb
├── requirements.txt               # Dependensi Python untuk lokal & Streamlit Cloud
├── README.md                      # Dokumentasi repository
└── *.ipynb                        # Berkas notebook eksperimen asli
```

## Tech Stack

- **Dashboard & Visualisasi:** Streamlit, Plotly (`plotly_white`), Pandas
- **Computer Vision & Tracking (dalam Notebook):** Ultralytics YOLOv8 (`yolov8n`, `yolov8s`), Supervision (`BoxAnnotator`, `LabelAnnotator`, `TraceAnnotator`, `LineZone`, `PolygonZone`), ByteTrack, OpenCV, NumPy, Matplotlib, ONNX, FFmpeg

## Cara Menjalankan di Lokal

1. **Clone atau masuk ke folder proyek:**
   ```bash
   cd traffic-analysis
   ```

2. **Install dependensi:**
   ```bash
   pip install -r requirements.txt
   ```

3. *(Opsional)* **Ekstrak ulang data & gambar dari notebook:**
   ```bash
   python extract_notebooks.py
   ```

4. **Jalankan aplikasi Streamlit:**
   ```bash
   streamlit run app.py
   ```
