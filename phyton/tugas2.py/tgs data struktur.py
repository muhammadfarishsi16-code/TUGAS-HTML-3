# TANTANGAN 1
jadwal_imam_hari_ini = ("subuh:musa","dzuhur:ibrahim","ashar:umar","maghrib:utsman","isya:adam")
print("jadwal imam hari ini:")
for nama_org in jadwal_imam_hari_ini :
    print(nama_org)

# TANTANGAN 2
print("================================")
rukun_islam = ("1:syahadat","2:shalat","3:zakat","4:puasa","5:pergi haji jika mampu")
print("RUKUN ISLAM",rukun_islam)
for nama_tingkatan in rukun_islam :
    print(nama_tingkatan)
# TANTANGAN 3
print("================================")
kitab_pelajaran = {"kitab nahwu","kitab bayna yadaik","kitab fiqih","kitab hadits","kitab tafsir"}
print("KITAB PELAJARAN:",kitab_pelajaran)
for nama_kitab in kitab_pelajaran :
    print(nama_kitab)
# TANTANGAN 4
print("===================================")
biodata = {
    'NAMA':'fariz',
    'kls':'10',
    'hafalan_juz':'30'
}
for key,value in biodata.items() :
    print(f"{key} : {value}")