 # Fungsi untuk menghitung ukuran sampel minimum dengan rumus Slovin
def hitung_sampel(N, e):
    n = N / (1 + N * e**2)
    return round(n)

# Data populasi dan margin of error
N = 2100        # Jumlah populasi
e = 0.05        # Margin of error (5%)

# Hitung dan tampilkan hasil
sampel_minimum = hitung_sampel(N, e)
print("Jumlah populasi :", N)
print("Margin of error :", e)
print("Ukuran sampel minimum :", sampel_minimum)