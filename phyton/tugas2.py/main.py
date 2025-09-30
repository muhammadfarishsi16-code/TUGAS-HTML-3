print("============================")
def tambah_bonus (uang_list):
    return list(map(lambda uang: uang + 5000,uang_list))

import ranking
print("====================================")
nilai = [75,90,60,88,100,55]
print(ranking.urutkan_nilai(nilai))
print(ranking.nilai_tertinggi(nilai))
print(ranking.nilai_terendah(nilai))