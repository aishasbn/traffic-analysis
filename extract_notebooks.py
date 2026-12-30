"""
extract_notebooks.py
Ekstraksi statis (tanpa eksekusi ulang) seluruh file .ipynb di workspace:
- Menyimpan semua gambar output (PNG/JPEG) ke assets/images/
- Merangkum metadata, library/API, metrik, tabel, log penting, dan daftar gambar
  ke data/notebooks_data.json
"""

from __future__ import annotations

import base64
import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

ROOT_DIR = Path(__file__).resolve().parent
IMAGES_DIR = ROOT_DIR / "assets" / "images"
DATA_DIR = ROOT_DIR / "data"
OUTPUT_JSON = DATA_DIR / "notebooks_data.json"

NOTEBOOK_CATALOG: List[Dict[str, Any]] = [
    {
        "filename": "Ingest.ipynb",
        "id": "ingest",
        "order": 1,
        "module_tag": "MODUL 01",
        "title": "Video Ingestion & Frame Sampling",
        "subtitle": "Akuisisi stream CCTV berbasis OpenCV dan inspeksi frame awal.",
        "summary": (
            "Tahap awal pipeline traffic analytics untuk menghubungkan Google Drive, "
            "membuka berkas video CCTV menggunakan OpenCV VideoCapture, membaca metadata "
            "stream (FPS dan total frame), serta mengekstrak 3 frame sampel awal."
        ),
        "dataset": "cctv052x2004080617x00077.avi (320×240 px, 10.0 FPS, 53 frames)",
        "method": "Video stream ingestion via cv2.VideoCapture dan frame sampling sekuensial (3 frame pertama).",
        "tools": ["OpenCV (cv2)", "Google Colab Drive", "cv2_imshow", "PIL"],
        "image_captions": [
            "Frame sampel #1 dari stream CCTV (320×240 px)",
            "Frame sampel #2 dari stream CCTV (320×240 px)",
            "Frame sampel #3 dari stream CCTV (320×240 px)",
        ],
    },
    {
        "filename": "model_training.ipynb",
        "id": "model_training",
        "order": 2,
        "module_tag": "MODUL 02",
        "title": "YOLOv8n Training & ONNX Export",
        "subtitle": "Pelatihan model deteksi objek berbasis YOLOv8n dan ekspor ke format ONNX.",
        "summary": (
            "Melatih model YOLOv8n (129 layer, 3.15M parameter, 8.9 GFLOPs) pada dataset "
            "coco8.yaml selama 5 epoch dengan ukuran input 640×640, mengevaluasi metrik "
            "validasi per kelas, lalu mengekspor bobot terbaik (best.pt) ke format ONNX."
        ),
        "dataset": "coco8.yaml (4 validation images, 17 instances, 6 kelas terdeteksi saat validasi)",
        "method": "Transfer learning YOLOv8n (5 epochs, imgsz=640, batch=16) + validasi mAP + ONNX export (opset 18).",
        "tools": ["Ultralytics YOLOv8n", "PyTorch", "ONNX", "onnxslim", "Google Colab Drive"],
        "image_captions": [],
    },
    {
        "filename": "object_detection.ipynb",
        "id": "object_detection",
        "order": 3,
        "module_tag": "MODUL 03",
        "title": "Custom Object Detection Inference",
        "subtitle": "Inferensi model terlatih (best.pt) pada video CCTV dengan anotasi Supervision.",
        "summary": (
            "Menjalankan inferensi menggunakan bobot hasil training (best.pt) pada 3 frame "
            "pertama video CCTV, mengonversi hasil deteksi Ultralytics ke format Supervision, "
            "serta menggambar bounding box dan label confidence score."
        ),
        "dataset": "cctv052x2004080617x00077.avi + bobot best.pt (traffic_custom)",
        "method": "Frame-by-frame YOLO inference + sv.Detections.from_ultralytics + BoxAnnotator & LabelAnnotator.",
        "tools": ["Ultralytics YOLO", "Supervision (sv)", "OpenCV (cv2)", "cv2_imshow"],
        "image_captions": [
            "Hasil deteksi objek frame #1 dengan bounding box & confidence label",
            "Hasil deteksi objek frame #2 dengan bounding box & confidence label",
            "Hasil deteksi objek frame #3 dengan bounding box & confidence label",
        ],
    },
    {
        "filename": "object_tracking (2).ipynb",
        "id": "object_tracking",
        "order": 4,
        "module_tag": "MODUL 04",
        "title": "Multi-Object Tracking & Density Heatmap",
        "subtitle": "Pelacakan kendaraan lintas frame dengan ByteTrack dan pemetaan kepadatan lalu lintas.",
        "summary": (
            "Melakukan pelacakan multi-objek pada video lalu lintas menggunakan YOLOv8n dan "
            "ByteTrack untuk kelas kendaraan COCO (car, motorcycle, bus, truck), menampilkan "
            "jejak lintasan (trace), serta mengakumulasi titik pusat deteksi menjadi Traffic Density Heatmap."
        ),
        "dataset": "traffic_sample.mp4 (Intel IoT DevKit car-detection.mp4, 2.68 MB, 377 frames)",
        "method": "YOLOv8n + ByteTrack (conf=0.1, classes=[2,3,5,7]) + TraceAnnotator + akumulasi heatmap cv2.circle & COLORMAP_JET.",
        "tools": ["Ultralytics YOLOv8n", "ByteTrack", "Supervision 0.30.0", "OpenCV", "NumPy", "Matplotlib", "FFmpeg"],
        "image_captions": [
            "Traffic Density Heatmap hasil akumulasi koordinat pusat kendaraan pada background frame",
        ],
    },
    {
        "filename": "vehicle_counting.ipynb",
        "id": "vehicle_counting",
        "order": 5,
        "module_tag": "MODUL 05",
        "title": "LineZone & PolygonZone Counting",
        "subtitle": "Penghitungan arus kendaraan (IN/OUT) dan okupansi area jalan berbasis zona virtual.",
        "summary": (
            "Mengimplementasikan dua metode penghitungan kendaraan pada video jalan raya: "
            "LineZone pada ketinggian 65% frame untuk menghitung arus masuk/keluar (IN/OUT), "
            "serta PolygonZone berbentuk trapesium untuk memantau jumlah kendaraan di dalam area jalur."
        ),
        "dataset": "vehicles.mp4 (Roboflow Supervision sample, 33.71 MB)",
        "method": "YOLOv8n + ByteTrack + sv.LineZone (BOTTOM_CENTER) & sv.PolygonZone occupancy counting.",
        "tools": ["Ultralytics YOLOv8n", "Supervision", "OpenCV", "NumPy", "FFmpeg"],
        "image_captions": [],
    },
    {
        "filename": "Modul_06_Turn_Analytics_(3)_(1) (1).ipynb",
        "id": "turn_analytics",
        "order": 6,
        "module_tag": "MODUL 06",
        "title": "Intersection Turn Analytics",
        "subtitle": "Klasifikasi manuver belok kendaraan di persimpangan 4-arah berbasis State Machine.",
        "summary": (
            "Menganalisis pergerakan kendaraan di persimpangan empat arah (North, South, East, West) "
            "menggunakan YOLOv8s (imgsz=1280) + ByteTrack dan State Machine (UNKNOWN → ENTERED → COMPLETED) "
            "untuk mengklasifikasikan arah Straight, Left, Right, dan U-Turn beserta ekspor turn_records.csv."
        ),
        "dataset": "cctv.mp4 (98.7 MB, 2304×1440 px @ 22.8 FPS, 1448 frames)",
        "method": "YOLOv8s + ByteTrack + 4-Way Entry/Exit Polygon Zones + TurnAnalyzer State Machine.",
        "tools": ["Ultralytics YOLOv8s", "ByteTrack", "Supervision", "OpenCV", "Pandas", "Matplotlib", "FFmpeg"],
        "image_captions": [
            "Diagram pie distribusi arah belok kendaraan (Straight 32 vs Left 19)",
            "Visualisasi overlay 4-way entry/exit zones pada frame persimpangan CCTV",
        ],
    },
    {
        "filename": "Tugas_Modul_07_Speed_Estimation_(1) (2).ipynb",
        "id": "speed_estimation",
        "order": 7,
        "module_tag": "MODUL 07",
        "title": "Homography Speed Estimation",
        "subtitle": "Estimasi kecepatan kendaraan (km/jam) dengan Perspective Transform & EMA Smoothing.",
        "summary": (
            "Mengonversi koordinat piksel kamera CCTV ke koordinat dunia nyata (14m × 25m) menggunakan "
            "Homography Matrix 3×3, menghitung kecepatan tiap kendaraan dengan EMA smoothing dan sanity check, "
            "mendeteksi pelanggaran batas kecepatan (50 km/jam) dengan hysteresis ±5 km/jam, serta menghasilkan statistik persentil."
        ),
        "dataset": "cctv.mp4 (49.9 MB, 2304×1440 px @ 20.42 FPS, 762 frames, ~37.3 detik)",
        "method": "Homography Perspective Transform + YOLOv8n + ByteTrack + RobustSpeedEstimator (EMA α=0.3) + SpeedingDetector (hysteresis ±5 km/h).",
        "tools": ["Ultralytics YOLOv8n", "ByteTrack", "Supervision", "OpenCV", "NumPy", "Pandas", "Matplotlib", "FFmpeg"],
        "image_captions": [
            "Kalibrasi trapezoid jalan dan hasil transformasi Bird's Eye View (14m × 25m)",
            "Cuplikan 4 keyframe hasil estimasi kecepatan dengan HUD statistik dan mini radar",
            "Distribusi kecepatan kendaraan (Histogram & Boxplot) serta batas 50 km/jam",
        ],
    },
]


