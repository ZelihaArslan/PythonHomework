"""
Bir kullanıcının iki sayı ve bir matematiksel işlem girdisi alarak basit bir hesap makinesi yapan Python programı yazın. Program şu şekilde çalışmalı:

Kullanıcıdan "Birinci sayı: " sorusuyla birinci sayıyı (float olarak) alın.
Kullanıcıdan "İkinci sayı: " sorusuyla ikinci sayıyı (float olarak) alın.
Kullanıcıdan "İşlem (+, -, *, /): " sorusuyla işlemi alın.
İşleme göre sonucu hesaplayın:

"+" ise toplama,
"-" ise çıkarma,
"*" ise çarpma,
"/" ise bölme (ikinci sayı sıfır değilse; sıfırsa "Hata: Sıfıra bölünemez!" mesajı verin).


Geçersiz işlem girilirse "Geçersiz işlem" mesajı verin.
Sonucu "Sonuç: [sonuc]" formatında ekrana yazdırın.
"""


sayi1 = float(input("Birinci sayı: "))
sayi2 = float(input("İkinci sayı: "))
islem = input("İşlem (+, -, *, /): ")

if islem == "+":
    sonuc = sayi1 + sayi2
elif islem == "-":
    sonuc = sayi1 - sayi2
elif islem == "*":
    sonuc = sayi1 * sayi2
elif islem == "/":
    if sayi2 != 0:
        sonuc = sayi1 / sayi2
    else:
        sonuc = "Hata: Sıfıra bölünemez!"
else:
    sonuc = "Geçersiz işlem"

print("Sonuç:", sonuc)