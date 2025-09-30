print("----data diri----")

nama_lengkap =input("namamu:")
tahun_kelahiran =input("tahun kelahiranmu:")
umur =input("umurmu:")
kelas =input("kelasmu:")
hobi =input("hobimu:")
cita_cita =input("cita citamu:")
belajar_yang_enak_kapan_menurutmu =input("belajar yg enak kapan menurutmu:")

print("---pilihan kategori---")
print("1.wibu(anak anime banget)")
print("2.gamer(ranked jalan terus)")
print("3.k-popers(ngikutin gaya korea)")
print("4.anak konten(tiktoker/youtuber wannabe)")
print("5.anak nongki(yang penting ngumpul)")

kategori_pilihan =input("masukkan pilihan kamu (1-5):")

if kategori_pilihan == "1":
    kategori = "wibu"
    tambahan = input("kamu suka waifu apa?")
    komentar = f"karakter waifu kamu si {tambahan} memang cantik😍"

elif kategori_pilihan == "2":
    kategori = "gamer"
    tambahan = input("kamu suka game apa?")
    komentar = f"game {tambahan} itu memang seru dan menyenangkan👍"

elif kategori_pilihan == "3":
    kategori = "k-popers"
    tambahan = input("kamu suka karakter mana di k-pop?")
    komentar = f"si {tambahan} itu memang terkenal bagi para k-pop😎"

elif kategori_pilihan == "4":
    kategori = "anak konten"
    tambahan = input("platform mana yang kamu sering pakai?")
    komentar = f"memang platform {tambahan} itu banyak di saksikan orang🙂"

elif kategori_pilihan == "5":
    kategori = "anak nongki"
    tambahan = input("kamu nongkrong dimana dan apa namanya?")
    komentar = f"berarti kamu banyak sekali temannya ya 😃👍"

print("===pertanyaan bonus")
print("teman sebelah kamu bau?")
print("y.iya")
print("t.tidak")

pertanyaan_bonus =input("jawaban kamu(y/t):")

if pertanyaan_bonus == "y":
    jawaban = "iya"
    komentar_bonus = "aduh,kasih pewangi darurat dong,darurat nasional ini😷"

elif pertanyaan_bonus == "t":
    jawaban = "tidak"
    komentar_bonus = "tetap fokus dan semangat belajar ya👍👌"

else:
    jawaban = "tdk valid"
    komentar_bonus = "jawaban harus 'y' atau 't' saja."

print("===output data pribadi===")
print(f"namaku:{nama_lengkap}")
print(f"tahun_kelahiranku:{tahun_kelahiran}")
print(f"umurku:{umur}")
print(f"hobiku:{hobi}")
print(f"kelasku:{kelas}")
print(f"cita_citaku:{cita_cita}")
print(f"belajar_yang enak:{"belajar_yang_enak_kapan_menurutmu"}")
print(f"kategori_pilihan:{kategori}")
print(f"detail tambahan:{tambahan}")
print(f"komentar:{komentar}")
print("tmn sebelah kamu bau?")
print("jawaban:",jawaban)
print("komentar:",komentar_bonus)