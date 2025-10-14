#self anahtar kelimesi, sınıf içindeki örnek değişkenlerine ve yöntemlerine erişmek için kullanılır.
class Insan:
    def __init__(self, isim="Tanımlanmamış", yas=0) -> None:
        self.isim = isim
        self.yas = yas

    def bilgileri_goster(self):
        print(f"İsim: {self.isim}, Yaş: {self.yas}")

Insan1 = Insan("Ahmet", 25)
Insan1.bilgileri_goster()
