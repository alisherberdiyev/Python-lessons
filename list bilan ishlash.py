cars = ["porshe","bmw","audi","toyota","mercedes"]
# SORT

# cars.sort()
# print("Tartiblangan ro'yxat:\n>>>", cars)
# cars.sort(reverse=True)
# print("Teskari tartiblangan ro'yxat:\n>>>", cars) # ro'yxatni teskari tartibda chiqaradi

# SORTED

sorted(cars) # ro'yxatni tartiblaydi, lekin asl ro'yxatni o'zgartirmaydi
print("Tartiblangan ro'yxat:\n>>>", sorted(cars))
print(type(cars)) # ro'yxat turini chiqaradi

# SORT REVERSE

raqamlar = [1, 2, 3, 4, -7, -5, -3, 0]
raqamlar.sort(reverse=True) # ro'yxatni teskari tartibda chiqaradi  
print("Teskari tartiblangan ro'yxat:\n>>>", raqamlar)

# RO'YXATNI OXIRIDAN BOSHLAB CHIQARISH
cars.reverse()
print("Ro'yxatni oxiridan boshlab chiqarish:\n>>>", cars)

# RO'YXAT UZUNLIGINI TOPISH
print("Ro'yxat uzunligi:\n>>>", len(cars))

# RANGE()
sonlar= list(range(1,11)) # 1 dan 10 gacha bo'lgan sonlar ro'yxati
print("1 dan 10 gacha bo'lgan sonlar ro'yxati:\n>>>", sonlar)


#RANGE VA QADAM 
juft_sonlar = list(range(0,99,2)) # 0 dan 99 gacha bo'lgan juft sonlar ro'yxati
print("0 dan 99 gacha bo'lgan juft sonlar ro'yxati:\n>>>", juft_sonlar)

toq_sonlar= list(range(1,99,2)) # 1 dan 99 gacha bo'lgan toq sonlar ro'yxati
print("1 dan 99 gacha bo'lgan toq sonlar ro'yxati:\n>>>", toq_sonlar)

# MAX,MIN VA SUM
print("Ro'yxatdagi eng katta son:\n>>>", max(sonlar))
print("Ro'yxatdagi eng kichik son:\n>>>", min(sonlar))
print("Ro'yxatdagi barcha sonlar yig'indisi:\n>>>", sum(sonlar))


# RO'YXATNI KESISH
shaharlar=["Toshkent","Samarqand","Buxoro","Xiva","Termiz"]
print("Ro'yxatni kesish:\n>>>", shaharlar[0:3]) # 0-indeksdan 2-indeksgacha bo'lgan elementlarni chiqaradi
print("Ro'yxatni kesish:\n>>>", shaharlar[2:]) # 2-indeksdan boshlab oxirigacha bo'lgan elementlarni chiqaradi
print("Ro'yxatni kesish:\n>>>", shaharlar[:3]) # 0-indeksdan boshlab 2-indeksgacha bo'lgan elementlarni chiqaradi
print("Ro'yxatni kesish:\n>>>", shaharlar[-3:]) # oxirgi 3 ta elementni chiqaradi
print("Ro'yxatni kesish:\n>>>", shaharlar[:-3]) # oxirgi 3 ta elementni chiqaradi


# NUSXA KO'CHIRISH
shaharlar2=shaharlar[:] # shaharlar ro'yxatining nusxasi

# TUPLE
tomonlar=("o'ng", "chap", "yuqori", "past") # tuple yaratish->bu [] o'rniga () ishlatiladi
# tuple o'zgarmas ro'yxat bo'lib, uning elementlarini o'zgartirish mumkin emas
# qanday tuple elementlarini o'zgartirish mumkin
# 1-tuple ni list ga aylantirib, list elementlarini o'zgartirish va keyin list ni tuple ga aylantirish
tomonlar=list(tomonlar) # tuple ni list ga aylantirish
tomonlar[0]="chap" # list elementlarini o'zgartirish
tomonlar=tuple(tomonlar) # list ni tuple ga aylantirish



# amaliyot
# 1
# O'zingizga ma'lum davlatlarning ro'yxatini tuzing va ro'yxatni konsolga chiqaring
davlatlar = ["O'zbekiston", "Rossiya", "AQSH", "Xitoy", "Germaniya"]
print("Davlatlar ro'yxati:\n>>>", davlatlar)

