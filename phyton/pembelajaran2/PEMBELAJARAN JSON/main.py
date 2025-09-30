import json

print("=========== belajar json ===========")
file_json_path = r"C:\SMA IT HSI\tentang pelajaran\phyton\pembelajaran2\PEMBELAJARAN JSON\rukun islam.json"
with open(file_json_path, "r") as file_json:
    data_json = json.load(file_json)
    print(f"JUDUL FILE: {data_json['judul']}")
    print(f"JUMLAH RUKUN ISLAM: {data_json['jumlah']}")
    print(f"DAFTAR RUKUN ISLAM:")
    for item_rukun in data_json['rukun']:
        print(item_rukun)
print("-"*35)# buat garis panjang
print("DAFTAR 3 SURAH DI AL QUR'AN")
print("-"*35)
# tampilkan surat sebagai tabel garis sederhana
# keys:nomor,nama,jumlah ayat,tempat turun
for surah in data_json['surah']:
    print(f"| {surah['nomor']} | {surah['NAMA']} | {surah['jumlah_ayat']} | {surah['tempat_turun']} |")
print("-"*35)
