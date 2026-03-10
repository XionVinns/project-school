class BangunDatar:
    pass
class Persegi(BangunDatar):
    def luas(self,sisi):
        print("Luas Persegi:" ,sisi*sisi)
class Lingkaran(BangunDatar):
    def luas(self, r):
        print("Luas Lingkaran:", 3.14 * r * r)
    pilih = input("Pilih bangun(persegi/lingkaran:)")
if pilih == "persegi": # type: ignore
    sisi = int(input("masukan sisi:"))
    p = Persegi()
    p.luas(sisi)
else:
    r = int(input("masukan jari jari"))
    l = Lingkaran()
    l.luas(r)