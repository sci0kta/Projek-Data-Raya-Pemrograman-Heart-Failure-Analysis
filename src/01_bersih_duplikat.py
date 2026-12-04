from pathlib import Path
import pandas as pd

# Menentukan folder root proyek (dua tingkat di atas src/01_bersih_duplikat.py)
BASE_DIR = Path(__file__).resolve().parent.parent
# Menentukan lokasi dataset mentah di subfolder data/mentah/
INPUT_PATH = BASE_DIR / "data" / "mentah" / "heart.csv"
# Menentukan lokasi output tahap 1 di subfolder langkah_pembersihan/
OUTPUT_PATH = BASE_DIR / "data" / "langkah_pembersihan" / "01_heart_no_duplikat.csv"

# Membaca file heart.csv dari folder mentah ke dalam DataFrame df
df = pd.read_csv(INPUT_PATH)

# Menyimpan jumlah total baris awal sebelum pengecekan duplikat
jumlah_awal = len(df)
# Menghitung jumlah baris yang terduplikasi penuh pada dataset
jumlah_duplikat = df.duplicated().sum()

# Menghapus baris duplikat (jika ada) dan merapikan ulang indeks baris
df_bersih = df.drop_duplicates().reset_index(drop=True)
# Menyimpan DataFrame hasil ke CSV baru tanpa menulis kolom indeks tambahan
df_bersih.to_csv(OUTPUT_PATH, index=False)

# Menampilkan jumlah baris sebelum pembersihan duplikat
print(f"Baris awal    : {jumlah_awal}")
# Menampilkan jumlah baris duplikat yang ditemukan
print(f"Baris duplikat: {jumlah_duplikat}")
# Menampilkan jumlah baris setelah proses penghapusan duplikat
print(f"Baris tersisa : {len(df_bersih)}")
# Menampilkan path lengkap lokasi penyimpanan file hasil
print(f"Tersimpan di  : {OUTPUT_PATH}")