import random

rsayı = random.randint(1, 100)
hak = 3

for i in range(3):
    sayıAI = int(input("Sayı giriniz: "))

    if sayıAI == rsayı:
        print("Tebrikler, doğru bildiniz!")
        break  # Döngüden çık
    elif sayıAI > rsayı:
        print("Daha küçük bir sayı giriniz.")
    else:
        print("Daha büyük bir sayı giriniz.")

    hak -= 1

if hak == 0:
    print("Üzgünüz, hakkınız bitti. Sayı:", rsayı)
    
    #random belirlenen sayıyı kullanıcıya tahmin ettiren program
    
    