# 2
# Ro'yxatning uzunligini konsolga chiqaring
print("Davlatlar ro'yxat uzunligi:\n>>>", len(davlatlar))

# 3
# sorted() funktsiyasi yordamida ro'yxatni tartiblangan holda konsolga chiqaring
print("Tartiblangan davlatlar ro'yxati:\n>>>", sorted(davlatlar))

# 4
# sorted() yordamida ro'yxatni teskari tartibda konsolga chiqaring
print("Teskari tartiblangan davlatlar ro'yxati:\n>>>", sorted(davlatlar, reverse=True))

# 5
# Asl ro'yxatni qaytadan konsolga chiqaring
print("Asl davlatlar ro'yxati:\n>>>", davlatlar)    

# 6
# reverse() metodi yordamida ro'yxatni ortidan boshlab chiqaring
davlatlar.reverse()
print("Ro'yxatni ortidan boshlab chiqarish:\n>>>", davlatlar)

# 7
# sort() metodi yordamida ro'yxatni avval alifbo bo'yicha, keyin esa alifboga teskari tartibda konsolga chiqaring.
print("Alifbo bo'yicha tartiblangan davlatlar ro'yxati:\n>>>", sorted(davlatlar))
print("Alifboga teskari tartiblangan davlatlar ro'yxati:\n>>>", sorted(davlatlar, reverse=True))

# 8
# 120 dan 1200 gacha bo'lgan juft sonlar ro'yxatini tuzing
print("120dan 1200 gacha bo'lgan juft sonlar ro'yxati:\n>>>", list(range(120, 1200, 2)))

# 9
# Ro'yxatdagi sonlar yig'indisini hisoblang va konsolga chiqaring
print("Ro'yxatdagi sonlar yog'indisi:\n>>>", sum(list(range(120,1200,2))))

# 10
# Ro'yxatdagi eng katta va eng kichik son o'rtasidagi ayirmani hisoblang va konsolga chiqaring
eng_katta_son = max(list(range(120,1200)))
eng_kichik_son = min(list(range(120,1200)))
print("Ro'yxatdagi eng katta va eng kichik son o'rtasidagi ayirma:\n>>>", eng_katta_son - eng_kichik_son)

# 11
# Ro'yxatdagi elementlar sonini hisoblang
print("Ro'yxatdagi elementlar soni:\n>>>", len(list(range(120,1200))))

# 12
# Ro'yxatning boshidan, o'rtasidan va oxiridan 20 ta qiymatni konsolga chiqaring
print("Ro'yxatning boshidan 20 ta qiymat:\n>>>", list(range(120,1200))[:20])
print("Ro'yxatning o'rtasidan 20 ta qiymat:\n>>>", list(range(120,1200))[len(list(range(120,1200)))//2-10:len(list(range(120,1200)))//2+10])
print("Ro'yxatning oxiridan 20 ta qiymat:\n>>>", list(range(120,1200))[-20:])

# 13
# taomlar degan ro'yxat yarating va ichiga istalgan 5ta taomni kiriting
taomlar = ["osh","mastava","sho'rva","manti","somsa"]

# 14
# nonushta degan yangi ro'yxatga taomlardan nusxa oling
nonushta= taomlar[:]
print("nonushta ro'yxati\n>>>",nonushta)

# 15
# Yangi ro'yxatda faqat nonushtaga yeyiladigan taomlarni qoldiring, va qo'shimcha 2 ta taom qo'shing
del nonushta[1]
del nonushta[3]
nonushta.append("tuxum")
print(nonushta)

# 16
# Ikkala ro'yxatni ham (taomlar va nonushta) konsolga chiqaring
print("taomlar ro'yxati:\n>>>",taomlar)
print("nonushta ro'yxati:\n>>>",nonushta)

# 17
# Yuqoridagi nonushta ro'yxatini o'zgarmas ro'yxatga aylantiring va nonushta[0] = "qaymoq va non" deb qiymat berib ko'ring.

nonushta=("osh","sho'rva","manti","tuxum")
nonushta=list(nonushta)
nonushta[3]=("qaymoq va non")
nonushta = tuple(nonushta)
print(nonushta)