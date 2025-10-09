# Program Data Buku menggunakan List
"=== DATA BUKU ==="
pengarang = "Guido van Rossum"
judul_buku = "Pemrograman Python Dasar"
penerbit = "Informatika Press"
tahun = 2022

# Menampilkan masing-masing data
print("=== DATA BUKU ===")
print("Pengarang :", pengarang)
print("Judul Buku:",  judul_buku)
print("Penerbit  :", penerbit)
print("Tahun     :", tahun)

#Membuat list data buku
buku = ["Guido van Rossum", "Pemrograman Python Dasar", "Informatika Press", 2022]

#menampilkan judul buku dan pengarang
print(f"Buku {buku[1]} ditulis oleh {buku[0]}")

#Menampilkan judul buku,penerbit dan tahun
print(f"Buku {buku[1]} diterbitkan oleh {buku[2]} pada tahun {buku[3]}")