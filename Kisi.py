class Kisi:
    def __init__(self, isim="", soyisim="", yas=0) -> None:
        self._isim = isim
        self._soyisim = soyisim
        self._yas = yas

    @property #getter
    def isim(self):
        return self._isim

    @isim.setter
    def isim(self, isim):
        self._isim = isim

    @property
    def soyisim(self):
        return self._soyisim

    @soyisim.setter
    def soyisim(self, soyisim):
        self._soyisim = soyisim

    @property
    def yas(self):
        return self._yas

    @yas.setter
    def yas(self, value):
        self._yas = value

    def bilgileri_goster(self):
        print(f"İsim: {self.isim}, Yaş: {self.yas}")

kisi = Kisi()
kisi.isim = "Ali"
kisi.soyisim = "Veli"
kisi.yas = 30
print(kisi.isim)
print(kisi.soyisim)
print(kisi.yas)
