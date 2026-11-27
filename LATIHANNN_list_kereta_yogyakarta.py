# a. Membuat object list awal sesuai urutan nomor tempat duduk (index 0 s.d. 4)
penumpang = ["Wiliam", "Kate", "Anderson", "Jame", "Mady"]
print("a. List awal:", penumpang)

# b. Menambahkan "Jones" pada posisi terakhir (nomor 6 / index 5)
penumpang.append("Jones")
print("b. Setelah Jones masuk:", penumpang)

# c. Sampai Ciamis: mengganti "Anderson" (index 2) dengan "Grace"
index_anderson = penumpang.index("Anderson")
penumpang[index_anderson] = "Grace"
print("c. Setelah Anderson digantikan Grace:", penumpang)

# d. Sampai Kebumen: memeriksa membership apakah "Thompson" ada di dalam list
ada_thompson = "Thompson" in penumpang
print('d. Apakah ada "Thompson"?', ada_thompson)

# e. Setelah Kebumen: mengurutkan list sesuai abjad nama orang (A-Z)
penumpang.sort()
print("e. List setelah diurutkan sesuai abjad:", penumpang)

# f. Sampai Yogyakarta: menampilkan seluruh penumpang menggunakan perulangan (for)
print("f. Daftar 6 penumpang yang samapai di Yogyakarta:")
for nama in penumpang:
    print("-", nama)
    
# g. Kereta kembali ke Jakarta setelah semua penumpang turun: mengosongkan list
penumpang.clear()
print("g. List setelah dikosongkan:", penumpang)
    
