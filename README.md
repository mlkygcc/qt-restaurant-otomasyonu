# Qt Restaurant Otomasyonu

Python ve PySide6 arayüz kütüphanesi kullanılarak geliştirilmiş, restoranlar için pratik bir sipariş ve hesap takip sistemidir. Bu uygulama, masaüstü ortamında hızlı sipariş girişi, otomatik vergi/servis hesaplaması ve fiş oluşturma işlemlerini gerçekleştirir.

## Özellikler

Bu otomasyon sistemi aşağıdaki temel işlevleri sunar:

* **Sipariş Yönetimi:**
    * Menüdeki ürünlerin (Burger, Pizza, İçecek vb.) adetlerini girerek sepet oluşturma.
    * Her sipariş için benzersiz **Sipariş Numarası** üretme.
* **Otomatik Hesaplama:**
    * Ara Toplam hesabı.
    * **%10 Servis Bedeli** ekleme.
    * **%18 KDV** hesaplama.
    * Genel Toplamı anlık görüntüleme.
* **Entegre Hesap Makinesi:**
    * Uygulama içerisindeki tuş takımı ile harici hesaplamalar yapabilme.
* **Fiyat Yönetimi:**
    * Menü fiyatlarını uygulama üzerinden güncelleyebilme.
    * Güncel fiyatlar `fiyat.inf` dosyasında saklanır ve program yeniden açıldığında hatırlanır.
* **Raporlama ve Fiş:**
    * Tamamlanan siparişlerin detayları (Tarih, Sipariş No, Ürünler ve Tutar) `satis.txt` dosyasına otomatik olarak kaydedilir.

## 🛠️ Kullanılan Teknolojiler

* **Dil:** Python 3.13.2
* **Arayüz:** PySide6 (Qt Designer ile tasarlanmış UI)
* **Veri Kayıt:** Dosya Tabanlı Kayıt Sistemi (`.txt` ve `.inf` dosyaları)
* **Modüller:** `datetime`, `sys`, `random`

## Kurulum ve Çalıştırma

Projeyi bilgisayarınızda çalıştırmak için aşağıdaki adımları izleyin:

1.  **Projeyi İndirin:**
    ```bash
    git clone https://github.com/mlkygcc/qt-restaurant-otomasyonu.git
    cd restaurant-otomasyonu
    ```

2.  **Gerekli Kütüphaneleri Yükleyin:**
    ```bash
    pip install -r requirements.txt
    ```
    
3.  **Uygulamayı Başlatın:**
    ```bash
    python anapencere.py
    ```

##   Dosya Yapısı

* `anapencere.py`: Uygulamanın ana kod dosyası.
* `ui_form.py`: Ana ekranın arayüz kodları.
* `ui_form2.py`: Fiyat güncelleme ekranının arayüz kodları.
* `fiyat.inf`: Ürün fiyatlarının saklandığı ayar dosyası.
* `satis.txt`: Geçmiş siparişlerin kaydedildiği fiş dosyası.


**Geliştirici:** Meleksu YAĞCI
