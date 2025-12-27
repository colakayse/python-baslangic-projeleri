import cv2 as cv
resim=cv.imread(r"C:\Users\Huawei\Desktop\b9502ad7-c27f-4c4a-82fe-a0ac94fdbd38.jpg")
# Eğer resim başarılı bir şekilde okunmuşsa
if resim is not None:
    # Resmi görüntüle    
    cv.imshow('Resim', resim)
    
    # Bir tuşa basılana kadar bekleme
    cv.waitKey(0)
    
    # Pencereleri kapatma
    cv.destroyAllWindows()
else:
    print("Resim bulunamadı!")
