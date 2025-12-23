# This Python file uses the following encoding: utf-8
import sys
import datetime
import random

from PySide6.QtWidgets import QApplication, QWidget
from PySide6.QtGui import Qt
# Important:
# You need to run the following command to generate the ui_form.py file
#     pyside6-uic form.ui -o ui_form.py, or
#     pyside2-uic form.ui -o ui_form.py
from ui_form import Ui_anaPencere
from ui_form2 import Ui_Form

def fiyatlariKaydet(yeniFiyatListesiDict):
    with open('fiyat.inf', 'w') as f:
        for key, value in yeniFiyatListesiDict.items():
            f.write(f"{key}={value}\n")

def fiyatlariYukle():
    varsayilanFiyatlar = {
        "Kızartma": 100,
        "Öğle Yemeği": 250,
        "Burger": 150,
        "Pizza": 200,
        "Cheese burger": 170,
        "Icecekler": 40,
        }

    fiyatlar = {}
    with open('fiyat.inf', 'r') as f:
        for line in f:
            line = line.strip()
            if line:
                key, value = line.split('=')
                fiyatlar[key.strip()] = float(value.strip())

    varsayilanFiyatlar.update(fiyatlar)
    return varsayilanFiyatlar

class anaPencere(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.ui = Ui_anaPencere()
        self.ui.setupUi(self)

        zaman = datetime.datetime.now()
        self.ui.tarih.setText(str(zaman.strftime("%d %b %Y %H:%M:%S")))

        self.ui.btn0.clicked.connect(lambda: self.yazdir("0"))
        self.ui.btn1.clicked.connect(lambda: self.yazdir("1"))
        self.ui.btn2.clicked.connect(lambda: self.yazdir("2"))
        self.ui.btn3.clicked.connect(lambda: self.yazdir("3"))
        self.ui.btn4.clicked.connect(lambda: self.yazdir("4"))
        self.ui.btn5.clicked.connect(lambda: self.yazdir("5"))
        self.ui.btn6.clicked.connect(lambda: self.yazdir("6"))
        self.ui.btn7.clicked.connect(lambda: self.yazdir("7"))
        self.ui.btn8.clicked.connect(lambda: self.yazdir("8"))
        self.ui.btn9.clicked.connect(lambda: self.yazdir("9"))
        self.ui.btnKusurat.clicked.connect(lambda: self.yazdir("."))
        self.ui.btnTopla.clicked.connect(lambda: self.yazdir("+"))
        self.ui.btnCikar.clicked.connect(lambda: self.yazdir("-"))
        self.ui.btnCarp.clicked.connect(lambda: self.yazdir("*"))
        self.ui.btnBol.clicked.connect(lambda: self.yazdir("/"))
        self.ui.btnHesapla.clicked.connect(self.hesapla)
        self.ui.btnSil.clicked.connect(self.silme)

        self.ui.btnKapat.clicked.connect(self.kapat)
        self.ui.btnFiyatlar.clicked.connect(self.fiyatGuncelle)
        self.ui.btnSifirla.clicked.connect(self.sifirla)
        self.ui.btnToplam.clicked.connect(self.toplamHesapla)

        self.mevcutFiyatlar = fiyatlariYukle()

        self.siparisNo()

    def sayiyaCevir(self, lineEdit):
        metin = lineEdit.text().strip().replace(',', '.')
        return float(metin or "0")

    def toplamHesapla(self):
        kizartmaAdet = self.sayiyaCevir(self.ui.kizartma)
        ogleAdet = self.sayiyaCevir(self.ui.ogle)
        burgerAdet = self.sayiyaCevir(self.ui.burger)
        pizzaAdet = self.sayiyaCevir(self.ui.pizza)
        cBurgerAdet = self.sayiyaCevir(self.ui.cBurger)
        icecekAdet = self.sayiyaCevir(self.ui.icecek)

        fiyatKizartma = self.mevcutFiyatlar.get("Kızartma", 0)
        fiyatOgle = self.mevcutFiyatlar.get("Öğle Yemeği", 0)
        fiyatBurger = self.mevcutFiyatlar.get("Burger", 0)
        fiyatPizza = self.mevcutFiyatlar.get("Pizza", 0)
        fiyatCheese = self.mevcutFiyatlar.get("Cheese burger", 0)
        fiyatIcecek = self.mevcutFiyatlar.get("Icecekler", 0)

        oranServis = 0.10
        oranKDV = 0.18

        araToplam = (kizartmaAdet * fiyatKizartma) + (ogleAdet * fiyatOgle) + (burgerAdet * fiyatBurger) + (pizzaAdet * fiyatPizza) + (cBurgerAdet * fiyatCheese) + (icecekAdet * fiyatIcecek)

        servisUcreti = araToplam * oranServis
        altToplam = araToplam + servisUcreti
        kdvTutari = altToplam * oranKDV
        genelToplam = altToplam + kdvTutari

        self.ui.fiyat.setText(f"{araToplam:.2f}")
        self.ui.servisHizmet.setText(f"{servisUcreti:.2f}")
        self.ui.kdv.setText(f"{kdvTutari:.2f}")
        self.ui.altToplam.setText(f"{altToplam:.2f}")
        self.ui.toplam.setText(f"{genelToplam:.2f}")

        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        siparisNo = self.ui.siparisNo.text()

        with open('satis.txt', 'a') as f:
            f.write("----------------------------------------\n")
            f.write(f"Sipariş Tarihi: {timestamp}\n")
            f.write(f"Sipariş No: {siparisNo}\n")
            f.write("\n Sipariş Detayları \n")

            if kizartmaAdet > 0:
                f.write(f"  - Kızartma:     {kizartmaAdet} adet x {fiyatKizartma:.2f} TL\n")
            if ogleAdet > 0:
                f.write(f"  - Öğle Yemeği:  {ogleAdet} adet x {fiyatOgle:.2f} TL\n")
            if burgerAdet > 0:
                f.write(f"  - Burger:   {burgerAdet} adet x {fiyatBurger:.2f} TL\n")
            if pizzaAdet > 0:
                f.write(f"  - Pizza:    {pizzaAdet} adet x {fiyatPizza:.2f} TL\n")
            if cBurgerAdet > 0:
                f.write(f"  - Cheese Burger:    {cBurgerAdet} adet x {fiyatCheese:.2f} TL\n")
            if icecekAdet > 0:
                f.write(f"  - İçecekler:    {icecekAdet} adet x {fiyatIcecek:.2f} TL\n")

            f.write("\n Hesap Özeti\n")
            f.write(f"  Ara Toplam:      {araToplam:.2f} TL\n")
            f.write(f"  Servis Hizmeti:  {servisUcreti:.2f} TL\n")
            f.write(f"  Alt Toplam:      {altToplam:.2f} TL\n")
            f.write(f"  KDV Tutarı:      {kdvTutari:.2f} TL\n")
            f.write(f"  GENEL TOPLAM:    {genelToplam:.2f} TL\n")

    def siparisNo(self):
        sipNo = random.randint(1, 5000)
        self.ui.siparisNo.setText(str(sipNo))

    def sifirla(self):
        self.siparisNo()
        self.ui.kizartma.clear()
        self.ui.ogle.clear()
        self.ui.burger.clear()
        self.ui.pizza.clear()
        self.ui.cBurger.clear()
        self.ui.icecek.clear()
        self.ui.fiyat.clear()
        self.ui.servisHizmet.clear()
        self.ui.kdv.clear()
        self.ui.altToplam.clear()
        self.ui.toplam.clear()

    def fiyatGuncelle(self):
        self.w = fiyatPencere(self)
        self.w.show()

    def yazdir(self,char):
        self.ui.hesapSonuc.setText(self.ui.hesapSonuc.text() + char)

    def hesapla(self):
        self.ui.hesapSonuc.setText(str(eval(self.ui.hesapSonuc.text())))

    def silme(self):
        self.ui.hesapSonuc.clear()

    def kapat(self):
        self.close()

class fiyatPencere(QWidget):
    def __init__(self, deger):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)
        self.deger = deger
        self.setWindowFlags(Qt.WindowTitleHint | Qt.WindowCloseButtonHint)

        self.ui.btnGuncelle.clicked.connect(self.kaydet)
        self.mevcutFiyatlariGoster()

    def mevcutFiyatlariGoster(self):
        fiyatlar = fiyatlariYukle()
        self.ui.kizartma.setText(str(fiyatlar.get("Kızartma", 0)))
        self.ui.ogle.setText(str(fiyatlar.get("Öğle Yemeği", 0)))
        self.ui.burger.setText(str(fiyatlar.get("Burger", 0)))
        self.ui.pizza.setText(str(fiyatlar.get("Pizza", 0)))
        self.ui.cBurger.setText(str(fiyatlar.get("Cheese burger", 0)))
        self.ui.icecek.setText(str(fiyatlar.get("Icecekler", 0)))

    def kaydet(self):
        yeniFiyatlar = {
            "Kızartma": float(self.ui.kizartma.text()),
            "Öğle Yemeği": float(self.ui.ogle.text()),
            "Burger": float(self.ui.burger.text()),
            "Pizza": float(self.ui.pizza.text()),
            "Cheese burger": float(self.ui.cBurger.text()),
            "Icecekler": float(self.ui.icecek.text()),
            }

        fiyatlariKaydet(yeniFiyatlar)
        self.deger.mevcutFiyatlar = yeniFiyatlar
        self.close()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    widget = anaPencere()
    widget.show()
    sys.exit(app.exec())
