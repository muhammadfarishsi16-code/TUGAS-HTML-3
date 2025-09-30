print("python data structure")
print("=====================")

# set -> {} -> tdk berurutan,berubah,tdk duplikat
game_faras = {"pubg","mortal kombat","hok","COD","naruto shipudden"}
game_faris = {"COD","tekken","basara"}

# .add ()-> menambahkan item ke set
game_faras.add("efootball")
game_faris.add("gembox patch")
game_faras.remove("mortal kombat")

#len ()-> menghitung jumlah item
print("faris ada",len (game_faris),"=>",game_faris)
print("faras ada", len (game_faras),"=>",game_faras)

#union () menggabungkan 2 set berbeda
game_gabungan = game_faras.union(game_faris)
total_game = len(game_gabungan)
print("game gabungan",total_game,"=>",game_gabungan)

#intersection() mencari item yg kembar dari 2 set yg berbeda
#differenci() mencari item yg berbeda dari 2 set yg berbeda
game_kembar = game_faras.intersection(game_faris)
game_beda = game_faras.difference(game_faris)
print("game kembar",game_kembar)
print("game berbeda",game_beda)

#Dict(dictionary)-> {key:value} / {kunci:isinya}
#berurutan berdasarkan key,berubah,key tdk duplikat
daftar_anime = {
    "jujutsu_kaisen":"gojo satoru",
    "one punch man":"saitama",
    "attack_on_titan":"EREN",
    "naruto":"sasuke",
    "waifu":{
        "demons_slayer":"mitsuri",
        "attack_on_titan":"mikasa",
        "naruto":"sakura"
    }
}
print("Daftar anime",daftar_anime)
print("MC ATTACK ON TITAN:",daftar_anime["attack_on_titan"])
print("waifu loli:", daftar_anime["waifu"]["attack_on_titan"])

#menambah / mengubah item value berdasarkan key
daftar_anime["attack_on_titan"]="EREN"
daftar_anime["waifu"]["demon_slayer"]="mitsuri"
print("MC ATTACK ON TITAN BARU:",daftar_anime["attack_on_titan"])
print("waifu loli bisa gede:",daftar_anime["waifu"]["attack_on_titan"])
daftar_anime["wind_breaker"]="sakura"
print("MC wind breaker:", daftar_anime['wind_breaker'])
