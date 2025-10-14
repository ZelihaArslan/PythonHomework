'''
Soru: Kalıtım ve Erişim Belirleyiciler ile Araç – Otomobil Uygulaması
📌 Görev Tanımı:

Aşağıda bir sınıf yapısının temel iskeleti verilmiştir.
Bu uygulamada “Arac” sınıfından türeyen “Otomobil” sınıfını yazacaksınız.
Program, kullanıcıdan araç bilgilerini alacak, erişim belirleyiciler (private, protected, public) kavramlarını gösterecek,
ve kalıtım yoluyla üst sınıfın özelliklerini alt sınıfa aktaracaktır.

💻 1️⃣ Üst Sınıf — Arac
🔹 Özellikler (Attributes)

__plaka → private

_marka → protected

renk → public

🔹 Metotlar (Methods)

_init_(self, plaka, marka, renk)
→ Üç özelliği başlatır.

bilgi_goster(self)
→ Tüm özellikleri biçimli bir şekilde ekrana yazdırır.

@property ve @setter metotlarını kullanarak plaka bilgisini kontrollü değiştirilebilir hale getirin.

Eğer plaka boş girilirse "⚠️ Plaka bilgisi boş olamaz!" uyarısı versin.

💻 2️⃣ Alt Sınıf — Otomobil (Arac’tan kalıtım alır)
🔹 Ek Özellikler

_vites_turu → protected

__motor_gucu → private

🔹 Metotlar

_init_(self, plaka, marka, renk, vites_turu, motor_gucu)
→ Üst sınıfın kurucusunu super() ile çağırın.

bilgi_goster(self) metodunu override edin (üst sınıftakini genişletin).

Üst sınıfın bilgi_goster() metodunu super() ile çağırın.

Ardından vites türü ve motor gücünü de ekrana yazdırın.

@property ve @setter ile motor gücü 0’dan küçük girilirse uyarı versin.

🧩 3️⃣ Ana Program (main kısmı)

Kullanıcıdan araç bilgilerini isteyin:

Plaka

Marka

Renk

Vites Türü

Motor Gücü

Otomobil sınıfından bir nesne oluşturun ve bilgi_goster() metodunu çağırın.

💡 Beklenen Çıktı Örneği:
Lütfen aracın plakasını girin : 34ABC123
Lütfen aracın markasını girin : Toyota
Lütfen aracın rengini girin : Kırmızı
Lütfen aracın vites türünü girin : Otomatik
Lütfen aracın motor gücünü girin : 120

🚗 Araç Bilgileri
------------------
Plaka: 34ABC123
Marka: Toyota
Renk: Kırmızı
Vites Türü: Otomatik
Motor Gücü: 120 HP
'''
class Arac:
    def __init__(self, plaka="", marka="", renk="") -> None:
        self.__plaka = plaka
        self._marka = marka
        self.renk = renk

    @property
    def plaka(self):
        return self.__plaka

    @plaka.setter
    def plaka(self, plaka):
        if plaka == "":
            print(" Plaka bilgisi boş olamaz!")
        else:
            self.__plaka = plaka

    def bilgi_goster(self):
        print(f"Plaka: {self.plaka}, Marka: {self._marka}, Renk: {self.renk}")
class Otomobil(Arac):
    def __init__(self, plaka="", marka="", renk="", vites_turu="", motor_gucu=0) -> None:
        super().__init__(plaka, marka, renk)
        self._vites_turu = vites_turu
        self.__motor_gucu = motor_gucu

    @property
    def motor_gucu(self):
        return self.__motor_gucu

    @motor_gucu.setter
    def motor_gucu(self, motor_gucu):
        if motor_gucu < 0:
            print(" Motor gücü 0'dan küçük olamaz!")
        else:
            self.__motor_gucu = motor_gucu

    def bilgi_goster(self):
        super().bilgi_goster()
        print(f"Vites Türü: {self._vites_turu}, Motor Gücü: {self.motor_gucu} HP")
Arac1 = Otomobil()
Arac1.plaka = input("Lütfen aracın plakasını girin: ")
Arac1._marka = input("Lütfen aracın markasını girin: ")
Arac1.renk = input("Lütfen aracın rengini girin: ")
Arac1._vites_turu = input("Lütfen aracın vites türünü girin: ")
Arac1.motor_gucu = int(input("Lütfen aracın motor gücünü girin: "))
Arac1.bilgi_goster()
