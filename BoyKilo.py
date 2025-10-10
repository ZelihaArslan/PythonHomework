"""
Bir kullanıcının boyunu (metre cinsinden) ve kilosunu (kilogram cinsinden) alarak Vücut Kitle İndeksi'ni (VKİ) hesaplayan ve buna göre kişinin durumunu belirleyen bir Python programı yazın. Program şu şekilde çalışmalı:

Kullanıcıdan boy ve kilo girdilerini alın.
VKİ'yi hesaplayın: VKİ = kilo / (boy²).
VKİ değerine göre durumu şu kategorilere ayırın:

VKİ < 18.5 ise: "Zayıf"
18.5 ≤ VKİ < 25 ise: "Normal"
25 ≤ VKİ < 30 ise: "Fazla kilolu"
VKİ ≥ 30 ise: "Obez"


Sonucu "VKİ: x.xx - Durum: [durum]" formatında ekrana yazdırın (VKİ değeri iki ondalık basamaklı olsun).
"""


boy = float(input("Boyunuz (m): "))
kilo = float(input("Kilonuz (kg): "))

vki = kilo / (boy ** 2)

if vki < 18.5:
    durum = "Zayıf"
elif vki < 25:
    durum = "Normal"
elif vki < 30:
    durum = "Fazla kilolu"
else:
    durum = "Obez"

print(f"VKİ: {vki:.2f} - Durum: {durum}")
