# 18/12/20206


# yosh = int(input("Iltimos yoshingizni kiriting:"))
# if yosh <=4:
#     narh=0
# elif yosh <=12:
#     narh = 5000
# elif yosh <=18:
#     narh = 7000
# else:
#     narh = 10000

# print(f"Sizning kirish narhingiz {narh} so'm.")


# kun = input("Bugun nima kun?")
# harorat = float(input("Havo harorati qanday?"))

# if kun.lower()== "yakshanba" and harorat >=30:
#     print("Cho'milgani ketdik.")
# elif kun.lower()=="yakshanba" and harorat <29:
#     print("Uyda dam olamiz.")

# kun = input("Bugun kun nima?")
# harorat = float(input("Havo harorati qanday?"))

# if (kun.lower()=="yakshanba" or kun.lower()=="shanba") and harorat >= 35:
#     print("Cho'milgani ketdik.")
# elif (kun.lower() == "yakshanba" or kun.lower()== "shanba") and harorat <35:
#     print("Uyda dam olamiz.")

# narh = 20000
# choy = True
# salat = True

# if choy and salat:
#     narh = narh+10000
# elif choy or salat:
#     narh= narh+5000

# print(f"Jami {narh} so'm")

# narh = 12000
# choy=1
# salat = 0 
# non = 1
# assorti = 1

# if choy:
#     print("Mijoz choy oldi.")
#     narh = narh+3000
# if salat:
#     print("Mijoz salat oldi.")
#     narh = narh+4000
# if non:
#     print("Mijoz non oldi. ")
#     narh = narh +2000
# if assorti:
#     print("Mijoz assorti oldi")
#     narh = narh + 10000

# print(f"Jami {narh} so'm.")


# menu = ["osh","manti","kabob","somsa"]
# ovqat = input("Nima ovqat yeysiz?")

# if ovqat.lower() in menu:
#     print("buyurtma qabul qilindi.")
# else:
#     print("Afsuski,bizda bunday ovqat yo'q.")


# menu = ["lacetti","malibu","damas","tico","nexia"]
# buyurtmalar = ["lacetti","traverse","damas","cobalt"]
# if buyurtmalar:
#     for buyurtma in buyurtmalar:
#         if buyurtma in menu:
#             print(f"Menuda {buyurtma} bor.")
#     else:
#         print(f"Kechirasiz bizda {buyurtma} yo'q.")
# else:
#     print("Savatingiz bo'sh.")

# amaliyot
# 1
# # Foydalanuvchidan juft son kiritishni so'rang. Agar foydalanuvchi juft son kiritsa "Rahmat!", agar toq son kiritsa "Bu son juft emas" degan xabarni chiqaring.
# son = int(input("Iltimos juft son kiriting:"))
# if son%2==0:
#     print("Rahmat")
# else:
#     print("Juft son emas.")

# 2
# Foydalanuvchi yoshini so'rang, va muzeyga kirish uchun chipta narhini quyidagicha chiqaring:

# Agar foydalanuvchi 4 yoshdan kichkina yoki 60 dan katta bo'lsa bepul

# Agar foydalanuvchi 18 dan kichik bo'lsa 10000 so'm

# Agar foydalanuvchi 18 dan katta bo'lsa 20000 so'm

# yosh = int(input("Yoshingizni kiritng:"))

# if yosh<4 or yosh>60:
#     print("Sizga bepul.")

# elif yosh<18:
#     print("Sizga chipta narxi 10.000 so'm")
# else:
#     print("Sizga chipta narxi 20.000 so'm")

# 3
# Foydalanuvchidan ikita son kiritishni so'rang, sonlarni solishtiring va ularning teng yoki katta/kichikligi haqida xabarni chiqaring
# x = int(input("1-sonni kiriting:"))
# y = int(input("2-sonni kiriting:"))
# if x>y:
#     print(f"{x}>{y}")
# elif x<y:
#     print(f"{x}<{y}")


# 4
# mahsulotlar degan ro'yxat yarating va kamida 10 ta turli mahsulotni kiriting. Yangi, savat degan bo'sh ro'yxat yarating
# va foydalanuvchidan savatga kamida 5 ta mahsulot kiritishni so'rang. Savatdagi elementlarni, mahsulotlar ro'yxati bilan solishtiring va
# qaysi biri ro'yxatda bo'lsa "Mahsulot do'konimizda bor" aks holda, "Mahsulot do'konimizda yo'q" degan xabarlarni chiqaring.
# mahsulotlar = ["anor","uzum","shaftoli","banan","pamidor","xurmo","ananas","pista","keshyu","cola"]
# buyurtmalar = []
# for n in range(5):
#     buyurtma=input(f"Savatga {n+1}-mahsulotni qo'shing:  ")
#     buyurtmalar.append(buyurtma)
# if buyurtmalar:
#     for buyurtma in buyurtmalar:
#         if buyurtma in mahsulotlar:
#             print(f"{buyurtma} ro'yxatda bor.")
#         else:
#             print(f"Kechirasiz, {buyurtma} ro'yxatda yo'q.")
# else:
#     print("Savatingiz bo'sh.")


# 5
# foydalanuvchilar degan ro'yxat tuzing, va kamida 5 ta login qo'shing.
# Foydalanuvchidan yangi login tanlashni so'rang va foydalanuvchi kiritgan loginni foydalanuvchilar degan ro'yxatning tarkibi bilan solishtiring.
# Agar ro'yxatda bunday login mavjud bo'lsa, "Login band, yangi login tanlang!" aks holda "Xush kelibsiz, foydalanuvchi!" xabarini chiqaring.

# foydalanuvchilar = ["odil","husan","hasan","kamron"]
# login = input("Yangi loginni kiriting:")
# for user in foydalanuvchilar:
#     if login == user:
#         print("Bu login band")
# else:
#         print(f"Xush kelibsiz, {login}!")


# 6
# Foydalanuvchidan biror butun son kiritishni so'rang.
# Foydalanuvchi kiritgan sonni 2 da 10 gacha bo'lgan sonlardan qay biriga qoldiqsiz bo'linishini konsolga chiqaring. 
son= int(input("Istalgan biror-bir son kiriting:"))
for n in range(2,11):
    if son % n ==0:
        print(f"{son}soni {n}ga qoldiqsiz bo'linadi.")