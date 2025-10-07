#1. Foydalanuvchidan matn kiritishini so'rang va o'sha matnda nechta harf, raqam, bo’shliq(probel) ishlatilganligini hisoblab chiqaring.
    
#    input: Bir yilda 365 kun mavjud
#    
#    output: Harflar: 17, Raqamlar: 3, Probellar: 4 
yillar= input("Matinni kiriting: ")
sonnlar = ["1", "2", "3", "4", "5", "6", "7", "8", "9"]

harfchalar = 0
ochilgan_joylar = 0
sonnlari = 0

for harf in yillar:
    if harf == " ":
        probel += 1
    elif harf and sonnlar:
        sonnlar += 1
    else:
        harf += 1

print("harf:", harfchalar, " son: ", sonnlar, " probel: ", ochilgan_joylar)
#2. Foydalanuvchidan bir son kiritishini so'rang va 1 dan o'sha songacha juft sonlar yi'g'indisini va toq sonlar yig'indisini hisoblab chiqaring.
    
#   input: 15
#    
#    output: Juftlar: 36, Toqlar: 54
sonnlarning=int(input("Son kiriting: "))
birlashgan=0
birlashmagan=0
for i in range(1,sonnlarning+1):
    if i%2==0:
        birlashgan+=i
    else:
        birlashmagan+=i
print(birlashgan,birlashmagan)