def _read_text_outputs(nb: Dict[str, Any]) -> str:
    """Gabungkan seluruh output teks (stream, text/plain) dari semua cell notebook."""
    chunks: List[str] = []
    for cell in nb.get("cells", []):
        for out in cell.get("outputs", []):
            if "text" in out:
                txt = out["text"]
                chunks.append("".join(txt) if isinstance(txt, list) else str(txt))
            data = out.get("data", {})
            if "text/plain" in data:
                tp = data["text/plain"]
                chunks.append("".join(tp) if isinstance(tp, list) else str(tp))
    return "\n".join(chunks)


def _read_html_tables(nb: Dict[str, Any]) -> List[List[List[str]]]:
    """Ekstrak baris tabel HTML (<tbody><tr><td>...) dari output dataframe notebook."""
    tables: List[List[List[str]]] = []
    for cell in nb.get("cells", []):
        for out in cell.get("outputs", []):
            data = out.get("data", {})
            if "text/html" not in data:
                continue
            raw_html = data["text/html"]
            html_str = "".join(raw_html) if isinstance(raw_html, list) else str(raw_html)
            tbody_match = re.search(r"<tbody>(.*?)</tbody>", html_str, re.DOTALL)
            if not tbody_match:
                continue
            rows: List[List[str]] = []
            for tr in re.findall(r"<tr>(.*?)</tr>", tbody_match.group(1), re.DOTALL):
                tds = [re.sub(r"<[^>]+>", "", td).strip() for td in re.findall(r"<td>(.*?)</td>", tr, re.DOTALL)]
                if tds:
                    rows.append(tds)
            if rows:
                tables.append(rows)
    return tables


