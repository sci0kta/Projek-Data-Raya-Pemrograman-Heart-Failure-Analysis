from pathlib import Path
import pandas as pd

# Menentukan folder root proyek (naik dua tingkat dari lokasi skrip di folder src/)
BASE_DIR = Path(__file__).resolve().parent.parent
# Menentukan lokasi file input hasil pembersihan duplikat di subfolder langkah_pembersihan/
INPUT_PATH = BASE_DIR / "data" / "langkah_pembersihan" / "01_heart_no_duplikat.csv"
# Menentukan lokasi file output langkah ke-2 di subfolder langkah_pembersihan/
OUTPUT_PATH = BASE_DIR / "data" / "langkah_pembersihan" / "02_heart_no_nol.csv"
# Menentukan lokasi file hasil akhir (heart_bersih.csv) di subfolder hasil akhir/
FINAL_OUTPUT_PATH = BASE_DIR / "data" / "hasil akhir pembersihan" / "heart_bersih.csv"

# Membaca dataset hasil pembersihan duplikat ke dalam DataFrame pandas
df = pd.read_csv(INPUT_PATH)
# Menampilkan jumlah baris awal sebelum penghapusan nilai 0 pada RestingBP
print("Jumlah baris awal:", len(df))

# Menghapus baris dengan nilai RestingBP == 0 dan membuat salinan eksplisit DataFrame
df = df[df["RestingBP"] != 0].copy()

# Mengonversi kolom Cholesterol ke tipe float agar aman saat mengisi nilai median desimal
df["Cholesterol"] = df["Cholesterol"].astype(float)
# Menghitung nilai median Cholesterol hanya dari baris yang bernilai bukan 0
median_chol = df.loc[df["Cholesterol"] != 0, "Cholesterol"].median()
# Mengganti nilai Cholesterol yang bernilai 0 dengan nilai median yang sudah dihitung
df.loc[df["Cholesterol"] == 0, "Cholesterol"] = median_chol

# Mereset indeks baris agar berurutan kembali dari 0 tanpa menyimpan kolom indeks lama
df = df.reset_index(drop=True)
# Menyimpan hasil langkah ke-2 ke subfolder langkah_pembersihan tanpa kolom indeks
df.to_csv(OUTPUT_PATH, index=False)
# Menyimpan salinan data bersih akhir ke subfolder hasil akhir tanpa kolom indeks
df.to_csv(FINAL_OUTPUT_PATH, index=False)
# Menampilkan pesan selesai beserta jumlah baris akhir dataset
print(f"Selesai. Jumlah baris akhir: {len(df)}")