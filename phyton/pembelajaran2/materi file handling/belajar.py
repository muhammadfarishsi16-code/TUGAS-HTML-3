# file extension/ ekstensi yg membedakan jenis file 1 dan lainnya, lihat di akhir nama file
# .py(python),.doc(document word),.txt(teks file)
import csv
# cari posisi detail file yg mau dibuka
file_path = r"\SMA IT HSI\tentang pelajaran\phyton\pembelajaran2\materi file handling\pesan.txt"
# buka file target dgn mode tertentu 
file_pesan = open(file_path,"r")# r = read only
#funsi read()= membaca semua isi file
baca_pesan = file_pesan.read()
print(f"isi pesannya:{baca_pesan}")
# tutup file
file_pesan.close()

print("=============== OPEN CSV =================")
csv_alamat_path = r"C:\SMA IT HSI\tentang pelajaran\phyton\pembelajaran2\materi file handling\alamat.csv"
with open (csv_alamat_path,"r") as file_alamat:
    baca_alamat = csv.reader (file_alamat)
    list_alamat = list(baca_alamat) # ubah csv objek ke list
    print(f"DAFTAR ALAMAT: {list_alamat}")

print("==================ADD ROW CSV==================")
alamat_farhan =[7,"farhan","batam"]
print(f"alamat baru:{alamat_farhan}")
with open (csv_alamat_path,"a",newline="") as file_alamat:
    tulis_alamat = csv.writer (file_alamat) # targetkan file
    tulis_alamat.writerow(baca_alamat) # tambah baris baru
    print("--> selesai menambah baris baru ke csv")