def _extract_images(nb: Dict[str, Any], nb_id: str, captions: List[str]) -> List[Dict[str, str]]:
    """Ekstrak gambar output PNG/JPEG dari notebook ke assets/images/ tanpa duplikasi."""
    extracted: List[Dict[str, str]] = []
    img_idx = 0

    for cell_idx, cell in enumerate(nb.get("cells", [])):
        for out_idx, out in enumerate(cell.get("outputs", [])):
            data = out.get("data", {})
            mime = None
            ext = None
            if "image/png" in data:
                mime = "image/png"
                ext = "png"
            elif "image/jpeg" in data:
                mime = "image/jpeg"
                ext = "jpg"
            if not mime:
                continue

            raw_b64 = data[mime]
            b64_str = "".join(raw_b64) if isinstance(raw_b64, list) else str(raw_b64)
            img_bytes = base64.b64decode(b64_str)

            img_idx += 1
            filename = f"{nb_id}_img_{img_idx:02d}.{ext}"
            target_path = IMAGES_DIR / filename
            target_path.write_bytes(img_bytes)

            caption = (
                captions[img_idx - 1]
                if img_idx - 1 < len(captions)
                else f"Output visualisasi #{img_idx} (Cell {cell_idx})"
            )
            extracted.append(
                {
                    "path": f"assets/images/{filename}",
                    "filename": filename,
                    "caption": caption,
                    "cell_index": cell_idx,
                    "output_index": out_idx,
                }
            )
    return extracted


