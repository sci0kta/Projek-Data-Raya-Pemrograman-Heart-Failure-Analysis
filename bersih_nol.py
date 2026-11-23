import pandas as pd

# 1. Baca dataset awal
df = pd.read_csv("heart.csv", sep=",")
print("Jumlah baris awal: ", len(df))

#2. Hapus baris dengan RestingBP ==0 (cuman 1 bari)
df = df[df["RestingBP"]> 0].copy()

# 3. Ubah Cholesterol ==0 menjadi NaN agar dikenali sebagai missing value terselubung
df.loc[df["Cholesterol"]==0, "Cholesterol"] = pd.NA

# 4. Isi nilai NaN pada Cholesterol dengan median dari nilai yang valid
median_chol = df["Cholesterol"].median()
df["Cholesterol"] = df["Cholesterol"].fillna(median_chol)

# Pastikan tipe data tetap rapih (int64 bila sesuai)
df["Cholesterol"] = df["Cholesterol"].round().astype("int64")

# 5. Simpan hasil ke file CSV baru
df.to_csv("heart_bersih.csv", sep=",", index=False)
print("Jumlah baris setelah dibersihkan:", len(df))
print("File 'heart_bersih.csv' berhasil disimpan.")
