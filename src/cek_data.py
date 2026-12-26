from pathlib import Path
import pandas as pd

# Menentukan folder root proyek (naik dua tingkat dari lokasi skrip di folder src/)
BASE_DIR = Path(__file__).resolve().parent.parent
# Menentukan path file dataset hasil akhir di dalam subfolder "hasil akhir pembersihan"
DATA_PATH = BASE_DIR / "data" / "hasil akhir pembersihan" / "heart_bersih.csv"

# Contoh alternatif jika ingin membaca dataset mentah sebelum dibersihkan:
# df = pd.read_csv(BASE_DIR / "data" / "mentah" / "heart.csv", sep=",")
# Contoh opsional untuk melihat ukuran (jumlah baris, jumlah kolom) dataset:
# print(df.shape)

# Membaca file CSV hasil akhir dengan pemisah koma ke dalam DataFrame pandas
df = pd.read_csv(DATA_PATH, sep=",")

# Contoh opsional untuk menampilkan 5 baris pertama dataset:
# print(df.head())

# Menampilkan ringkasan struktur DataFrame, jumlah data non-null, dan tipe data tiap kolom
df.info()

# Mencetak judul bagian pengecekan nilai kosong (NaN)
print("=== 1. Missing values ===")
# Menghitung dan menampilkan jumlah nilai kosong (NaN) di setiap kolom
print(df.isna().sum())

# Mencetak judul bagian pengecekan baris duplikat
print("\n=== 2. Jumlah data duplikat ===")
# Menghitung dan menampilkan total baris yang terduplikasi secara penuh
print("Jumlah data duplikat = ", df.duplicated().sum())

# Mencetak judul bagian pemeriksaan konsistensi nilai pada kolom kategorikal
print("\n=== 3. Konsistensi Penulisan ===")
# Daftar kolom bertipe teks/kategori yang akan diperiksa nilai uniknya
kolom_teks = ["Sex", "ChestPainType", "RestingECG", "ExerciseAngina", "ST_Slope"]

# Kamus berisi himpunan nilai kategori yang valid untuk masing-masing kolom
nilai_valid = {
    "Sex": {"M", "F"},
    "ChestPainType": {"ATA", "NAP", "ASY", "TA"},
    "RestingECG": {"Normal", "ST", "LVH"},
    "ExerciseAngina": {"N", "Y"},
    "ST_Slope": {"Up", "Flat", "Down"},
}

# Melakukan perulangan untuk memeriksa konsistensi kategori pada setiap kolom teks
for col in kolom_teks:
    # Mengambil daftar nilai unik pada kolom (mengabaikan nilai kosong/NaN)
    nilai_unik = df[col].dropna().unique()
    # Menampilkan nilai unik yang ditemukan pada kolom saat ini
    print(f"{col}: {nilai_unik}")

    # Mencari nilai unik yang tidak termasuk dalam daftar nilai valid
    anomali = set(nilai_unik) - nilai_valid[col]
    # Mengecek apakah ada nilai anomali yang tidak sesuai
    if anomali:
        # Menampilkan pesan status belum bersih beserta nilai anomalinya
        print(f"  -> Status: BELUM BERSIH (nilai tidak sesuai: {anomali})")
    else:
        # Menampilkan pesan status sudah bersih jika seluruh kategori valid
        print("  -> Status: SUDAH BERSIH")

# Mencetak judul bagian ringkasan statistik kolom numerik untuk mendeteksi anomali/outlier
print("\n=== 4. Mendeteksi anomali, rentang nilai yang tidak wajar, dan indikasi outlier atau data kosong terselubung===")
# Menampilkan statistik deskriptif (count, mean, std, min, kuartil, max) untuk kolom numerik
print(df[["Age", "RestingBP", "Cholesterol", "FastingBS", "MaxHR", "Oldpeak", "HeartDisease"]].describe())

# Mencetak judul bagian pengecekan nilai 0 pada kolom numerik kritis
print("\n=== 5. Cek Nilai 0 pada Kolom Numerik Kritis ===")
# Memeriksa jumlah nilai 0 pada kolom RestingBP dan Cholesterol
for col in ["RestingBP", "Cholesterol"]:
    # Menghitung berapa banyak baris yang bernilai tepat 0 pada kolom tersebut
    jumlah_nol = (df[col] == 0).sum()
    # Menampilkan jumlah baris yang bernilai 0 untuk kolom terkait
    print(f"{col} = 0: sebanyak {jumlah_nol} baris")

# Mencetak judul bagian pengecekan distribusi nilai pada kolom indikator
print("\n=== 6. Cek Distribusi Kolom Indikator (FastingBS & HeartDisease) ===")
# Melakukan perulangan untuk melihat frekuensi nilai pada FastingBS dan HeartDisease
for col in ["FastingBS", "HeartDisease"]:
    # Mencetak subjudul nama kolom yang sedang diperiksa
    print(f"\n-- {col} --")
    # Menghitung frekuensi tiap nilai unik termasuk nilai NaN (jika ada)
    print(df[col].value_counts(dropna=False))
