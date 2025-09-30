# def -> fungsi lbh dari 1 baris
def halo_bang(nama):

    # f(format string)gunakan {} untuk variable
    print(f"halo bang{nama}")
    print(f"apa kabar bang{nama}")
    print("---------------")

# lambda -> funsi anonim yg 1 baris saja
halo_kak = lambda nama: print (f"halo kak{nama}")

# fungsi tdk akan berguna jika tdk dipanggil
halo_bang("boim")
halo_bang("aye")
halo_kak("via")
halo_kak("adel")
print("===========================")

# higher order function (map,sorted,filter)
uang_jajan = (200000,10000,50000,75000)

# map()-> mentransformasi data item
kurangi_jajan = map(lambda uang: uang-10000,uang_jajan)
list_kurangi_jajan = list (kurangi_jajan)
print(f"UANG JAJAN:{uang_jajan}")
print(f"KURANGIN JAJAN:{list_kurangi_jajan}")

# sorted() -> mengurutkan data
urutkan_uang = sorted(uang_jajan)
balik_uang = sorted(uang_jajan,reverse=True)
print(f"urutkan uang:{urutkan_uang}")
print(f"urutkan uang terbalik:{balik_uang}")

# filter()-> menyaring data sesuai kondisi
filter_uang_besar = filter(lambda uang: uang > 200000,uang_jajan)
list_uang_besar = list(filter_uang_besar)
print(f"filter uang besar: {list_uang_besar}")

# import
from pydoc import doa
import random
acak_angka = random.randint(20,70)
print(f"acak angka: {acak_angka}")

coba_doa = doa.doa_mandi_wajib()
print(f"cobain doa:{coba_doa}")



