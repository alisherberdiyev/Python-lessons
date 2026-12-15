# 12/14/2026


# %%
# kompaniya="OpenAI"
# ishchi="ChatGPT"
# print(f"{kompaniya} kompaniyasining ishchisi {ishchi}")
# # 

# mahsus belgilar ro'yxati
# \n - yangi qatorga o'tish 
# \t - tabulyatsiya (bo'sh joy)
# \ - o'zini o'zi chiqarish

# print("bu matnning 1-qatori\nbu matnning 2-qatori")
# print("bu matnning bo'sh joy qissmi \tbu keyingi qismi")


kompaniya="OpenAI"
# ishchi="ChatGPT"
# ishchi=ishchi.upper()#barcha harflarni katta qiladi
# print(f"{kompaniya} kompaniyasining ishchisi {ishchi}".upper())#barcha harflarni katta qiladi
# print(f"{kompaniya} kompaniyasining ishchisi {ishchi}".lower())#barcha harflarni kichik qiladi
# print(f"{kompaniya} kompaniyasining ishchisi {ishchi}".title())#har bir so'zning birinchi harfini katta qiladi  
# print(f"{kompaniya} kompaniyasining ishchisi {ishchi}".capitalize())#1-harfini katta qiladi


# ism= input("Ismingizni kiriting: ")
# print(f"Salom {ism.title()}, xush kelibsiz!")


# amaliyot
# 1
# kocha= "Bog'bon ko'chasi"
# mahalla = "kimyogar mahallasi"
# tuman = "nishon tuman"
# viloyat = "qashqadaryo viloyati"
# print(f" Sizning yashash manzilingiz {viloyat} ,{tuman}, {mahalla}, {kocha} to'g'rimi?")

# 2
# kocha= input("Ko'changizni kiriting: ")
# mahalla = input("Mahallangizni kiriting: ")
# tuman = input("Tumaningizni kiriting: ")
# viloyat = input("Viloyatingizni kiriting: ")
# print(f" Sizning yashash manzilingiz {viloyat.title()} viloyati, \n{tuman.title()} tumani, \n{mahalla.title()} mahallasi, \n{kocha.title()} ko'chasi \n>>>>>to'g'rimi?")

# 3
print("kursga yozilish uchun quyidagi ma'lumotlarni kiriting:\n>>>")
oquvchi_ism_familiyasi=input("Ismingiz va familiyangizni kiriting: ")
kurs_nomi=input("Kurs nomini kiriting: ")
print(f"{oquvchi_ism_familiyasi.title()}, darslarga yozilish uchun sizga {kurs_nomi.title()} kursiga ro'yxatdan o'tish uchun ma'lumotlar yuborildi. \n>>>ma'lumotlar sizga tez orada sms orqali yuboriladi")