def _parse_notebook_specifics(
    nb_id: str, full_text: str, html_tables: List[List[List[str]]]
) -> Dict[str, Any]:
    """Ekstrak metrik, tabel, dan log penting yang benar-benar ada pada output notebook."""
    metrics: Dict[str, Any] = {}
    tables: Dict[str, Any] = {}
    logs: List[str] = []

    if nb_id == "ingest":
        m = re.search(r"Video ok\.\s*FPS:\s*([\d.]+),\s*Total:\s*(\d+)\s*frames", full_text)
        if m:
            metrics["fps"] = float(m.group(1))
            metrics["total_frames"] = int(m.group(2))
        metrics["resolution"] = "320×240"
        metrics["sampled_frames"] = 3
        logs = [line.strip() for line in full_text.splitlines() if "Mounted" in line or "Video ok" in line]

    elif nb_id == "model_training":
        epochs_data = []
        epoch_pattern = re.compile(
            r"(\d+)/5\s+\S+\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+\d+\s+640:.*?\n"
            r".*?\n"
            r"\s*all\s+\d+\s+\d+\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)",
            re.MULTILINE,
        )
        for m in epoch_pattern.finditer(full_text):
            epochs_data.append(
                {
                    "epoch": int(m.group(1)),
                    "box_loss": float(m.group(2)),
                    "cls_loss": float(m.group(3)),
                    "dfl_loss": float(m.group(4)),
                    "precision": float(m.group(5)),
                    "recall": float(m.group(6)),
                    "map50": float(m.group(7)),
                    "map50_95": float(m.group(8)),
                }
            )
        tables["epochs"] = epochs_data

        class_data = []
        val_section = full_text.split("Validating ")[-1] if "Validating " in full_text else ""
        class_pattern = re.compile(
            r"^\s*(all|person|dog|horse|elephant|umbrella|potted plant)\s+(\d+)\s+(\d+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)",
            re.MULTILINE,
        )
        for m in class_pattern.finditer(val_section):
            class_data.append(
                {
                    "class": m.group(1),
                    "images": int(m.group(2)),
                    "instances": int(m.group(3)),
                    "precision": float(m.group(4)),
                    "recall": float(m.group(5)),
                    "map50": float(m.group(6)),
                    "map50_95": float(m.group(7)),
                }
            )
        tables["validation_classes"] = class_data

        metrics["epochs_completed"] = len(epochs_data)
        metrics["parameters"] = "3,157,200"
        metrics["gflops"] = 8.9
        metrics["best_pt_size_mb"] = 6.5
        metrics["best_onnx_size_mb"] = 12.3
        if class_data:
            all_row = next((r for r in class_data if r["class"] == "all"), None)
            if all_row:
                metrics["final_precision"] = all_row["precision"]
                metrics["final_recall"] = all_row["recall"]
                metrics["final_map50"] = all_row["map50"]
                metrics["final_map50_95"] = all_row["map50_95"]
        logs = [
            "5 epochs completed in 0.009 hours.",
            "Model summary: 129 layers, 3,157,200 parameters, 8.9 GFLOPs",
            "ONNX: export success ✅ 2.4s, saved as best.onnx (12.3 MB)",
        ]

    elif nb_id == "object_detection":
        metrics["sampled_frames"] = 3
        metrics["resolution"] = "320×240"
        metrics["model_weights"] = "traffic_custom/weights/best.pt"
        logs = [line.strip() for line in full_text.splitlines() if "Mounted" in line or "PIL.Image" in line]

    elif nb_id == "object_tracking":
        m_veh = re.search(r"Total kendaraan terdeteksi:\s*(\d+)", full_text)
        m_time = re.search(r"Waktu proses:\s*([\d.]+)\s*detik\s*\(([\d.]+)\s*FPS\)", full_text)
        m_size = re.search(r"Download sukses:\s*\S+\s*\(([\d.]+)\s*MB\)", full_text)
        if m_veh:
            metrics["total_vehicles_tracked"] = int(m_veh.group(1))
        if m_time:
            metrics["processing_time_sec"] = float(m_time.group(1))
            metrics["processing_fps"] = float(m_time.group(2))
        if m_size:
            metrics["video_size_mb"] = float(m_size.group(1))
        metrics["total_frames"] = 377
        logs = [
            line.strip()
            for line in full_text.splitlines()
            if any(k in line for k in ("Download sukses", "Processed frame", "Total kendaraan", "Waktu proses"))
        ]

    elif nb_id == "vehicle_counting":
        m_io = re.search(r"Selesai!\s*IN=(\d+),\s*OUT=(\d+)", full_text)
        m_size = re.search(r"Video siap\s*\(([\d.]+)\s*MB\)", full_text)
        if m_io:
            metrics["line_in"] = int(m_io.group(1))
            metrics["line_out"] = int(m_io.group(2))
            metrics["line_total"] = int(m_io.group(1)) + int(m_io.group(2))
        if m_size:
            metrics["video_size_mb"] = float(m_size.group(1))
        logs = [
            line.strip()
            for line in full_text.splitlines()
            if any(k in line for k in ("Status: Video siap", "Selesai! IN=", "Selesai PolygonZone"))
        ]

    elif nb_id == "turn_analytics":
        for key in ("Straight", "Left", "Right", "Uturn"):
            m = re.search(rf"{key}\s*:\s*(\d+)", full_text)
            if m:
                metrics[key.lower()] = int(m.group(1))
        m_tot = re.search(r"Total Belokan Terdeteksi:\s*(\d+)", full_text)
        if m_tot:
            metrics["total_turns"] = int(m_tot.group(1))
        m_vid = re.search(r"Video input:\s*(\d+x\d+)\s*@\s*([\d.]+)\s*FPS,\s*total\s*(\d+)\s*frames", full_text)
        if m_vid:
            metrics["resolution"] = m_vid.group(1)
            metrics["fps"] = float(m_vid.group(2))
            metrics["total_frames"] = int(m_vid.group(3))
        m_dur = re.search(r"Selesai dalam\s*([\d.]+)\s*detik", full_text)
        if m_dur:
            metrics["processing_time_sec"] = float(m_dur.group(1))

        # Parse turn_records dataframe rows from HTML table
        turn_rows = []
        if html_tables:
            for cols in html_tables[0]:
                if len(cols) >= 7:
                    turn_rows.append(
                        {
                            "tracker_id": int(cols[0]),
                            "entry_zone": cols[1],
                            "exit_zone": cols[2],
                            "turn_type": cols[3],
                            "entry_time_sec": float(cols[4]),
                            "exit_time_sec": float(cols[5]),
                            "duration_sec": float(cols[6]),
                        }
                    )
        tables["turn_records_sample"] = turn_rows
        logs = [
            line.strip()
            for line in full_text.splitlines()
            if any(
                k in line
                for k in (
                    "Video dataset siap",
                    "Video input:",
                    "Selesai dalam",
                    "Straight",
                    "Left",
                    "Total Belokan",
                )
            )
        ]

    elif nb_id == "speed_estimation":
        patterns = {
            "unique_vehicles": r"Total Kendaraan Terlacak\s*:\s*(\d+)\s*unit",
            "total_samples": r"Total Sampel Kecepatan\s*:\s*(\d+)\s*sampel",
            "mean_kmh": r"Rata-rata \(Mean\)\s*:\s*([\d.]+)\s*km/jam",
            "median_kmh": r"Median \(P50\)\s*:\s*([\d.]+)\s*km/jam",
            "stdev_kmh": r"Standar Deviasi\s*:\s*([\d.]+)\s*km/jam",
            "min_kmh": r"Kecepatan Minimum\s*:\s*([\d.]+)\s*km/jam",
            "max_kmh": r"Kecepatan Maksimum\s*:\s*([\d.]+)\s*km/jam",
            "p85_kmh": r"Persentil 85 \(P85\)\s*:\s*([\d.]+)\s*km/jam",
            "p95_kmh": r"Persentil 95 \(P95\)\s*:\s*([\d.]+)\s*km/jam",
            "speeding_events": r"Pelanggaran \(> 50 km/h\)\s*:\s*(\d+)\s*event",
        }
        for k, pat in patterns.items():
            m = re.search(pat, full_text)
            if m:
                val = m.group(1)
                metrics[k] = int(val) if k in ("unique_vehicles", "total_samples", "speeding_events") else float(val)

        m_proc = re.search(r"Selesai memproses (\d+) frame dalam ([\d.]+) detik \(([\d.]+) FPS\)", full_text)
        if m_proc:
            metrics["total_frames"] = int(m_proc.group(1))
            metrics["processing_time_sec"] = float(m_proc.group(2))
            metrics["processing_fps"] = float(m_proc.group(3))

        metrics["speed_limit_kmh"] = 50.0
        metrics["reprojection_error_m"] = 0.0

        speed_rows = []
        if html_tables:
            for cols in html_tables[0]:
                if len(cols) >= 7:
                    speed_rows.append(
                        {
                            "tracker_id": int(cols[0]),
                            "avg_speed_kmh": float(cols[1]),
                            "median_speed_kmh": float(cols[2]),
                            "max_speed_kmh": float(cols[3]),
                            "min_speed_kmh": float(cols[4]),
                            "samples": int(cols[5]),
                            "exceeded_limit": cols[6].lower() in ("true", "yes", "1"),
                        }
                    )
        tables["speed_records"] = speed_rows
        logs = [
            line.strip()
            for line in full_text.splitlines()
            if any(
                k in line
                for k in (
                    "Device aktif:",
                    "Metadata Video",
                    "Max Error:",
                    "Selesai memproses",
                    "Tercatat",
                )
            )
        ]

    return {"metrics": metrics, "tables": tables, "logs": logs}


