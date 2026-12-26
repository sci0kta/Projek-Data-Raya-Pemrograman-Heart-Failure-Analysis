from pathlib import Path
import pandas as pd

# Lokasi root proyek & file input hasil pembersihan
BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_PATH = BASE_DIR / "data" / "hasil akhir pembersihan" / "heart_bersih.csv"
OUTPUT_DIR = BASE_DIR / "hasil_analisis"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# 1. Persiapan Data
df = pd.read_csv(INPUT_PATH)

# 2. Pemetaan Kolom (dokumentasi peran)
PEMETAAN_KOLOM = {
    "waktu": [],
    "angka": ["Age", "RestingBP", "Cholesterol", "MaxHR", "Oldpeak", "FastingBS", "HeartDisease"],
    "kategori": ["Sex", "ChestPainType", "RestingECG", "ExerciseAngina", "ST_Slope"],
    "identitas": [],
}

# 3. Kolom Turunan (pengganti periode karena dataset tidak punya kolom tanggal)
bins_usia = [0, 39, 49, 59, 69, 120]
label_usia = ["<40", "40-49", "50-59", "60-69", "70+"]
df["Kelompok_Usia"] = pd.cut(df["Age"], bins=bins_usia, labels=label_usia, right=True)

# 4. Perhitungan KPI (5 KPI utama)
total_pasien = int(len(df))
total_kasus = int(df["HeartDisease"].sum())
kpi_df = pd.DataFrame([{
    "total_pasien": total_pasien,
    "total_kasus_heart_disease": total_kasus,
    "prevalensi_heart_disease_pct": round((total_kasus / total_pasien) * 100, 2),
    "rata_rata_age": round(float(df["Age"].mean()), 2),
    "rata_rata_cholesterol": round(float(df["Cholesterol"].mean()), 2),
    "rata_rata_resting_bp": round(float(df["RestingBP"].mean()), 2),
    "rata_rata_max_hr": round(float(df["MaxHR"].mean()), 2),
}])
kpi_df.to_csv(OUTPUT_DIR / "01_kpi_ringkasan.csv", index=False)

# 5. Pengelompokan (Grouping) - urutkan dari terbesar
group_cp = (
    df.groupby("ChestPainType", observed=False)["HeartDisease"]
    .agg(jumlah_pasien="count", total_kasus="sum", rata_rata_risiko="mean")
    .sort_values(by="total_kasus", ascending=False)
    .reset_index()
)
group_cp["porsi_kasus_pct"] = (group_cp["total_kasus"] / total_kasus * 100).round(2)
group_cp.to_csv(OUTPUT_DIR / "02_grouping_chest_pain.csv", index=False)

group_slope = (
    df.groupby("ST_Slope", observed=False)["HeartDisease"]
    .agg(jumlah_pasien="count", total_kasus="sum", rata_rata_risiko="mean")
    .sort_values(by="total_kasus", ascending=False)
    .reset_index()
)
group_slope["porsi_kasus_pct"] = (group_slope["total_kasus"] / total_kasus * 100).round(2)
group_slope.to_csv(OUTPUT_DIR / "03_grouping_st_slope.csv", index=False)

# 6. Analisis Tren / Kohort & Peringkat (menggunakan Kelompok_Usia + pct_change)
tren_usia = (
    df.groupby("Kelompok_Usia", observed=False)
    .agg(
        jumlah_pasien=("HeartDisease", "count"),
        total_kasus=("HeartDisease", "sum"),
        rata_rata_risiko=("HeartDisease", "mean"),
        rata_rata_max_hr=("MaxHR", "mean"),
    )
    .reset_index()
)
tren_usia["perubahan_kasus_pct"] = (tren_usia["total_kasus"].pct_change() * 100).round(2)
tren_usia["porsi_kasus_pct"] = (tren_usia["total_kasus"] / total_kasus * 100).round(2)
tren_usia["peringkat_kasus"] = tren_usia["total_kasus"].rank(ascending=False, method="min").astype(int)
tren_usia.to_csv(OUTPUT_DIR / "04_tren_kelompok_usia.csv", index=False)

peringkat_segmen = (
    df.groupby(["Sex", "ChestPainType", "ST_Slope"], observed=False)["HeartDisease"]
    .agg(jumlah_pasien="count", total_kasus="sum", rata_rata_risiko="mean")
    .sort_values(by=["total_kasus", "rata_rata_risiko"], ascending=[False, False])
    .reset_index()
)
peringkat_segmen["porsi_kasus_pct"] = (peringkat_segmen["total_kasus"] / total_kasus * 100).round(2)
peringkat_segmen.to_csv(OUTPUT_DIR / "05_peringkat_profil_tertinggi.csv", index=False)

# Tabel silang (pivot_table) dua kategori
pivot_df = pd.pivot_table(
    df,
    values="HeartDisease",
    index="Sex",
    columns="ST_Slope",
    aggfunc="mean",
    fill_value=0,
).round(4)
pivot_df.to_csv(OUTPUT_DIR / "06_pivot_sex_st_slope.csv")

print("Analisis selesai. File tersimpan di:", OUTPUT_DIR)
print("Pemetaan kolom:", PEMETAAN_KOLOM)
