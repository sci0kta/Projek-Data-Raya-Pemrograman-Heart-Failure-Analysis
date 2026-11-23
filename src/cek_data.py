from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "2_heart_bersih.csv"

# Cara membaca data dengan menyimpan variabel
# df = pd.read_csv(BASE_DIR / "data" / "heart.csv", sep=",")
#print(df.shape)

df = pd.read_csv(DATA_PATH, sep= ",")


# melihat 5 baris pertama
#print(df.head())

#CEK KESEHATAN DATA
df.info()

#Mendeteksi Missing Value
print("=== 1. Missing values ===")
print(df.isna().sum())

#Memeriksa data duplikat
print("\n=== 2. Jumlah data duplikat ===")
print("Jumlah data duplikat = ", df.duplicated().sum())

#Memeriksa konsistensi penulisan
print("\n=== 3. Konsistensi Penulisan ===")
kolom_teks = ["Sex", "ChestPainType", "RestingECG", "ExerciseAngina", "ST_Slope"]

nilai_valid = {
    "Sex": {"M", "F"},
    "ChestPainType": {"ATA", "NAP", "ASY", "TA"},
    "RestingECG": {"Normal", "ST", "LVH"},
    "ExerciseAngina": {"N", "Y"},
    "ST_Slope": {"Up", "Flat", "Down"},
}

for col in kolom_teks:
    nilai_unik = df[col].dropna().unique()
    print(f"{col}: {nilai_unik}")

    anomali = set(nilai_unik) - nilai_valid[col]
    if anomali:
        print(f"  -> Status: BELUM BERSIH (nilai tidak sesuai: {anomali})")
    else:
        print("  -> Status: SUDAH BERSIH")

#Cek kolom dengan type float atau int
print("\n=== 4. Mendeteksi anomali, rentang nilai yang tidak wajar, dan indikasi outlier atau data kosong terselubung===")
print(df[["Age", "RestingBP", "Cholesterol", "FastingBS", "MaxHR", "Oldpeak", "HeartDisease"]].describe())

#Cek nilai 0
print("\n=== 5. Cek Nilai 0 pada Kolom Numerik Kritis ===")
for col in ["RestingBP", "Cholesterol"]:
    jumlah_nol = (df[col] == 0).sum()
    print(f"{col} = 0: sebanyak {jumlah_nol} baris")

#Menghitung frekuensi kemunculan tiap nilai unik pada kolom `col` (`.value_counts()`), dengan `dropna=False` agar nilai kosong (`NaN`) ikut dihitung jika ada.
print("\n=== 6. Cek Distribusi Kolom Indikator (FastingBS & HeartDisease) ===")
for col in ["FastingBS", "HeartDisease"]:
    print(f"\n-- {col} --")
    print(df[col].value_counts(dropna=False))