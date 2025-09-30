import csv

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
    tulis_alamat.writerow(alamat_farhan) # tambah baris baru
    print("--> selesai menambah baris baru ke csv")

print("================= update row csv =================")
#open -> baca file ->ambil datany, jadikan list
# ekstrak data dgn foor loop (edit/hapus)
#buat ulang semua baris file csv dgn mode "w"
csv_alamat_path =r"C:\SMA IT HSI\tentang pelajaran\phyton\pembelajaran2\materi file handling\alamat.csv"

#buat list kosong untuk menampung data dari csv
data_alamat = []
with open(csv_alamat_path,"r") as file_alamat:
    baca_alamat =csv.reader(file_alamat)
    for item_alamat in baca_alamat:
        data_alamat.append(item_alamat)

# ekstrak list data alamat dgn for loop
for item in data_alamat:
    # cek kolom nama (index 1)
    if len(item) > 2 and item[1] == 'Qaiser ceron':
        print("data surya ditemukan,ganti alamatnya...")
        item[2] = "bandung" # index 2 (kolom alamat)
    else:
        print("skip...bkn data ceron!")


# ubah data alamat (index 2)
print(f"list data alamat:{data_alamat}")

# hapus data index 
del data_alamat[7]

# ubah data alamat (index)
print(f"list data alamat:{data_alamat}")
# buka file dgn mode "w"(write)->menulis ulang semua
# beserta newline/baris barunya kosong atau ""
with open (csv_alamat_path,"w",newline="") as file_alamat:
    tulis_alamat = csv.writer(file_alamat) # targetkan file
    tulis_alamat.writerows(data_alamat) # tambah baris baru
    print("-> selesai membuat ulang data csv")
