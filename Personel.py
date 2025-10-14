'''
Alıştırma: Personel Sınıfı ve Property Kullanımı
🎯 Görev Tanımı:

Bir şirketin çalışanlarını temsil eden bir Personel sınıfı yazın.
Bu sınıfın içinde, çalışanların maaş bilgisinin doğru şekilde yönetilmesini sağlayacak property yapısını kullanın.

💻 1. Adım — Sınıfı Tanımlayın

Personel adında bir sınıf oluşturun.

Yapıcı (constructor) metodu _init_ içinde şu özellikler bulunsun:

isim

soyisim

maas

🧱 2. Adım — Kapsülleme (Encapsulation)

maas değeri özel (private) olmalıdır → _maas

@property kullanarak:

maas bilgisini okurken (personel1.maas) ekrana yazdırabilin.

@maas.setter ile maaş değeri değiştirildiğinde şu kontrolü yapın:

Maaş 0’dan küçük olamaz.
Eğer kullanıcı negatif maaş girerse uyarı verin: "⚠️ Maaş negatif olamaz!"

Eğer maaş geçerliyse değeri güncelleyin.

📤 3. Adım — Bilgi Gösterme Metodu

bilgileri_goster() isimli bir metot yazın.
Çalışanın ad, soyad ve maaş bilgisini ekrana yazdırsın.
'''
#private değişkenler sadece sınıf içinden erişilebilir.
#self ile erişilir.
#protected değişkenler ise sınıf ve alt sınıflar tarafından erişilebilir.
class Personel:
    def __init__(self, isim="Tanımlanmamış", soyisim="Tanımlanmamış", maas=0) -> None:
        self.isim = isim
        self.soyisim = soyisim
        self.__maas = maas

    @property
    def maas(self):
        return self.__maas

    @maas.setter
    def maas(self, yeni_maas):
        if yeni_maas < 0:
            print("Maaş negatif olamaz!")
        else:
            self.__maas = yeni_maas

    def bilgileri_goster(self):
        print(f"İsim: {self.isim}, Soyisim: {self.soyisim}, Maaş: {self.maas}")
personel=Personel()
personel.isim="Zeliha"
personel.soyisim="Arslan"
personel.maas=60000
personel.bilgileri_goster()