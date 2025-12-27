# print(4*str(4)) #4444


#/////////////////////////////////////////////////////////////////////////////////
# def f(x):
#     print('x parametresinin aldığı değer:', x)
#     y = x + 5
#     print('hesaplama sonucu:',y)

# # Fonksiyonu çağırıyoruz
# f(3)  # Bu satır eklendiğinde fonksiyon çalışacak ve çıktı verecektir.

# f(-2)

#////////////////////////////////////////////////////////////////////////////////
# def bolum(bolunen, bolen):
#     """Verilen iki sayıyı birbirine böler ve sonucu ekrana yazdırır."""
#     try:
#         sonuc = bolunen / bolen
#         print(sonuc)
#     except TypeError:
#         print("Lütfen sadece sayısal değerler girin.")
#     except ZeroDivisionError:
#         print("Bir sayıyı sıfıra bölemezsiniz.")

# # Doğru kullanım:
# bolum(6, 4)  # Çıktı: 1.5

#////////////////////////////////////////////////////////////////////////////
# topla=0
# for i in range(5):
#     sayı=int(input("sayı=")) #kullanıcının girdiği sayılar
#     topla=topla+sayı #sayıları toplar
# print("girdiğiniz sayıların toplamı",topla) #Toplam

#////////////////////////////////////////////////////////////////////////////

#ÇİFT TEK SAYI BELİRLEYİCİ

# sayı=int(input("sayı="))
# if sayı%2==0:
#     print("çift sayı")
# if sayı%2==1:
#     print("tek sayı")
# else:
#     print("sayı 0")

#////////////////////////////////////////////////////////////////////////////////   

i=10
while i>=1:
    print(i)
    i=i-1
    
#10'dan geriye yazdırma
#///////////////////////////////////////////////////////////////////////////