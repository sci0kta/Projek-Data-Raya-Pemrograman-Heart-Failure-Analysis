from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

# Konfigurasi halaman
st.set_page_config(
    page_title="Dashboard Analisis Gagal Jantung",
    page_icon="🫀",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS: tema soft blue-pink dengan garis luar (border) light
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #F4F9FF 0%, #FFF7FA 100%);
    }
    section[data-testid="stSidebar"] {
        background-color: #FFF4F8;
        border-right: 1px solid #E3ECF7;
    }
    div[data-testid="stMetric"] {
        background-color: #FFFFFF;
        border: 1.5px solid #D9E8F5;
        border-radius: 14px;
        padding: 16px 18px;
        box-shadow: 0 2px 8px rgba(144, 180, 212, 0.12);
    }
    div[data-testid="stMetricLabel"] {
        color: #5C728A !important;
        font-weight: 600;
    }
    div[data-testid="stMetricValue"] {
        color: #2B3A4A !important;
    }
    .chart-card {
        background-color: #FFFFFF;
        border: 1.5px solid #E6EFF8;
        border-radius: 14px;
        padding: 12px 16px 4px 16px;
        margin-bottom: 12px;
        box-shadow: 0 2px 8px rgba(244, 143, 177, 0.08);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Palet warna chart (Soft Blue & Soft Pink)
SOFT_BLUE = "#90CAF9"
SOFT_BLUE_DARK = "#5C9CE6"
SOFT_PINK = "#F48FB1"
SOFT_PINK_SOFT = "#F8BBD0"
SOFT_SCALE = [[0.0, "#E3F2FD"], [0.5, "#FCE4EC"], [1.0, "#F06292"]]

# Load data bersih (tidak mengubah file asli)
BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "hasil akhir pembersihan" / "heart_bersih.csv"

@st.cache_data
def load_data(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    bins_usia = [0, 39, 49, 59, 69, 120]
    label_usia = ["<40", "40-49", "50-59", "60-69", "70+"]
    df["Kelompok_Usia"] = pd.cut(df["Age"], bins=bins_usia, labels=label_usia, right=True)
    df["Status_Jantung"] = df["HeartDisease"].map({0: "Tidak Gagal Jantung (0)", 1: "Gagal Jantung (1)"})
    return df

df = load_data(DATA_PATH)

# --- SIDEBAR: FILTER INTERAKTIF ---
st.sidebar.header("Filter Data Interaktif")
st.sidebar.caption("Semua KPI dan grafik diperbarui otomatis sesuai filter.")

filter_sex = st.sidebar.multiselect(
    "Jenis Kelamin (Sex)",
    options=sorted(df["Sex"].unique().tolist()),
    default=sorted(df["Sex"].unique().tolist()),
)
filter_cp = st.sidebar.multiselect(
    "Tipe Nyeri Dada (ChestPainType)",
    options=sorted(df["ChestPainType"].unique().tolist()),
    default=sorted(df["ChestPainType"].unique().tolist()),
)
filter_slope = st.sidebar.multiselect(
    "ST Slope",
    options=sorted(df["ST_Slope"].unique().tolist()),
    default=sorted(df["ST_Slope"].unique().tolist()),
)
usia_min, usia_max = int(df["Age"].min()), int(df["Age"].max())
filter_usia = st.sidebar.slider(
    "Rentang Usia (Tahun)",
    min_value=usia_min,
    max_value=usia_max,
    value=(usia_min, usia_max),
)

# Terapkan filter
df_filtered = df[
    df["Sex"].isin(filter_sex)
    & df["ChestPainType"].isin(filter_cp)
    & df["ST_Slope"].isin(filter_slope)
    & df["Age"].between(filter_usia[0], filter_usia[1])
].copy()

# Header utama
st.title("🫀 Dashboard Analisis Risiko Gagal Jantung")
st.markdown(
    "Eksplorasi interaktif dataset **`heart_bersih.csv`** (917 observasi hasil pembersihan) "
    "untuk mendukung pengambilan keputusan berbasis bukti klinis."
)

if df_filtered.empty:
    st.warning("Tidak ada data yang sesuai dengan kombinasi filter saat ini. Silakan perluas filter di sidebar.")
    st.stop()

# --- KPI UTAMA ---
total_pasien = len(df_filtered)
total_kasus = int(df_filtered["HeartDisease"].sum())
prevalensi = (total_kasus / total_pasien) * 100
avg_usia = df_filtered["Age"].mean()
avg_chol = df_filtered["Cholesterol"].mean()

c1, c2, c3, c4, c5 = st.columns(5)
c1.metric("Total Pasien", f"{total_pasien:,}")
c2.metric("Kasus Gagal Jantung", f"{total_kasus:,}")
c3.metric("Prevalensi Risiko", f"{prevalensi:.1f}%")
c4.metric("Rata-rata Usia", f"{avg_usia:.1f} th")
c5.metric("Rata-rata Kolesterol", f"{avg_chol:.1f} mg/dL")

st.markdown("---")

# --- VISUALISASI BERBASIS PERTANYAAN ---
col_left, col_right = st.columns(2)

# Pertanyaan 1: Tipe nyeri dada mana yang memiliki kasus tertinggi?
with col_left:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.subheader("1. Tipe Nyeri Dada vs Risiko Gagal Jantung")
    st.caption("Pertanyaan: Tipe nyeri dada mana yang menyumbang kasus terbanyak?")
    cp_agg = (
        df_filtered.groupby("ChestPainType", observed=False)["HeartDisease"]
        .agg(total_kasus="sum", jumlah_pasien="count", rata_rata_risiko="mean")
        .sort_values("total_kasus", ascending=False)
        .reset_index()
    )
    cp_agg["risiko_pct"] = (cp_agg["rata_rata_risiko"] * 100).round(1)
    fig_cp = px.bar(
        cp_agg,
        x="ChestPainType",
        y="total_kasus",
        color="risiko_pct",
        text="total_kasus",
        color_continuous_scale=[[0, SOFT_BLUE], [1, SOFT_PINK]],
        labels={"ChestPainType": "Tipe Nyeri Dada", "total_kasus": "Total Kasus", "risiko_pct": "Risiko (%)"},
    )
    fig_cp.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=10, b=10, l=10, r=10),
        coloraxis_colorbar_title="Risiko (%)",
    )
    fig_cp.update_traces(textposition="outside", marker_line_color="#FFFFFF", marker_line_width=1)
    st.plotly_chart(fig_cp, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# Pertanyaan 2: Bagaimana tren risiko berdasarkan kelompok usia?
with col_right:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.subheader("2. Tren Kasus & Risiko per Kelompok Usia")
    st.caption("Pertanyaan: Di rentang usia mana risiko gagal jantung meningkat tajam?")
    usia_agg = (
        df_filtered.groupby("Kelompok_Usia", observed=False)
        .agg(total_kasus=("HeartDisease", "sum"), rata_rata_risiko=("HeartDisease", "mean"))
        .reset_index()
    )
    usia_agg["risiko_pct"] = (usia_agg["rata_rata_risiko"] * 100).round(1)
    fig_usia = px.line(
        usia_agg,
        x="Kelompok_Usia",
        y="risiko_pct",
        markers=True,
        text="risiko_pct",
        labels={"Kelompok_Usia": "Kelompok Usia", "risiko_pct": "Prevalensi Risiko (%)"},
    )
    fig_usia.update_traces(
        line_color=SOFT_BLUE_DARK,
        line_width=3,
        marker=dict(size=10, color=SOFT_PINK, line=dict(width=1.5, color="#FFFFFF")),
        textposition="top center",
    )
    fig_usia.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=10, b=10, l=10, r=10),
        yaxis_range=[0, 105],
    )
    st.plotly_chart(fig_usia, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

col_left2, col_right2 = st.columns(2)

# Pertanyaan 3: Pivot Table heatmap Sex x ST_Slope
with col_left2:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.subheader("3. Peta Panas Pivot: Sex × ST Slope")
    st.caption("Pertanyaan: Kombinasi jenis kelamin & kemiringan ST mana yang paling berisiko?")
    pivot_df = pd.pivot_table(
        df_filtered,
        values="HeartDisease",
        index="Sex",
        columns="ST_Slope",
        aggfunc="mean",
        fill_value=0,
    ) * 100
    fig_heat = px.imshow(
        pivot_df.round(1),
        text_auto=".1f",
        color_continuous_scale=SOFT_SCALE,
        aspect="auto",
        labels=dict(x="ST Slope", y="Jenis Kelamin", color="Risiko (%)"),
    )
    fig_heat.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=10, b=10, l=10, r=10),
    )
    st.plotly_chart(fig_heat, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# Pertanyaan 4: Perbandingan MaxHR & Usia terhadap Status Jantung
with col_right2:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    st.subheader("4. Sebaran Detak Jantung Maksimum (MaxHR) vs Usia")
    st.caption("Pertanyaan: Bagaimana pola MaxHR pasien gagal jantung dibanding non-kasus?")
    fig_scatter = px.scatter(
        df_filtered,
        x="Age",
        y="MaxHR",
        color="Status_Jantung",
        color_discrete_map={
            "Tidak Gagal Jantung (0)": SOFT_BLUE,
            "Gagal Jantung (1)": SOFT_PINK,
        },
        opacity=0.78,
        labels={"Age": "Usia (Tahun)", "MaxHR": "MaxHR (bpm)", "Status_Jantung": "Status"},
    )
    fig_scatter.update_traces(marker=dict(size=7, line=dict(width=0.6, color="#FFFFFF")))
    fig_scatter.update_layout(
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=10, b=10, l=10, r=10),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
    )
    st.plotly_chart(fig_scatter, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# --- TABEL DATA BERSIH ---
with st.expander("Lihat Dataset Bersih Terfilter (heart_bersih.csv)"):
    st.dataframe(df_filtered, use_container_width=True)