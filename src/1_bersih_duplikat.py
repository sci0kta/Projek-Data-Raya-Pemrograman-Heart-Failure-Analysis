from pathlib import Path
import pandas as pd

# Menentukan folder root proyek
BASE_DIR = Path(__file__).resolve().parent.parent
# Menentukan lokasi file dataset awal di foler "data" 
INPUT_PATH = BASE_DIR / "data" / "heart.csv"
# Menentukan lokasi file hasil pengecekan/penghapusan duplikat
OUTPUT_PATH = BASE_DIR / "data" / "1_heart_no_duplikat.csv"

df = pd.read_csv(INPUT_PATH)

jumlah_awal = len(df)
jumlah_duplikat = df.duplicated().sum()

# Menghapus baris duplikat (jika ada) dan merapihkan indeks baris
df_bersih = df.drop_duplicates().reset_index(drop=True)  
# Menyimpan hasil ke CSV baru tanpa menulis kolom indeks tambahan
df_bersih.to_csv(OUTPUT_PATH, index=False)

print(f"Baris awal     : {jumlah_awal}")
print(f"Baris duplikat : {jumlah_duplikat}")
print(f"Baris tersisa : {len(df_bersih)}")
print(f"Tersimpan di : {OUTPUT_PATH}")