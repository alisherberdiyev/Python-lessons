#sana:12/14/2026
# %%
print(2**4)
print("men \"macbook\" sotib oldim")
#""" va \n matnni 2qatorga bo'lish
print("""Alisher
Berdiyev""")
print("Alisher\nBerdiyev")

# o' yozish uchun o\' mana bunday qilib yozish kerak
print("Alisher jo\'natib yubordi")

print(2+28*2)

#** bu sonning darajasini hisoblaydi
print(2**3)
#// bu sonni butun qism bilan bo'ladi
print(8/2)
print(9//2)

print("3x3=",3*3)

#belgilar

#Bo'lish va butun qismini olish
#5//6=0

#Exponenta (daraja/ildiz)
#5**6=15625

#%
#Bo'linmaning qoldig'ini olish
#15%6=3

#amaliyot
#1
print('"BMW", "nexia" , \'toyoto\' mashinalar bor')
#2
print(5**4)
#3
print(99%2)
#4
#Radiusi 5 ga teng bo'lgan aylananing uzunligi quyidagicha hisoblanadi
print(2*5*3.14159)
#Tomonlari 125 ga teng kvadratning yuzi va perimetrini toping
print(125**2)#yuza
print(125*4)#perimetr

#5
#Diametri 12 ga teng bo'lgan doiraning yuzini toping  (π=3.14 deb oling)
print(6**2*3.14)

#6
#Katetlari 6 va 7 bo'lgan to'g'ri burchakli uchburchakning gipotenuzasini toping
import math
a=6
b=7
# 1-usul: Tayyor funksiya orqali (eng qulay)
c = math.hypot(a, b)
print(c)


print("7ning kvadrati",7**2)

print(45*6,"daqiqa","bu-",(45*6)//60,"soat",(45*6)%60,"daqiqaga teng")



#Mini loyiha — xarid cheki
s=8000
r=3000
print("Mahsulot nomlari:\n Ruchka-",r,"x5=",r*5,"so'm\n Suv-",s,"x5=",s*5,"so'm")



ism = "Anvar"
yosh = 25

print(ism)




vaqt=int(input("1kunda necha daqiqa ishlash kerak: "))
print("1 kunda ishlash kerak bo'lgan daqiqa:",vaqt,"va bu 1haftada->",(vaqt*7)//60,"soat",(vaqt*7)%60,"daqiqaga teng")

