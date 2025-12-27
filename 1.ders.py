print("Sayılar=",end="")
for i in range(21,0,-3): #21'den geriye 3'er 3'er azalttık 0 olana kadar
    print(i,end="")
    
print() #Araya boşluk ekler   

print("Sayılar=",end="")
for i in range(0,15,+3):
    print(i,end="") 
    
print()  


# #Türkçe karakter uyarısı veren program
harf="şıöçüğ"
parola=input("parola:")
for i in parola:
    if i in harf:
        i==harf
        print("Türkçe karakter kullanılmaz")
    else:
        print("Parola biçimi doğru")
    break
 
#İlk metinde olan ama ikinci metinde olmayan öğeleri yazdırmak

a="yapay"
b="zeka"
for i in b:
    if not i in a:
       print(i) 
       
#a değişkenini i değişkenine aktar ve b değişkenine aktar b'de olmayan a'nın farkını çözmek için a ile başlanır

#Döngüden çıkış ya da devam komutları

dersler=("matematik","fizik","kimya","beden","resim","müzik")
j=1
for i in dersler:
    if i=="müzik":
       continue #devam komutu
    print(j,")",i)
    j+=1 #(j=j+1) =bu şekilde de yazılır

dersler=("matematik","fizik","kimya","beden","müzik")
print(dersler[0])
print(dersler[1])
print(dersler[2])
print(dersler[3])
print(dersler[4]) 

#indis kullanarak sıralama yaptık

#bu şekilde de olur
print(f'{dersler[0],dersler[1],dersler[2],dersler[3],dersler[4]}') #tek satırda yazabiliriz

for i in dersler:
    if(i=='kimya'or i=='beden'): #kimya ve bedeni atlayarak yaz
        continue
    print(i)
    
#or komutu ve anlamına gelir


    

    
