# cryptography kütüphanesinden Fernet sınıfını içe aktarıyoruz.
# Fernet, simetrik şifreleme (AES tabanlı) yapmamızı sağlar.
from cryptography.fernet import Fernet

# Dosya ve klasör işlemleri yapabilmek için os modülünü içe aktarıyoruz.
import os


# Anahtar üretme ve alma mekanizması
def anahtar_mekanizmasi():
    # Şifreleme anahtarının saklanacağı dosyanın adı
    kilit_dosyasi = "ozel_erisim.key"

    # Eğer anahtar dosyası yoksa yeni bir anahtar üret
    if not os.path.exists(kilit_dosyasi):
        anahtar = Fernet.generate_key()  # Güçlü bir rastgele anahtar üretir
        with open(kilit_dosyasi, "wb") as k:  # Dosyayı binary yazma modunda aç
            k.write(anahtar)  # Anahtarı dosyaya kaydet
    
    # Anahtar dosyasını binary okuma modunda aç
    with open(kilit_dosyasi, "rb") as k:
        return k.read()  # Anahtarı geri döndür


# Dosyayı şifreleyen fonksiyon
def veriyi_kilitle_bakircay(dosya_yolu):
    anahtar = anahtar_mekanizmasi()  # Anahtarı al
    fernet_araci = Fernet(anahtar)  # Fernet nesnesi oluştur
    
    # Seçilen dosyayı binary modda oku
    with open(dosya_yolu, "rb") as f:
        orijinal_veri = f.read()
    
    # Dosya verisini şifrele
    sifrelenmis_sonuc = fernet_araci.encrypt(orijinal_veri)
    
    # Yeni dosya adı oluştur (uzantı ekleyerek)
    yeni_isim = dosya_yolu + ".bakircay_kilit"
    
    # Şifrelenmiş veriyi yeni dosyaya yaz
    with open(yeni_isim, "wb") as f:
        f.write(sifrelenmis_sonuc)


# Dosya şifresini çözen fonksiyon
def veriyi_coz_bakircay(dosya_yolu):
    anahtar = anahtar_mekanizmasi()  # Aynı anahtarı al
    fernet_araci = Fernet(anahtar)  # Fernet nesnesi oluştur
    
    # Şifreli dosyayı oku
    with open(dosya_yolu, "rb") as f:
        sifreli_veri = f.read()
    
    # Şifreyi çöz
    cozulmus_veri = fernet_araci.decrypt(sifreli_veri)
    
    # Dosyanın bulunduğu klasörü al
    klasor = os.path.dirname(dosya_yolu)

    # Dosya adından .bakircay_kilit uzantısını kaldır
    temiz_isim = os.path.basename(dosya_yolu).replace(".bakircay_kilit", "")

    # Yeni dosya yolu oluştur (KURTARILAN_ prefixi ekleyerek)
    tam_yol = os.path.join(klasor, "KURTARILAN_" + temiz_isim)
    
    # Çözülmüş veriyi yeni dosyaya yaz
    with open(tam_yol, "wb") as f:
        f.write(cozulmus_veri)