def main() -> None:
    IMAGES_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    # Bersihkan gambar lama di assets/images agar sinkron
    for old_img in IMAGES_DIR.glob("*"):
        if old_img.is_file():
            old_img.unlink()

    notebooks_out: List[Dict[str, Any]] = []
    total_images = 0

    for item in NOTEBOOK_CATALOG:
        nb_path = ROOT_DIR / item["filename"]
        if not nb_path.exists():
            raise FileNotFoundError(f"Notebook tidak ditemukan: {nb_path}")

        with nb_path.open("r", encoding="utf-8") as f:
            nb = json.load(f)

        cells = nb.get("cells", [])
        md_cells = sum(1 for c in cells if c.get("cell_type") == "markdown")
        code_cells = sum(1 for c in cells if c.get("cell_type") == "code")

        full_text = _read_text_outputs(nb)
        html_tables = _read_html_tables(nb)
        images = _extract_images(nb, item["id"], item["image_captions"])
        total_images += len(images)
        parsed = _parse_notebook_specifics(item["id"], full_text, html_tables)

        notebooks_out.append(
            {
                "id": item["id"],
                "order": item["order"],
                "module_tag": item["module_tag"],
                "filename": item["filename"],
                "title": item["title"],
                "subtitle": item["subtitle"],
                "summary": item["summary"],
                "dataset": item["dataset"],
                "method": item["method"],
                "tools": item["tools"],
                "cell_stats": {
                    "total_cells": len(cells),
                    "markdown_cells": md_cells,
                    "code_cells": code_cells,
                },
                "metrics": parsed["metrics"],
                "tables": parsed["tables"],
                "logs": parsed["logs"],
                "images": images,
            }
        )

    payload = {
        "author": "Aisha Sabina",
        "role": "Computer Vision & Traffic Analyst",
        "portfolio_title": "Traffic Vision Portfolio",
        "total_notebooks": len(notebooks_out),
        "total_images": total_images,
        "notebooks": notebooks_out,
    }

    with OUTPUT_JSON.open("w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

    print(f"✅ Berhasil mengekstrak {len(notebooks_out)} notebook dan {total_images} gambar.")
    print(f"📄 JSON tersimpan di: {OUTPUT_JSON.relative_to(ROOT_DIR)}")


if __name__ == "__main__":
    main()
