'''
Soru: Dikdörtgen Sınıfı Uygulaması
📌 Görev Tanımı:

Aşağıda bir sınıf iskeleti verilmiştir.
Bu sınıfı kullanarak dikdörtgenin kenar bilgilerini kullanıcıdan alacak,
alanını ve çevresini hesaplayacak bir Python programı yazınız.

💻 1. Adım — Sınıfı Tanımlayın

Dikdortgen adında bir sınıf oluşturun.

Bu sınıfın özellikleri (attributes):

kisa_kenar

uzun_kenar

Kurucu metod (_init_) içinde bu iki değişkeni tanımlayın ve varsayılan olarak 0 atayın.

🧮 2. Adım — Metotları Yazın

Aşağıdaki metotları oluşturun:

🔹 a) kenar_gir(self)

Kullanıcıdan kısa ve uzun kenar uzunluklarını input() ile isteyin ve int tipine dönüştürün.
Girilen değerleri sınıf özelliklerine atayın.

🔹 b) alan_hesapla(self)

Dikdörtgenin alanını hesaplayın:

alan
=
𝑘
ı
𝑠
𝑎
_
𝑘
𝑒
𝑛
𝑎
𝑟
×
𝑢
𝑧
𝑢
𝑛
_
𝑘
𝑒
𝑛
𝑎
𝑟
alan=kısa_kenar×uzun_kenar

ve sonucu döndürün (return).

🔹 c) cevre_hesapla(self)

Dikdörtgenin çevresini hesaplayın:

c
¸
evre
=
2
×
(
𝑘
ı
𝑠
𝑎
_
𝑘
𝑒
𝑛
𝑎
𝑟
+
𝑢
𝑧
𝑢
𝑛
_
𝑘
𝑒
𝑛
𝑎
𝑟
)
c
¸
	​

evre=2×(kısa_kenar+uzun_kenar)

ve sonucu döndürün (return).

🔹 d) bilgi_goster(self)

Ekrana dikdörtgenin tüm bilgilerini (kısa kenar, uzun kenar, alan, çevre) biçimli olarak yazdırın.
(İpucu: format() veya f-string kullanılabilir.)

🚀 3. Adım — Nesne Oluşturma ve Metotları Çağırma

Programın sonunda:

d1 adında bir Dikdortgen nesnesi oluşturun.

Sırasıyla şu metotları çağırın:

kenar_gir()

alan_hesapla()

cevre_hesapla()

bilgi_goster()

📤 Beklenen Çıktı Örneği:
lutfen dikdortgenin kisa kenarını girin : 5
lutfen dikdortgenin uzun kenarini girin : 8

Dikdortgenin kisa kenari = 5
Dikdortgenin uzun kenari = 8
Dikdortgenin cevresi = 26
Dikdortgenin alanı = 40
'''
class Dikdortgen:
    def __init__(self, kisa_kenar=0, uzun_kenar=0):
        self.kisa_kenar = kisa_kenar
        self.uzun_kenar = uzun_kenar

    def kenar_gir(self):
        self.kisa_kenar = int(input("Lütfen dikdörtgenin kısa kenarını girin: "))
        self.uzun_kenar = int(input("Lütfen dikdörtgenin uzun kenarını girin: "))

    def alan_hesapla(self):
        return self.kisa_kenar * self.uzun_kenar

    def cevre_hesapla(self):
        return 2 * (self.kisa_kenar + self.uzun_kenar)

    def bilgi_goster(self):
        alan = self.alan_hesapla()
        cevre = self.cevre_hesapla()
        print(f"Dikdörtgenin kısa kenarı = {self.kisa_kenar}")
        print(f"Dikdörtgenin uzun kenarı = {self.uzun_kenar}")
        print(f"Dikdörtgenin çevresi = {cevre}")
        print(f"Dikdörtgenin alanı = {alan}")
Dikdortgen1 = Dikdortgen()
Dikdortgen1.kenar_gir()
Dikdortgen1.bilgi_goster()