class Ogrenci:
    def __init__(self)-> None:
        self.isim=""
        self.soyisim=""
        self.numara=0
    def bilgi_gir(self):
        self.isim=input("İsim:")
        self.soyisim=input("Soyisim:")
        self.numara=int(input("Numara:"))
    
    def bilgileriGoster(self):
       print(f"İsim:{self.isim} Soyisim:{self.soyisim} Numara:{self.numara}")
# input alarak döngü ile  üssünü alan program yaz fonksiyon kullan

ogrenci = Ogrenci()
ogrenci.bilgi_gir()
ogrenci.bilgileriGoster()