from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
INPUT_PATH = BASE_DIR / "data" / "1_heart_no_duplikat.csv"
OUTPUT_PATH = BASE_DIR / "data" / "2_heart_bersih.csv"

# Baca dataset awal (1_heart_no_duplikat)
df = pd.read_csv(INPUT_PATH)
print("Jumlah baris awal: ", len(df))

# Hapus baris dengan RestingBP ==0 (cuman 1 bari)
df = df[df["RestingBP"] != 0].copy()

# Menghitung median Cholesterol dari data yang bukan 0
median_chol = df.loc[df["Cholesterol"] != 0, "Cholesterol"].median()
# Mengganti nilai Cholesterol yang 0 dengan nilai median tersebut
df.loc[df["Cholesterol"]==0, "Cholesterol"] = median_chol

# Mereset indeks baris agar urut kembali dari 0 tanpa kolom indeks lama
df = df.reset_index(drop=True)
# Simpan hasil ke file CSV baru
df.to_csv(OUTPUT_PATH, index=False)
print(f"Selesai. Jumlah baris akhir:, {len(df)}")
