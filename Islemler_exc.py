# input alarak döngü ile  üssünü alan program yaz fonksiyon kullan
kullanici_sayisi = int(input("Bir sayı girin: "))
üs = int(input("Üssünü girin: "))
while üs > 0:
    sonuc = kullanici_sayisi ** üs
    print(f"{kullanici_sayisi} sayısının {üs}. üssü: {sonuc}")
    break
    # üs değeri 0'dan büyük olduğu sürece döngü devam eder
# döngüden çıkmak için break kullanıldı
# fonksiyon kullanarak
def us_alma(taban,us):
    return taban**us
print(us_alma(2,3))
