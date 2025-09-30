print("------------")
daftar_pembelian = [
    "mie goreng", # index 0
    "permen", #
    "popcorn",
    "es jeruk",
]
print("jajanan:",daftar_pembelian)

# akses item dgn index
print(daftar_pembelian[0],3000,[1],500,[2],8000,[3],3000)
print("daftar_pembelian")


# append()untuk menambah item ke akhir list
daftar_pembelian.append("thai tea")

# insert()untuk menambah item ke index tertentu
daftar_pembelian.insert(2,"es jeruk")

# remove()untuk menghapus item
daftar_pembelian.remove("es jeruk")
print("tas jajanan sekarang:", daftar_pembelian)

# menggabungkan list dgn +
jajanan_saya = ["es teh","martabak","kebab","buah"]
jajanan_teman = ["thai tea","roti","ayam bakar","piattos"]
titip_jajanan = jajanan_saya + jajanan_teman
print("titipan jajanan:",titip_jajanan)

# menggandakan list dgn *
print("saya nambah:", jajanan_saya * 2)
print("----------------")
# list bercabang (list multi dimensi)
daftar_menu = [
    ["kopi",3000,"susu",3000,"teh",2000],
    ["jus naga",10000,"jus apel",8000,"jus mangga",10000,"jus jeruk",10000],
    ["es teler",5000,"es dawet",7000,"es doger",5000]
]
print("DAFTAR MENU:", daftar_menu)
print(daftar_menu[1][2])
# tuple -> () -> berurutan, tdk berubah, boleh duplikat
ttl = ("bekasi", 16, "juni", 2009)
print("TTL", ttl)
print("bln lahir faris:", ttl [2])
print("------------------")
# unpacking variable (mengestrak tuple ke variable baru sesuai urutan)
tempat_lahir,tgl_lahir,bln_lahir,thn_lahir = ttl
print("DATA DIRI:MUHAMMAD FARIZ R.",
      "TEMPAT LAHIR:",tempat_lahir,
      "THN LAHIR:",thn_lahir,
      "BLN LAHIR:",bln_lahir,
      "TGL LAHIR:",tgl_lahir )

print("=================")
jus_list = "jus mangga", "jus naga", "jus jeruk", "jus nanas"
print(jus_list)
