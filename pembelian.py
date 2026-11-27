# a. Buatlah 2 set untuk menampung pembelian berdasarkan hari pertama dan pembelian hari kedua.
hari_pertama = {"keju", "tepung", "garam", "gula", "coklat"}
hari_kedua = {"garam", "gula", "coklat", "kecap"}

# b. Tambahkan "keju" pada pembelian hari kedua.
hari_kedua.add("keju")

# c. Cari barang yang sama pada pembelian hari pertama dan pembelian hari kedua.
sama = hari_pertama & hari_kedua 
print("c. Barang yang sama:", sama)

# d. Cari barang yang dibeli di hari pertama akan tetapi tidak dibeli pada hari kedua.
hanya_hari_pertama = hari_pertama - hari_kedua 
print("d. Hanya di hari pertama:", hanya_hari_pertama)

# e. hari_pertama.discard("garam")
hari_pertama.remove("garam")

# f. hari_kedua.difference(hari_pertama)
hanya_hari_kedua = hari_kedua - hari_pertama
print("f. Hanya di hari kedua:", hanya_hari_kedua)

# g. hari_pertama.symmetric_difference(hari_kedua)
tidak_sama = hari_pertama ^ hari_kedua
print("g. Barang yang tidak sama:", tidak_sama)

# h. Tampilkan semua keperluan rumah tangga yang dibeli pada hari pertama.
print("h. Pembelian hari pertama:", hari_pertama)

# i. Tampilkan semua keperluan rumah tangga yang dibeli pada hari kedua.
print("i. Pembelian hari keuda:", hari_kedua)