#FONKSİYON KULLANMA

def mesaj():
    return print("merhaba nasılsınız")

for i in range(5):
    mesaj()   #Döngü kullanarak böyle
    
print()


def mesaj():
    print("merhaba nasılsınız "*5) #pythonda bırakılan boşluklar görülür
mesaj()

a=5
b=4
topla=a+b
print("Sayıların toplamı:",topla)

def topla(a,b):
    return print(a+b)
print("Sayıların toplamı:")
topla(1,2)

#TOPLAMA İŞLEMİ FONKSİYONU//////////////////////////////////////////////
def topla(a,b):
    return print(a+b)
#ÇIKARMA İŞLEMİ FONKSİYONU//////////////////////////////////////////////
def cikar(a,b):
    return print(a-b)
#ÇARPMA İŞLEMİ FONKSİYONU//////////////////////////////////////////////
def carp(a,b):
    return print(a*b)
#BÖLME İŞLEMİ FONKSİYONU///////////////////////////////////////////////
def bol(a,b):
    return print(a/b)

#////////////////////////////////////İŞLEM SEÇİMİ//////////////////7/////////////////////////

sayı1=float(input("sayı1="))
sayı2=float(input("sayı2="))
print("Yapmak istediğiniz işlemi seçiniz:")
print("1.Toplama\n2.Çıkarma\n3.Çarpma\n4.Bölme") #  \n ile sonraki satıra geçilir
secim=input("İşlem No:")
if secim=='1':
    topla(sayı1,sayı2)
elif secim=='2':
    cikar(sayı1,sayı2)
elif secim=='3':
    carp(sayı1,sayı2)
elif secim=='4':
    if sayı2==0:
        print("sayı 0' a bölünmez")
    else:
        bol(sayı1,sayı2)
else:
    print("geçersiz işlem numarası")
    

