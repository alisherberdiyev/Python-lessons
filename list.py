# 15/12/2026

# List bilan tanishamiz. List - bu bir nechta elementlarni o'z ichiga olgan ma'lumotlar tuzilmasi bo'lib,
# u tartiblangan va o'zgartirilishi mumkin. Python dasturlash tilida list yaratish uchun kvadrat qavslar [] ishlatiladi.


# kompaniyalar = ["Apple", "Samsung", "Xiaomi", "Huawei", "Oppo"]
# narhlar = [1000, 800, 600, 400, 200]
# sonlar = ["bir", 2, "uch", "to'rt", 5]
# print("Kompaniyalar ro'yxati:\n>>>")
# print("1-kompaniya:", kompaniyalar[0])  # Apple
# print("2-kompaniya:", kompaniyalar[1])  # Samsung
# print("3-kompaniya:", kompaniyalar[2])  # Xiaomi
# print("4-kompaniya:",kompaniyalar[3])  # Huawei
# print("5-kompaniya:",kompaniyalar[4])  # Oppo   
# print("siz qaysi kompaniya telefonini sotib olmoqchisiz?")
# print(input(">>>javobingizni kiriting: ").title())
# kompaniyalar[0]= "zte".title() # Apple o'rniga zte qo'yildi
# print("Kompaniyalar ro'yxati:\n>>>",kompaniyalar)

# .append() metodi listga yangi element qo'shish uchun ishlatiladi.Faqat bitta element qo'shadi va list oxiriga qo'shadi.
tomonlar = ["o'ng", "chap", "yuqori", "past"]
tomonlar.append("markaz") # yangi element qo'shildi
print("tomonlar ro'yxati:\n>>>", tomonlar)


#.insert() metodi listga yangi element qo'shish uchun ishlatiladi. Bu metod listning istalgan joyiga yangi element qo'shadi.
tomonlar.insert(2, "chap yuqori ") # yangi element qo'shildi
print("tomonlar ro'yxati:\n>>>", tomonlar)


# del operatori listdan elementni o'chirish uchun ishlatiladi. del faqat indeks orqali elementni o'chiradi.
del tomonlar[1] # 1-indeksdagi element o'chirildi
print("tomonlar ro'yxati:\n>>>", tomonlar)

# remove() metodi listdan elementni o'chirish uchun ishlatiladi. remove() faqat qiymat orqali elementni o'chiradi.
tomonlar.remove("chap yuqori ") # qiymat orqali element o'chirildi
print("tomonlar ro'yxati:\n--->>>".title(), tomonlar)


# pop() metodi listdan elementni o'chirish uchun ishlatiladi. pop() faqat indeks orqali elementni o'chiradi va o'chirilgan elementni qaytaradi.
tomonlar.pop(2) # 2-indeksdagi element o'chirildi
print("tomonlar ro'yxati:\n--->>>".title(), tomonlar)


# amaliyot
# 1
# ismlar degan ro'yxat yarating va kamida 3 ta yaqin do'stingizning ismini kiriting
ismlar =["Ali","Vali","Hasan"]
# Ro'yxatdagi har bir do'stingizga qisqa xabar yozib konsolga chiqaring: 

print("Salom", ismlar[0], "qalesan?")
print("Salom", ismlar[1], "qalesan?")
print("Salom", ismlar[2], "qalesan?")

# 2
# sonlar deb nomlangan ro'yxat yarating va ichiga turli sonlarni yuklang (musbat, manfiy, butun, o'nlik).
sonlar = [1, -2, 3.5, 4, -5.6]
# Yuqoridagi ro'yxatdagi sonlar ustida turli arifmetik amallar bajarib ko'ring. Ro'yxatdagi ba'zi sonlarning qiymatini o'zgartiring, ba'zilarini esa almashtiring.
print(sonlar[0] + sonlar[1])
sonlar[2] = 7.8 # 3.5 o'rniga 7.8 qo'yildi
print(sonlar[2] * sonlar[3])


# 3
# t_shaxslarva z_shaxslar degan 2 ta ro'yxat yarating va biriga o'zingiz eng ko'p hurmat qilgan tarixiy shaxslarning, ikkinchisiga esa zamonamizdagi tirik bo'lgan shaxslarning ismini kiriting. 
t_shaxslar = ["enshtiyn", "newton", "tesla"]
z_shaxslar = ["bill gates", "steve jobs", "elon musk"]

# Yuqoridagi ro'yxatlarning har biridan bittadan qiymatni sug'urib olib (.pop()), quyidagi ko'rinishda chiqaring:
print("Men tarixiy shaxslardan", t_shaxslar.pop(0),"bilan,\n","zamonaviy shaxslardan esa",z_shaxslar.pop(2),"bilan\n","suhbat qilishni istardim.")


# 4
# friendsnomli bo'sh ro'yxat tuzing va unga .append() yordamida 5-6 ta mehmonga chaqirmoqchi bo'lgan do'stlaringizni kiriting. 
friends = []
friends.append("Ali")
friends.append("Vali")
friends.append("Hasan")
friends.append("Husan")
friends.append("G'ani")

# Yuqoridagi ro'yxatdan mehmonga kela olmaydigan odamlarni .remove() metodi yordamida o'chrib tashlang. 
friends.remove("Husan")
# Ro'yxatning oxiriga, boshiga va o'rtasiga yangi ismlar qo'shing.
friends.append("Sardor") # oxiriga qo'shildi
friends.insert(0, "Aziz") # boshiga qo'shildi
friends.insert(3, "Jasur") # o'rtasiga qo'shildi

# Yangi mehmonlardeb nomlangan bo'sh ro'yxat yarating. .pop() va .append() 
# metodlari yordamida mehmonga kelgan do'stlaringizning ismini friends ro'yxatidan sug'urib olib, mehmonlar ro'yxatiga qo'shing.

mehmonlar=[]
mehmonlar.append(friends.pop(0))
mehmonlar.append(friends.pop(2))
print("Mehmonlar ro'yxati:\n>>>", mehmonlar)
print("Do'stlar ro'yxati:\n>>>", friends)