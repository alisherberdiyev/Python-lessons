# sana:16/12/2026

# cars = ["bmw","porshe","damas","tico","audi"]

# for car in cars:
#     if car == "bmw":
#         print(car.upper())
#     else:
#         print(car.title())


# # SHARTLAR
# # ==   -> TENGMI degani
# # !=   ->TENG EMASMI degani


# ism = "Ali"
# ism.lower()=="ali"

# ism = input("Ismingizni kiriting:\n>>>")
# if ism.lower() == "ali":
#     print(f"Salom {ism.title()}. Xush kelibsan.")
# else:
#     print(f"Uzur,{ism.title()} biz alini kutyapmiz")

# savol_javob = float(input("7x8 nechiga teng\n>>>"))
# if savol_javob == 56:
#     print(f"Savolni to'g'ri ishladingiz")
# else:
#     print("Javob xato!.\nSavolni yana qaytadan ishlab ko'ring")


# yosh = int(input(f"Iltimos yoshingizni kiriting:\n>>>"))
# if yosh>= 18:
#     print(f"Sizning yoshing {yosh}da ekan. Saytga kirshingiz mumkin.")
# else:
#     print(f"Sizning yoshingiz {yosh}da ekan. Bu saytga kirish taqiqlanadi.")

# login = (input("ILtimos loginni kiriting:"))
# if len(login)<= 6:
#     print(f"Login kamida 6ta harfdan iborat bo'lishi kerak.")


# yil = int(input("Iltimos tug'ilgan yilingizni kiriting:" ))
# if 2026-yil<18:
#     print(f"Yoshingiz {2026-yil}da ekan.")
#     print("Kirish mumkin emas.")
# else:
#     print("Xush kelibsiz")

# yosh = int(input("Iltimos yoshingizni kiriting:"))
# if yosh>65 :print("Siz COVID-19 risk guruhida ekansiz.")

# x,y = 24,50
# if x>y:
#     print("x>y") 
# else:
#     print("x<y")


# amaliyot
# 1
# Yangi cars = ['toyota', 'mazda', 'hyundai', 'gm', 'kia'] degan ro'yxat tuzing,
# ro'yxat elementlarining birinchi harfini katta qilib konsolga chqaring. GM uchun ikkala harfni katta qiling.
cars = ['toyota', 'mazda', 'hyundai', 'gm', 'kia']
# for car in cars:
#     if car=="gm":
#         print(car.upper())
#     else:
#         print(car.title())

# 2
# Yuqoridagi mashqni teng emas (!=) operatori yordamida bajaring. 
for car in cars:
    if car!="gm":
        print(car.title())
    else:
        print(car.upper())

# 3
# Foydalanuvchi login ismini so'rang. Agar login admin bo'lsa, "Xush kelibsiz, Admin.
# Foydalanuvchilar ro'yxatini ko'rasizmi?" xabarini konsolga chiqaring. Aks holda, "Xush kelibsiz, {foydalanuvchi_ismi}!"  matnini konsolga chiqaring.
# foydalanuvchilar = ["ali","soli","sobir","admin"]

# login = input("Loginni kiriting:").lower()

# if login.lower() == "admin":
#         print(f"Xush kelibsiz ,Admin.\nFoydalanuvchilar ro'yxatini ko'rasizmi?")
# else :
#         print(f"Xush kelibsiz,{login}")

# 4
# Foydalanuvchidan 2 ta son kiritishni so'rang. Agar ikki son bir-biriga teng bo'lsa,
# "Sonlar teng" ekan degan yozuvni konsolga chiqaring.
# x = int(input("x ga qiymat bering.\n>>>"))
# y = int(input("y ga qiymat bering.\n>>>"))
# if x==y:
#     print("Sonlar teng")
# else:
#     print("Sonlar teng emas")

# 5
# Foydalanuvchidan istalgan son kiritishni so'rang. Agar son manfiy bo'lsa konsolga "Manfiy son",
# agar musbat bo'lsa "Musbat son" degan xabarni chiqaring. 
# son = int(input("Istalgan son kiriting:"))
# if son<0:
#     print("Kiritgan soningiz-manfiy")
# else:
#     print("Kiritgan soningiz-musbat")

# 6
# Foydalanuvchidan son kiritishni so'rang, agar son musbat bo'lsa uning ildizini hisoblab konsolga chiqaring.
# Agar son manfiy bo'lsa, "Musbat son kiriting" degan xabarni chiqaring. 
son = float(input("Istalgan son kiriting:"))
if son>0:
    print(f"{son}ning ildizi:{son**0.5}")
else:
    print("Iltimos musbat son kiriting!")