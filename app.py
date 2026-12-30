"""
app.py
Dashboard Portofolio Computer Vision & Traffic Analyst — Aisha Sabina
Membaca metadata, metrik, tabel, dan visualisasi statis dari data/notebooks_data.json
serta assets/images/ (tanpa eksekusi ulang notebook atau model).
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any, Dict, List

import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

ROOT_DIR = Path(__file__).resolve().parent
DATA_PATH = ROOT_DIR / "data" / "notebooks_data.json"

st.set_page_config(
    page_title="Aisha Sabina — Traffic Vision Portfolio",
    page_icon="🚦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------------------------------------------------------------------
# Editorial Design System (Warm Off-White, Ambient Glow, Frosted-Paper Cards)
# ---------------------------------------------------------------------------
CUSTOM_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500;600&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap');

:root {
    --bg-base: #FAF9F6;
    --ink-primary: #1E1B18;
    --ink-secondary: #57524C;
    --ink-muted: #847E76;
    --accent-purple: #6D5BD0;
    --accent-blue: #3B82F6;
    --card-bg: rgba(255, 255, 255, 0.72);
    --card-border: rgba(30, 27, 24, 0.08);
}

/* Transparent Streamlit Header */
header[data-testid="stHeader"] {
    background: transparent !important;
    box-shadow: none !important;
}

/* Warm Off-White + Soft Grainy Purple-to-Blue Ambient Gradient Glow */
.stApp {
    background-color: var(--bg-base);
    background-image:
        radial-gradient(circle at 12% 10%, rgba(167, 139, 250, 0.22) 0%, transparent 42%),
        radial-gradient(circle at 88% 14%, rgba(96, 165, 250, 0.20) 0%, transparent 44%),
        radial-gradient(circle at 52% 88%, rgba(196, 181, 253, 0.16) 0%, transparent 48%),
        repeating-radial-gradient(circle at 0 0, rgba(30, 27, 24, 0.012) 0, rgba(30, 27, 24, 0.012) 1px, transparent 1px, transparent 4px);
    color: var(--ink-primary);
    font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
}

/* Sidebar Styling */
section[data-testid="stSidebar"] {
    background: rgba(250, 249, 246, 0.88) !important;
    backdrop-filter: blur(18px);
    border-right: 1px solid var(--card-border);
}

/* Do NOT override Material Icon font-family (prevents 'keyboard_double_arrow_left' text bug) */
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] .stMarkdown {
    color: var(--ink-primary);
    font-family: 'Plus Jakarta Sans', sans-serif;
}

section[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 0.25rem;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label {
    padding: 0.38rem 0.55rem;
    border-radius: 8px;
    transition: background-color 0.15s ease;
    font-size: 0.88rem;
}

section[data-testid="stSidebar"] div[role="radiogroup"] label:hover {
    background: rgba(109, 91, 208, 0.07);
}

.sidebar-footnote {
    font-family: 'Plus Jakarta Sans', sans-serif;
    font-size: 0.72rem;
    line-height: 1.45;
    color: var(--ink-muted);
}

.sidebar-footnote code {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.67rem;
    padding: 0.06rem 0.28rem;
    border-radius: 4px;
    background: rgba(30, 27, 24, 0.05);
    color: var(--ink-secondary);
}

/* Typography */
h1, h2, h3, .editorial-serif {
    font-family: 'Instrument Serif', Georgia, serif !important;
    color: var(--ink-primary) !important;
    letter-spacing: -0.01em;
}

.mono-text {
    font-family: 'JetBrains Mono', monospace !important;
}

/* Hero & Section Titles */
.hero-kicker {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.78rem;
    font-weight: 500;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: var(--accent-purple);
    margin-bottom: 0.5rem;
}

.hero-title {
    font-family: 'Instrument Serif', Georgia, serif;
    font-size: clamp(2.4rem, 4.2vw, 3.6rem);
    line-height: 1.06;
    color: var(--ink-primary);
    margin: 0 0 0.75rem 0;
    font-weight: 400;
}

.hero-subtitle {
    font-size: 1.05rem;
    line-height: 1.6;
    color: var(--ink-secondary);
    max-width: 760px;
    margin-bottom: 1.5rem;
}

/* Frosted-Paper Cards */
.frosted-card {
    background: var(--card-bg);
    backdrop-filter: blur(14px);
    -webkit-backdrop-filter: blur(14px);
    border: 1px solid var(--card-border);
    border-radius: 16px;
    padding: 1.25rem 1.4rem;
    box-shadow: 0 8px 30px rgba(30, 27, 24, 0.04);
    margin-bottom: 1rem;
}

.kpi-label {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--ink-muted);
    margin-bottom: 0.25rem;
}

.kpi-value {
    font-family: 'Instrument Serif', Georgia, serif;
    font-size: 2.15rem;
    line-height: 1.1;
    color: var(--ink-primary);
}

.kpi-sub {
    font-size: 0.82rem;
    color: var(--ink-secondary);
    margin-top: 0.25rem;
}

/* Tool Pills */
.pill-row {
    display: flex;
    flex-wrap: wrap;
    gap: 0.45rem;
    margin-top: 0.4rem;
}

.tool-pill {
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.75rem;
    padding: 0.26rem 0.65rem;
    border-radius: 999px;
    background: rgba(109, 91, 208, 0.08);
    border: 1px solid rgba(109, 91, 208, 0.20);
    color: #3D2E8C;
}

.module-badge {
    display: inline-block;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    padding: 0.2rem 0.6rem;
    border-radius: 6px;
    background: rgba(59, 130, 246, 0.10);
    color: #1D4ED8;
    border: 1px solid rgba(59, 130, 246, 0.22);
    margin-bottom: 0.5rem;
}

.section-heading {
    font-family: 'Instrument Serif', Georgia, serif;
    font-size: 1.65rem;
    color: var(--ink-primary);
    margin: 1.4rem 0 0.75rem 0;
    border-bottom: 1px solid var(--card-border);
    padding-bottom: 0.35rem;
}

/* Dataframe & Image captions */
.stImage > div > div > p {
    color: var(--ink-secondary) !important;
    font-size: 0.86rem !important;
}
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

INK = "#1E1B18"
PALETTE = ["#6D5BD0", "#3B82F6", "#10B981", "#F59E0B", "#EC4899", "#6366F1"]


@st.cache_data
def load_portfolio_data() -> Dict[str, Any]:
    with DATA_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def style_plotly(fig: go.Figure, height: int = 380) -> go.Figure:
    """Pastikan seluruh teks, angka, sumbu, dan legenda Plotly berkontras gelap (#1E1B18)."""
    fig.update_layout(
        template="plotly_white",
        height=height,
        paper_bgcolor="rgba(255,255,255,0.0)",
        plot_bgcolor="rgba(255,255,255,0.55)",
        font=dict(family="Plus Jakarta Sans, sans-serif", color=INK, size=12),
        title_font=dict(family="Instrument Serif, Georgia, serif", color=INK, size=20),
        legend=dict(font=dict(color=INK), bgcolor="rgba(255,255,255,0.7)"),
        margin=dict(l=40, r=24, t=54, b=40),
    )
    fig.update_xaxes(
        tickfont=dict(color=INK),
        title_font=dict(color=INK),
        gridcolor="rgba(30,27,24,0.08)",
        linecolor="rgba(30,27,24,0.20)",
    )
    fig.update_yaxes(
        tickfont=dict(color=INK),
        title_font=dict(color=INK),
        gridcolor="rgba(30,27,24,0.08)",
        linecolor="rgba(30,27,24,0.20)",
    )
    return fig


def render_kpi_card(label: str, value: str, sub: str = "") -> None:
    st.markdown(
        f"""
        <div class="frosted-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-sub">{sub}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_overview(data: Dict[str, Any]) -> None:
    notebooks: List[Dict[str, Any]] = data["notebooks"]

    st.markdown(
        """
        <div class="hero-kicker">COMPUTER VISION · TRAFFIC ANALYTICS PORTFOLIO</div>
        <h1 class="hero-title">Aisha Sabina</h1>
        <p class="hero-subtitle">
            Dokumentasi interaktif seluruh eksperimen Computer Vision &amp; Traffic Analysis—mulai dari
            video ingestion, pelatihan model YOLOv8, multi-object tracking dengan ByteTrack,
            penghitungan arus kendaraan, analisis belokan persimpangan, hingga estimasi kecepatan berbasis homografi.
        </p>
        """,
        unsafe_allow_html=True,
    )

    # Top Portfolio KPIs
    total_tools = len({t for nb in notebooks for t in nb["tools"]})
    total_cells = sum(nb["cell_stats"]["total_cells"] for nb in notebooks)

    c1, c2, c3, c4 = st.columns(4)
    with c1:
        render_kpi_card("MODUL NOTEBOOK", str(data["total_notebooks"]), "Modul 01 – Modul 07")
    with c2:
        render_kpi_card("VISUALISASI OUTPUT", str(data["total_images"]), "Diekstrak ke assets/images")
    with c3:
        render_kpi_card("TOTAL SEL EKSPERIMEN", str(total_cells), "Markdown & Python Cells")
    with c4:
        render_kpi_card("STACK & LIBRARY", str(total_tools), "YOLO, Supervision, OpenCV")

    # Cross-Notebook Pipeline Comparison Chart
    st.markdown('<div class="section-heading">Ringkasan Pipeline &amp; Kompleksitas Modul</div>', unsafe_allow_html=True)

    col_chart1, col_chart2 = st.columns(2)

    with col_chart1:
        pipeline_df = pd.DataFrame(
            [
                {
                    "Modul": nb["module_tag"],
                    "Judul": nb["title"],
                    "Code Cells": nb["cell_stats"]["code_cells"],
                    "Markdown Cells": nb["cell_stats"]["markdown_cells"],
                    "Output Gambar": len(nb["images"]),
                }
                for nb in notebooks
            ]
        )
        fig_cells = px.bar(
            pipeline_df,
            x="Modul",
            y=["Code Cells", "Markdown Cells", "Output Gambar"],
            barmode="group",
            title="Struktur Sel &amp; Output Visualisasi per Modul",
            color_discrete_sequence=[PALETTE[0], PALETTE[1], PALETTE[2]],
            hover_data=["Judul"],
        )
        st.plotly_chart(style_plotly(fig_cells), use_container_width=True, theme=None)

    with col_chart2:
        # Compare key traffic metrics across analytical modules
        summary_rows = []
        for nb in notebooks:
            m = nb["metrics"]
            if "total_frames" in m:
                summary_rows.append(
                    {
                        "Modul": nb["module_tag"],
                        "Total Frames": m["total_frames"],
                        "Judul": nb["title"],
                    }
                )
        frames_df = pd.DataFrame(summary_rows)
        fig_frames = px.bar(
            frames_df,
            x="Modul",
            y="Total Frames",
            text="Total Frames",
            title="Skala Dataset Video (Jumlah Frame Diproses)",
            color="Modul",
            color_discrete_sequence=PALETTE,
            hover_data=["Judul"],
        )
        fig_frames.update_traces(textposition="outside", textfont=dict(color=INK))
        fig_frames.update_layout(showlegend=False)
        st.plotly_chart(style_plotly(fig_frames), use_container_width=True, theme=None)

    # Catalog Cards of All Notebooks
    st.markdown('<div class="section-heading">Daftar Modul &amp; Eksperimen</div>', unsafe_allow_html=True)
    for idx in range(0, len(notebooks), 2):
        cols = st.columns(2)
        for j, col in enumerate(cols):
            if idx + j >= len(notebooks):
                continue
            nb = notebooks[idx + j]
            pills_html = "".join(f'<span class="tool-pill">{t}</span>' for t in nb["tools"][:5])
            with col:
                st.markdown(
                    f"""
                    <div class="frosted-card">
                        <span class="module-badge">{nb["module_tag"]}</span>
                        <h3 style="margin:0.15rem 0 0.35rem 0; font-size:1.45rem;">{nb["title"]}</h3>
                        <p style="color:#57524C; font-size:0.92rem; line-height:1.5; margin-bottom:0.65rem;">
                            {nb["summary"]}
                        </p>
                        <div class="mono-text" style="font-size:0.78rem; color:#847E76; margin-bottom:0.45rem;">
                            📄 {nb["filename"]} · 🖼️ {len(nb["images"])} gambar
                        </div>
                        <div class="pill-row">{pills_html}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


def render_notebook_charts(nb: Dict[str, Any]) -> None:
    """Render grafik interaktif Plotly berdasarkan data/output aktual masing-masing notebook."""
    nb_id = nb["id"]
    m = nb["metrics"]
    tables = nb["tables"]

    if nb_id == "ingest":
        st.markdown('<div class="section-heading">Metrik Stream Video</div>', unsafe_allow_html=True)
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            render_kpi_card("FPS", f"{m.get('fps', 0):.1f}", "Frame rate stream")
        with c2:
            render_kpi_card("TOTAL FRAMES", str(m.get("total_frames", 0)), "Durasi ~5.3 detik")
        with c3:
            render_kpi_card("RESOLUSI", str(m.get("resolution", "-")), "RGB Frame")
        with c4:
            render_kpi_card("SAMPEL FRAME", str(m.get("sampled_frames", 0)), "Frame diekstrak")

    elif nb_id == "model_training":
        st.markdown('<div class="section-heading">Metrik Pelatihan &amp; Validasi YOLOv8n</div>', unsafe_allow_html=True)
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            render_kpi_card("mAP@50 (ALL)", f"{m.get('final_map50', 0):.3f}", "Validasi best.pt")
        with c2:
            render_kpi_card("mAP@50-95", f"{m.get('final_map50_95', 0):.3f}", "Validasi COCO8")
        with c3:
            render_kpi_card("PRECISION / RECALL", f"{m.get('final_precision', 0):.2f} / {m.get('final_recall', 0):.2f}", "4 images, 17 instances")
        with c4:
            render_kpi_card("ONNX EXPORT", f"{m.get('best_onnx_size_mb', 0)} MB", f"best.pt {m.get('best_pt_size_mb', 0)} MB")

        epochs_df = pd.DataFrame(tables.get("epochs", []))
        classes_df = pd.DataFrame(tables.get("validation_classes", []))

        col1, col2 = st.columns(2)
        if not epochs_df.empty:
            with col1:
                fig_loss = px.line(
                    epochs_df,
                    x="epoch",
                    y=["box_loss", "cls_loss", "dfl_loss"],
                    markers=True,
                    title="Training Loss per Epoch (YOLOv8n)",
                    color_discrete_sequence=[PALETTE[0], PALETTE[1], PALETTE[3]],
                )
                st.plotly_chart(style_plotly(fig_loss), use_container_width=True, theme=None)

        if not classes_df.empty:
            with col2:
                fig_cls = px.bar(
                    classes_df,
                    x="class",
                    y=["precision", "recall", "map50"],
                    barmode="group",
                    title="Performa Validasi per Kelas (coco8.yaml)",
                    color_discrete_sequence=[PALETTE[1], PALETTE[2], PALETTE[0]],
                )
                st.plotly_chart(style_plotly(fig_cls), use_container_width=True, theme=None)

            with st.expander("Lihat Tabel Lengkap Validasi & Epoch"):
                st.dataframe(epochs_df, use_container_width=True, hide_index=True)
                st.dataframe(classes_df, use_container_width=True, hide_index=True)

    elif nb_id == "object_detection":
        st.markdown('<div class="section-heading">Ringkasan Inferensi Model Kustom</div>', unsafe_allow_html=True)
        c1, c2, c3 = st.columns(3)
        with c1:
            render_kpi_card("BOBOT MODEL", "best.pt", "traffic_custom/weights")
        with c2:
            render_kpi_card("RESOLUSI FRAME", str(m.get("resolution", "-")), "CCTV AVI stream")
        with c3:
            render_kpi_card("FRAME TERANOTASI", str(m.get("sampled_frames", 0)), "Box + Label Annotator")

    elif nb_id == "object_tracking":
        st.markdown('<div class="section-heading">Performa Multi-Object Tracking (ByteTrack)</div>', unsafe_allow_html=True)
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            render_kpi_card("KENDARAAN UNIK", str(m.get("total_vehicles_tracked", 0)), "ID unik ByteTrack")
        with c2:
            render_kpi_card("TOTAL FRAMES", str(m.get("total_frames", 0)), f"Video {m.get('video_size_mb', 0)} MB")
        with c3:
            render_kpi_card("WAKTU PROSES", f"{m.get('processing_time_sec', 0):.2f} s", "Durasi inferensi")
        with c4:
            render_kpi_card("KECEPATAN PROSES", f"{m.get('processing_fps', 0):.1f} FPS", "YOLOv8n + ByteTrack")

    elif nb_id == "vehicle_counting":
        st.markdown('<div class="section-heading">Hasil Penghitungan Arus LineZone</div>', unsafe_allow_html=True)
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            render_kpi_card("ARUS MASUK (IN)", str(m.get("line_in", 0)), "Melewati garis 65% H")
        with c2:
            render_kpi_card("ARUS KELUAR (OUT)", str(m.get("line_out", 0)), "Melewati garis 65% H")
        with c3:
            render_kpi_card("TOTAL CROSSING", str(m.get("line_total", 0)), "Akumulasi IN + OUT")
        with c4:
            render_kpi_card("DATASET VIDEO", f"{m.get('video_size_mb', 0)} MB", "vehicles.mp4")

        io_df = pd.DataFrame(
            [
                {"Arah": "Masuk (IN)", "Jumlah Kendaraan": m.get("line_in", 0)},
                {"Arah": "Keluar (OUT)", "Jumlah Kendaraan": m.get("line_out", 0)},
            ]
        )
        fig_io = px.bar(
            io_df,
            x="Arah",
            y="Jumlah Kendaraan",
            text="Jumlah Kendaraan",
            color="Arah",
            title="Perbandingan Kendaraan Masuk (IN) vs Keluar (OUT)",
            color_discrete_sequence=[PALETTE[2], PALETTE[0]],
        )
        fig_io.update_traces(textposition="outside", textfont=dict(color=INK))
        fig_io.update_layout(showlegend=False)
        st.plotly_chart(style_plotly(fig_io, height=340), use_container_width=True, theme=None)

    elif nb_id == "turn_analytics":
        st.markdown('<div class="section-heading">Statistik &amp; Distribusi Belokan Persimpangan</div>', unsafe_allow_html=True)
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            render_kpi_card("TOTAL BELOKAN", str(m.get("total_turns", 0)), "State Machine selesai")
        with c2:
            render_kpi_card("STRAIGHT", str(m.get("straight", 0)), "Lurus melintasi simpang")
        with c3:
            render_kpi_card("LEFT TURN", str(m.get("left", 0)), "Belok kiri")
        with c4:
            render_kpi_card("WAKTU PROSES", f"{m.get('processing_time_sec', 0):.1f} s", f"{m.get('total_frames', 0)} frames")

        turn_counts = pd.DataFrame(
            [
                {"Arah": "Straight", "Jumlah": m.get("straight", 0)},
                {"Arah": "Left", "Jumlah": m.get("left", 0)},
                {"Arah": "Right", "Jumlah": m.get("right", 0)},
                {"Arah": "U-Turn", "Jumlah": m.get("uturn", 0)},
            ]
        )
        turn_records_df = pd.DataFrame(tables.get("turn_records_sample", []))

        col1, col2 = st.columns(2)
        with col1:
            fig_pie = px.pie(
                turn_counts[turn_counts["Jumlah"] > 0],
                names="Arah",
                values="Jumlah",
                hole=0.45,
                title="Proporsi Arah Belok Kendaraan",
                color_discrete_sequence=[PALETTE[2], PALETTE[3]],
            )
            fig_pie.update_traces(textfont=dict(color=INK))
            st.plotly_chart(style_plotly(fig_pie), use_container_width=True, theme=None)

        if not turn_records_df.empty:
            with col2:
                fig_dur = px.bar(
                    turn_records_df,
                    x=turn_records_df["tracker_id"].astype(str),
                    y="duration_sec",
                    color="turn_type",
                    title="Durasi Melintas per Tracker ID (15 Sampel Pertama)",
                    labels={"x": "Tracker ID", "duration_sec": "Durasi (detik)", "turn_type": "Arah"},
                    color_discrete_sequence=[PALETTE[0], PALETTE[2]],
                )
                st.plotly_chart(style_plotly(fig_dur), use_container_width=True, theme=None)

            with st.expander("Lihat Tabel Sampel turn_records.csv (15 Baris)"):
                st.dataframe(turn_records_df, use_container_width=True, hide_index=True)

    elif nb_id == "speed_estimation":
        st.markdown('<div class="section-heading">Statistik Kecepatan &amp; Persentil (km/jam)</div>', unsafe_allow_html=True)
        c1, c2, c3, c4 = st.columns(4)
        with c1:
            render_kpi_card("RATA-RATA (MEAN)", f"{m.get('mean_kmh', 0):.2f} km/h", f"Std Dev: {m.get('stdev_kmh', 0):.2f}")
        with c2:
            render_kpi_card("MEDIAN / P85", f"{m.get('median_kmh', 0):.1f} / {m.get('p85_kmh', 0):.1f}", "km/jam (P50 & P85)")
        with c3:
            render_kpi_card("MIN / MAX", f"{m.get('min_kmh', 0):.1f} – {m.get('max_kmh', 0):.1f}", "km/jam terukur")
        with c4:
            render_kpi_card("PELANGGARAN", str(m.get("speeding_events", 0)), f"Batas {m.get('speed_limit_kmh', 50):.0f} km/h")

        speed_df = pd.DataFrame(tables.get("speed_records", []))
        col1, col2 = st.columns(2)

        if not speed_df.empty:
            with col1:
                fig_spd = go.Figure()
                tid_labels = [f"ID #{tid}" for tid in speed_df["tracker_id"]]
                fig_spd.add_trace(
                    go.Bar(
                        name="Rata-rata (km/h)",
                        x=tid_labels,
                        y=speed_df["avg_speed_kmh"],
                        marker_color=PALETTE[0],
                    )
                )
                fig_spd.add_trace(
                    go.Bar(
                        name="Maksimum (km/h)",
                        x=tid_labels,
                        y=speed_df["max_speed_kmh"],
                        marker_color=PALETTE[1],
                    )
                )
                fig_spd.add_hline(
                    y=m.get("speed_limit_kmh", 50.0),
                    line_dash="dash",
                    line_color="#DC2626",
                    annotation_text="Batas 50 km/jam",
                    annotation_font_color="#DC2626",
                )
                fig_spd.update_layout(barmode="group", title="Kecepatan Rata-rata vs Maksimum per Kendaraan")
                st.plotly_chart(style_plotly(fig_spd), use_container_width=True, theme=None)

        with col2:
            pct_df = pd.DataFrame(
                [
                    {"Metrik": "Minimum", "Nilai (km/h)": m.get("min_kmh", 0)},
                    {"Metrik": "Mean", "Nilai (km/h)": m.get("mean_kmh", 0)},
                    {"Metrik": "Median (P50)", "Nilai (km/h)": m.get("median_kmh", 0)},
                    {"Metrik": "P85", "Nilai (km/h)": m.get("p85_kmh", 0)},
                    {"Metrik": "P95", "Nilai (km/h)": m.get("p95_kmh", 0)},
                    {"Metrik": "Maksimum", "Nilai (km/h)": m.get("max_kmh", 0)},
                ]
            )
            fig_pct = px.bar(
                pct_df,
                x="Metrik",
                y="Nilai (km/h)",
                text="Nilai (km/h)",
                title="Profil Persentil & Rentang Kecepatan (375 Sampel)",
                color="Metrik",
                color_discrete_sequence=PALETTE,
            )
            fig_pct.update_traces(texttemplate="%{text:.2f}", textposition="outside", textfont=dict(color=INK))
            fig_pct.update_layout(showlegend=False)
            st.plotly_chart(style_plotly(fig_pct), use_container_width=True, theme=None)

        if not speed_df.empty:
            with st.expander("Lihat Tabel Rekap Kecepatan per Kendaraan (speed_records.csv)"):
                st.dataframe(speed_df, use_container_width=True, hide_index=True)


def render_notebook_detail(nb: Dict[str, Any]) -> None:
    st.markdown(
        f"""
        <span class="module-badge">{nb["module_tag"]}</span>
        <h1 class="hero-title" style="font-size: clamp(2rem, 3.4vw, 2.9rem);">{nb["title"]}</h1>
        <p class="hero-subtitle">{nb["subtitle"]}</p>
        """,
        unsafe_allow_html=True,
    )

    # Experiment Metadata Card
    pills_html = "".join(f'<span class="tool-pill">{t}</span>' for t in nb["tools"])
    st.markdown(
        f"""
        <div class="frosted-card">
            <div style="display:grid; grid-template-columns: repeat(auto-fit, minmax(240px, 1fr)); gap: 1rem;">
                <div>
                    <div class="kpi-label">RINGKASAN EKSPERIMEN</div>
                    <p style="margin:0.25rem 0 0 0; font-size:0.93rem; line-height:1.55; color:#1E1B18;">{nb["summary"]}</p>
                </div>
                <div>
                    <div class="kpi-label">DATASET &amp; SUMBER</div>
                    <p class="mono-text" style="margin:0.25rem 0 0.75rem 0; font-size:0.83rem; color:#57524C;">{nb["dataset"]}</p>
                    <div class="kpi-label">METODE</div>
                    <p style="margin:0.25rem 0 0 0; font-size:0.90rem; color:#1E1B18;">{nb["method"]}</p>
                </div>
            </div>
            <div style="margin-top:0.9rem;">
                <div class="kpi-label">TOOLS &amp; API YANG DIGUNAKAN</div>
                <div class="pill-row">{pills_html}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Metrics & Interactive Plotly Charts
    render_notebook_charts(nb)

    # Gallery of Output Visualizations
    st.markdown('<div class="section-heading">Galeri Visualisasi Output Notebook</div>', unsafe_allow_html=True)
    images = nb.get("images", [])
    if not images:
        st.info(
            "Notebook ini menghasilkan output log teks/metrik atau video HTML5 di Google Colab "
            "dan tidak memiliki gambar statis (PNG/JPEG) tersimpan."
        )
    else:
        cols_per_row = 2 if len(images) > 1 else 1
        for i in range(0, len(images), cols_per_row):
            cols = st.columns(cols_per_row)
            for j, col in enumerate(cols):
                if i + j >= len(images):
                    continue
                img_info = images[i + j]
                img_path = ROOT_DIR / img_info["path"]
                with col:
                    if img_path.exists():
                        st.image(str(img_path), caption=img_info["caption"], use_container_width=True)
                    else:
                        st.warning(f"Gambar tidak ditemukan: {img_info['path']}")

    # Important Output Logs
    logs = nb.get("logs", [])
    if logs:
        with st.expander("Log Output Penting Notebook"):
            st.code("\n".join(logs), language="text")


def main() -> None:
    if not DATA_PATH.exists():
        st.error("File data/notebooks_data.json belum ditemukan. Jalankan `python extract_notebooks.py` terlebih dahulu.")
        st.stop()

    data = load_portfolio_data()
    notebooks = data["notebooks"]

    with st.sidebar:
        st.markdown(
            """
            <div style="padding: 0.4rem 0 0.8rem 0;">
                <div class="hero-kicker" style="margin-bottom:0.2rem;">PORTFOLIO</div>
                <div style="font-family:'Instrument Serif', serif; font-size:1.75rem; line-height:1.1; color:#1E1B18;">
                    Aisha Sabina
                </div>
                <div style="font-size:0.84rem; color:#57524C; margin-top:0.2rem;">
                    Computer Vision · Traffic Analyst
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.divider()

        nav_menu_labels = {
            "ingest": "01 · Video Ingestion",
            "model_training": "02 · YOLOv8n Training",
            "object_detection": "03 · Object Detection",
            "object_tracking": "04 · Object Tracking",
            "vehicle_counting": "05 · Vehicle Counting",
            "turn_analytics": "06 · Turn Analytics",
            "speed_estimation": "07 · Speed Estimation",
        }
        nav_options = ["00 · Overview"] + [
            nav_menu_labels.get(nb["id"], f"{nb['order']:02d} · {nb['title']}")
            for nb in notebooks
        ]
        selected = st.radio("Navigasi Modul", nav_options, label_visibility="collapsed")

        st.divider()
        st.markdown(
            """
            <div class="sidebar-footnote">
                Seluruh data diekstrak secara statis dari 7 file <code>.ipynb</code> melalui
                <code>extract_notebooks.py</code> tanpa eksekusi ulang model.
            </div>
            """,
            unsafe_allow_html=True,
        )

    if selected == "00 · Overview":
        render_overview(data)
    else:
        idx = nav_options.index(selected) - 1
        render_notebook_detail(notebooks[idx])


if __name__ == "__main__":
    main()
