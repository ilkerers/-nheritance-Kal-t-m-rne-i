# Üst sınıf (base class)
class Calisan:
    def __init__(self, isim, maas):
        self.isim = isim
        self.maas = maas
    
    def calis(self):
        print(f"{self.isim} çalışıyor...")

    def bilgi(self):
        print(f"Çalışan: {self.isim}, Maaş: {self.maas} TL")
    
    def zam_yap(self, miktar):
        self.maas += miktar
        print(f"{self.isim} için maaş {miktar} TL artırıldı. Yeni maaş: {self.maas} TL")


# Alt sınıf (inheritance)
class Muhendis(Calisan):
    def __init__(self, isim, maas, uzmanlik):
        # Üst sınıfın init fonksiyonunu çağırıyoruz
        super().__init__(isim, maas)
        self.uzmanlik = uzmanlik
    
    def calis(self):   # Metodu override ediyoruz
        print(f"Mühendis {self.isim}, {self.uzmanlik} üzerine çalışıyor...")


# Başka bir alt sınıf
class Mudur(Calisan):
    def __init__(self, isim, maas, departman):
        super().__init__(isim, maas)
        self.departman = departman

    def calis(self):  # Override
        print(f"Müdür {self.isim}, {self.departman} departmanını yönetiyor...")

    def terfi(self, calisan, miktar):
        calisan.zam_yap(miktar)
        print(f"{calisan.isim}, {self.isim} tarafından terfi ettirildi!")
    

# Nesneler oluşturalım
ali = Calisan("Ali", 15000)
ayse = Muhendis("Ayşe", 20000, "Yazılım")
mehmet = Mudur("Mehmet", 30000, "IT")

# Metotları çağıralım
ali.bilgi()
ayse.bilgi()
mehmet.bilgi()

print("\n--- Çalışmalar ---")
ali.calis()
ayse.calis()
mehmet.calis()

print("\n--- Terfi ve Zam ---")
mehmet.terfi(ayse, 5000)   # Müdür, mühendise zam yapıyor
ayse.bilgi()

