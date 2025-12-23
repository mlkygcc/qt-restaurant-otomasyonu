# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.9.3
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QGridLayout, QHBoxLayout, QLabel,
    QLineEdit, QPushButton, QSizePolicy, QVBoxLayout,
    QWidget)

class Ui_anaPencere(object):
    def setupUi(self, anaPencere):
        if not anaPencere.objectName():
            anaPencere.setObjectName(u"anaPencere")
        anaPencere.resize(1304, 634)
        self.label = QLabel(anaPencere)
        self.label.setObjectName(u"label")
        self.label.setGeometry(QRect(440, 0, 471, 81))
        font = QFont()
        font.setPointSize(20)
        font.setBold(True)
        self.label.setFont(font)
        self.tarih = QLabel(anaPencere)
        self.tarih.setObjectName(u"tarih")
        self.tarih.setGeometry(QRect(510, 70, 331, 20))
        font1 = QFont()
        font1.setPointSize(14)
        self.tarih.setFont(font1)
        self.verticalLayoutWidget = QWidget(anaPencere)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(180, 240, 231, 201))
        self.verticalLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.siparisNo = QLineEdit(self.verticalLayoutWidget)
        self.siparisNo.setObjectName(u"siparisNo")
        self.siparisNo.setEnabled(False)
        self.siparisNo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.siparisNo)

        self.kizartma = QLineEdit(self.verticalLayoutWidget)
        self.kizartma.setObjectName(u"kizartma")
        self.kizartma.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.kizartma)

        self.ogle = QLineEdit(self.verticalLayoutWidget)
        self.ogle.setObjectName(u"ogle")
        self.ogle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.ogle)

        self.burger = QLineEdit(self.verticalLayoutWidget)
        self.burger.setObjectName(u"burger")
        self.burger.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.burger)

        self.pizza = QLineEdit(self.verticalLayoutWidget)
        self.pizza.setObjectName(u"pizza")
        self.pizza.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.pizza)

        self.cBurger = QLineEdit(self.verticalLayoutWidget)
        self.cBurger.setObjectName(u"cBurger")
        self.cBurger.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.cBurger)

        self.icecek = QLineEdit(self.verticalLayoutWidget)
        self.icecek.setObjectName(u"icecek")
        self.icecek.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.icecek)

        self.verticalLayoutWidget_2 = QWidget(anaPencere)
        self.verticalLayoutWidget_2.setObjectName(u"verticalLayoutWidget_2")
        self.verticalLayoutWidget_2.setGeometry(QRect(580, 300, 231, 142))
        self.verticalLayout_2 = QVBoxLayout(self.verticalLayoutWidget_2)
        self.verticalLayout_2.setSpacing(0)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.verticalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.fiyat = QLineEdit(self.verticalLayoutWidget_2)
        self.fiyat.setObjectName(u"fiyat")
        self.fiyat.setEnabled(False)
        self.fiyat.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.fiyat)

        self.servisHizmet = QLineEdit(self.verticalLayoutWidget_2)
        self.servisHizmet.setObjectName(u"servisHizmet")
        self.servisHizmet.setEnabled(False)
        self.servisHizmet.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.servisHizmet)

        self.kdv = QLineEdit(self.verticalLayoutWidget_2)
        self.kdv.setObjectName(u"kdv")
        self.kdv.setEnabled(False)
        self.kdv.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.kdv)

        self.altToplam = QLineEdit(self.verticalLayoutWidget_2)
        self.altToplam.setObjectName(u"altToplam")
        self.altToplam.setEnabled(False)
        self.altToplam.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.altToplam)

        self.toplam = QLineEdit(self.verticalLayoutWidget_2)
        self.toplam.setObjectName(u"toplam")
        self.toplam.setEnabled(False)
        self.toplam.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_2.addWidget(self.toplam)

        self.verticalLayoutWidget_3 = QWidget(anaPencere)
        self.verticalLayoutWidget_3.setObjectName(u"verticalLayoutWidget_3")
        self.verticalLayoutWidget_3.setGeometry(QRect(20, 240, 160, 198))
        self.verticalLayout_3 = QVBoxLayout(self.verticalLayoutWidget_3)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.label_3 = QLabel(self.verticalLayoutWidget_3)
        self.label_3.setObjectName(u"label_3")
        font2 = QFont()
        font2.setPointSize(10)
        font2.setBold(True)
        self.label_3.setFont(font2)
        self.label_3.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_3.addWidget(self.label_3)

        self.label_4 = QLabel(self.verticalLayoutWidget_3)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setFont(font2)
        self.label_4.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_3.addWidget(self.label_4)

        self.label_6 = QLabel(self.verticalLayoutWidget_3)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setFont(font2)
        self.label_6.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_3.addWidget(self.label_6)

        self.label_5 = QLabel(self.verticalLayoutWidget_3)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setFont(font2)
        self.label_5.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_3.addWidget(self.label_5)

        self.label_7 = QLabel(self.verticalLayoutWidget_3)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setFont(font2)
        self.label_7.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_3.addWidget(self.label_7)

        self.label_8 = QLabel(self.verticalLayoutWidget_3)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setFont(font2)
        self.label_8.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_3.addWidget(self.label_8)

        self.label_9 = QLabel(self.verticalLayoutWidget_3)
        self.label_9.setObjectName(u"label_9")
        self.label_9.setFont(font2)
        self.label_9.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_3.addWidget(self.label_9)

        self.verticalLayoutWidget_4 = QWidget(anaPencere)
        self.verticalLayoutWidget_4.setObjectName(u"verticalLayoutWidget_4")
        self.verticalLayoutWidget_4.setGeometry(QRect(420, 300, 160, 141))
        self.verticalLayout_4 = QVBoxLayout(self.verticalLayoutWidget_4)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.label_12 = QLabel(self.verticalLayoutWidget_4)
        self.label_12.setObjectName(u"label_12")
        self.label_12.setFont(font2)
        self.label_12.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_4.addWidget(self.label_12)

        self.label_13 = QLabel(self.verticalLayoutWidget_4)
        self.label_13.setObjectName(u"label_13")
        self.label_13.setFont(font2)
        self.label_13.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_4.addWidget(self.label_13)

        self.label_14 = QLabel(self.verticalLayoutWidget_4)
        self.label_14.setObjectName(u"label_14")
        self.label_14.setFont(font2)
        self.label_14.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_4.addWidget(self.label_14)

        self.label_15 = QLabel(self.verticalLayoutWidget_4)
        self.label_15.setObjectName(u"label_15")
        self.label_15.setFont(font2)
        self.label_15.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_4.addWidget(self.label_15)

        self.label_16 = QLabel(self.verticalLayoutWidget_4)
        self.label_16.setObjectName(u"label_16")
        self.label_16.setFont(font2)
        self.label_16.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout_4.addWidget(self.label_16)

        self.horizontalLayoutWidget = QWidget(anaPencere)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(20, 470, 781, 71))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setSpacing(40)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.btnFiyatlar = QPushButton(self.horizontalLayoutWidget)
        self.btnFiyatlar.setObjectName(u"btnFiyatlar")
        self.btnFiyatlar.setMaximumSize(QSize(2000000, 2000000))
        self.btnFiyatlar.setFont(font2)

        self.horizontalLayout.addWidget(self.btnFiyatlar)

        self.btnToplam = QPushButton(self.horizontalLayoutWidget)
        self.btnToplam.setObjectName(u"btnToplam")
        self.btnToplam.setMaximumSize(QSize(2000000, 2000000))
        self.btnToplam.setFont(font2)

        self.horizontalLayout.addWidget(self.btnToplam)

        self.btnSifirla = QPushButton(self.horizontalLayoutWidget)
        self.btnSifirla.setObjectName(u"btnSifirla")
        self.btnSifirla.setMaximumSize(QSize(2000000, 2000000))
        self.btnSifirla.setFont(font2)

        self.horizontalLayout.addWidget(self.btnSifirla)

        self.btnKapat = QPushButton(self.horizontalLayoutWidget)
        self.btnKapat.setObjectName(u"btnKapat")
        self.btnKapat.setMaximumSize(QSize(2000000, 2000000))
        self.btnKapat.setFont(font2)

        self.horizontalLayout.addWidget(self.btnKapat)

        self.hesapSonuc = QLineEdit(anaPencere)
        self.hesapSonuc.setObjectName(u"hesapSonuc")
        self.hesapSonuc.setEnabled(False)
        self.hesapSonuc.setGeometry(QRect(970, 137, 301, 51))
        font3 = QFont()
        font3.setPointSize(15)
        font3.setBold(True)
        self.hesapSonuc.setFont(font3)
        self.hesapSonuc.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.gridLayoutWidget = QWidget(anaPencere)
        self.gridLayoutWidget.setObjectName(u"gridLayoutWidget")
        self.gridLayoutWidget.setGeometry(QRect(970, 190, 301, 321))
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.gridLayoutWidget.sizePolicy().hasHeightForWidth())
        self.gridLayoutWidget.setSizePolicy(sizePolicy)
        self.gridLayoutWidget.setFont(font2)
        self.gridLayout = QGridLayout(self.gridLayoutWidget)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.btnSil = QPushButton(self.gridLayoutWidget)
        self.btnSil.setObjectName(u"btnSil")
        sizePolicy.setHeightForWidth(self.btnSil.sizePolicy().hasHeightForWidth())
        self.btnSil.setSizePolicy(sizePolicy)
        font4 = QFont()
        font4.setPointSize(12)
        font4.setBold(True)
        self.btnSil.setFont(font4)

        self.gridLayout.addWidget(self.btnSil, 3, 1, 1, 1)

        self.btnKusurat = QPushButton(self.gridLayoutWidget)
        self.btnKusurat.setObjectName(u"btnKusurat")
        sizePolicy.setHeightForWidth(self.btnKusurat.sizePolicy().hasHeightForWidth())
        self.btnKusurat.setSizePolicy(sizePolicy)
        self.btnKusurat.setFont(font4)

        self.gridLayout.addWidget(self.btnKusurat, 3, 2, 1, 1)

        self.btn1 = QPushButton(self.gridLayoutWidget)
        self.btn1.setObjectName(u"btn1")
        sizePolicy.setHeightForWidth(self.btn1.sizePolicy().hasHeightForWidth())
        self.btn1.setSizePolicy(sizePolicy)
        self.btn1.setFont(font4)

        self.gridLayout.addWidget(self.btn1, 2, 0, 1, 1)

        self.btn9 = QPushButton(self.gridLayoutWidget)
        self.btn9.setObjectName(u"btn9")
        sizePolicy.setHeightForWidth(self.btn9.sizePolicy().hasHeightForWidth())
        self.btn9.setSizePolicy(sizePolicy)
        self.btn9.setFont(font4)

        self.gridLayout.addWidget(self.btn9, 0, 2, 1, 1)

        self.btn6 = QPushButton(self.gridLayoutWidget)
        self.btn6.setObjectName(u"btn6")
        sizePolicy.setHeightForWidth(self.btn6.sizePolicy().hasHeightForWidth())
        self.btn6.setSizePolicy(sizePolicy)
        self.btn6.setFont(font4)

        self.gridLayout.addWidget(self.btn6, 1, 2, 1, 1)

        self.btn3 = QPushButton(self.gridLayoutWidget)
        self.btn3.setObjectName(u"btn3")
        sizePolicy.setHeightForWidth(self.btn3.sizePolicy().hasHeightForWidth())
        self.btn3.setSizePolicy(sizePolicy)
        self.btn3.setFont(font4)

        self.gridLayout.addWidget(self.btn3, 2, 2, 1, 1)

        self.btnCarp = QPushButton(self.gridLayoutWidget)
        self.btnCarp.setObjectName(u"btnCarp")
        sizePolicy.setHeightForWidth(self.btnCarp.sizePolicy().hasHeightForWidth())
        self.btnCarp.setSizePolicy(sizePolicy)
        self.btnCarp.setFont(font4)

        self.gridLayout.addWidget(self.btnCarp, 2, 3, 1, 1)

        self.btnBol = QPushButton(self.gridLayoutWidget)
        self.btnBol.setObjectName(u"btnBol")
        sizePolicy.setHeightForWidth(self.btnBol.sizePolicy().hasHeightForWidth())
        self.btnBol.setSizePolicy(sizePolicy)
        self.btnBol.setFont(font4)

        self.gridLayout.addWidget(self.btnBol, 3, 3, 1, 1)

        self.btn7 = QPushButton(self.gridLayoutWidget)
        self.btn7.setObjectName(u"btn7")
        sizePolicy.setHeightForWidth(self.btn7.sizePolicy().hasHeightForWidth())
        self.btn7.setSizePolicy(sizePolicy)
        self.btn7.setFont(font4)

        self.gridLayout.addWidget(self.btn7, 0, 0, 1, 1)

        self.btnCikar = QPushButton(self.gridLayoutWidget)
        self.btnCikar.setObjectName(u"btnCikar")
        sizePolicy.setHeightForWidth(self.btnCikar.sizePolicy().hasHeightForWidth())
        self.btnCikar.setSizePolicy(sizePolicy)
        self.btnCikar.setFont(font4)

        self.gridLayout.addWidget(self.btnCikar, 1, 3, 1, 1)

        self.btn8 = QPushButton(self.gridLayoutWidget)
        self.btn8.setObjectName(u"btn8")
        sizePolicy.setHeightForWidth(self.btn8.sizePolicy().hasHeightForWidth())
        self.btn8.setSizePolicy(sizePolicy)
        self.btn8.setFont(font4)

        self.gridLayout.addWidget(self.btn8, 0, 1, 1, 1)

        self.btn4 = QPushButton(self.gridLayoutWidget)
        self.btn4.setObjectName(u"btn4")
        sizePolicy.setHeightForWidth(self.btn4.sizePolicy().hasHeightForWidth())
        self.btn4.setSizePolicy(sizePolicy)
        self.btn4.setFont(font4)

        self.gridLayout.addWidget(self.btn4, 1, 0, 1, 1)

        self.btn2 = QPushButton(self.gridLayoutWidget)
        self.btn2.setObjectName(u"btn2")
        sizePolicy.setHeightForWidth(self.btn2.sizePolicy().hasHeightForWidth())
        self.btn2.setSizePolicy(sizePolicy)
        self.btn2.setFont(font4)

        self.gridLayout.addWidget(self.btn2, 2, 1, 1, 1)

        self.btn0 = QPushButton(self.gridLayoutWidget)
        self.btn0.setObjectName(u"btn0")
        sizePolicy.setHeightForWidth(self.btn0.sizePolicy().hasHeightForWidth())
        self.btn0.setSizePolicy(sizePolicy)
        self.btn0.setFont(font4)

        self.gridLayout.addWidget(self.btn0, 3, 0, 1, 1)

        self.btnTopla = QPushButton(self.gridLayoutWidget)
        self.btnTopla.setObjectName(u"btnTopla")
        sizePolicy.setHeightForWidth(self.btnTopla.sizePolicy().hasHeightForWidth())
        self.btnTopla.setSizePolicy(sizePolicy)
        self.btnTopla.setFont(font4)

        self.gridLayout.addWidget(self.btnTopla, 0, 3, 1, 1)

        self.btn5 = QPushButton(self.gridLayoutWidget)
        self.btn5.setObjectName(u"btn5")
        sizePolicy.setHeightForWidth(self.btn5.sizePolicy().hasHeightForWidth())
        self.btn5.setSizePolicy(sizePolicy)
        self.btn5.setFont(font4)

        self.gridLayout.addWidget(self.btn5, 1, 1, 1, 1)

        self.btnHesapla = QPushButton(anaPencere)
        self.btnHesapla.setObjectName(u"btnHesapla")
        self.btnHesapla.setGeometry(QRect(970, 510, 301, 61))
        font5 = QFont()
        font5.setPointSize(15)
        self.btnHesapla.setFont(font5)

        self.retranslateUi(anaPencere)

        QMetaObject.connectSlotsByName(anaPencere)
    # setupUi

    def retranslateUi(self, anaPencere):
        anaPencere.setWindowTitle(QCoreApplication.translate("anaPencere", u"Restaurant Y\u00f6netim Sistemi", None))
        self.label.setText(QCoreApplication.translate("anaPencere", u"Restaurant Y\u00f6netim Sistemi", None))
        self.tarih.setText("")
        self.label_3.setText(QCoreApplication.translate("anaPencere", u"Sipari\u015f No.", None))
        self.label_4.setText(QCoreApplication.translate("anaPencere", u"K\u0131zartma", None))
        self.label_6.setText(QCoreApplication.translate("anaPencere", u"\u00d6\u011fle Yeme\u011fi", None))
        self.label_5.setText(QCoreApplication.translate("anaPencere", u"Burger", None))
        self.label_7.setText(QCoreApplication.translate("anaPencere", u"Pizza", None))
        self.label_8.setText(QCoreApplication.translate("anaPencere", u"Cheese Burger", None))
        self.label_9.setText(QCoreApplication.translate("anaPencere", u"\u0130\u00e7ecekler", None))
        self.label_12.setText(QCoreApplication.translate("anaPencere", u"Fiyat", None))
        self.label_13.setText(QCoreApplication.translate("anaPencere", u"Servis Hizmeti", None))
        self.label_14.setText(QCoreApplication.translate("anaPencere", u"%18 KDV", None))
        self.label_15.setText(QCoreApplication.translate("anaPencere", u"Alt Toplam", None))
        self.label_16.setText(QCoreApplication.translate("anaPencere", u"Toplam", None))
        self.btnFiyatlar.setText(QCoreApplication.translate("anaPencere", u"F\u0130YATLAR", None))
        self.btnToplam.setText(QCoreApplication.translate("anaPencere", u"Toplam", None))
        self.btnSifirla.setText(QCoreApplication.translate("anaPencere", u"S\u0131f\u0131rlama", None))
        self.btnKapat.setText(QCoreApplication.translate("anaPencere", u"\u00c7\u0131k\u0131\u015f", None))
        self.btnSil.setText(QCoreApplication.translate("anaPencere", u"c", None))
        self.btnKusurat.setText(QCoreApplication.translate("anaPencere", u".", None))
        self.btn1.setText(QCoreApplication.translate("anaPencere", u"1", None))
        self.btn9.setText(QCoreApplication.translate("anaPencere", u"9", None))
        self.btn6.setText(QCoreApplication.translate("anaPencere", u"6", None))
        self.btn3.setText(QCoreApplication.translate("anaPencere", u"3", None))
        self.btnCarp.setText(QCoreApplication.translate("anaPencere", u"*", None))
        self.btnBol.setText(QCoreApplication.translate("anaPencere", u"/", None))
        self.btn7.setText(QCoreApplication.translate("anaPencere", u"7", None))
        self.btnCikar.setText(QCoreApplication.translate("anaPencere", u"-", None))
        self.btn8.setText(QCoreApplication.translate("anaPencere", u"8", None))
        self.btn4.setText(QCoreApplication.translate("anaPencere", u"4", None))
        self.btn2.setText(QCoreApplication.translate("anaPencere", u"2", None))
        self.btn0.setText(QCoreApplication.translate("anaPencere", u"0", None))
        self.btnTopla.setText(QCoreApplication.translate("anaPencere", u"+", None))
        self.btn5.setText(QCoreApplication.translate("anaPencere", u"5", None))
        self.btnHesapla.setText(QCoreApplication.translate("anaPencere", u"=", None))
    # retranslateUi

