print("=== KOD-ASISTAN SİSTEMİNE HOŞ GELDİNİZ ===")
kullanici_adi = input("Lütfen adınızı giriniz: ")
print(f"Merhaba {kullanici_adi}. Giriş başarılı. Lütfen yapmak istediğiniz işlemi seçiniz:\n")

# Menü Standartlarının Sunulması
print("1 - Siber Güvenlik ve Kimlik Doğrulama Testi")
print("2 - Kararlı Vücut Kitle İndeksi Hesaplayıcı")
print("3 - Sistem Sürüm Bilgisi ve Çıkış")
secim = input("\nSeçiminiz (1/2/3): ")

if secim == "1":
    print("\n[SİBER GÜVENLİK MODÜLÜ AKTİF]")
    kullanici_turu = input("Kullanıcı türünüzü giriniz (Yönetici/Misafir): ").strip()
    if kullanici_turu == "Yönetici":
        print("Tam yetki sağlandı. Tüm kaynak kodlar erişime açık.")
    elif kullanici_turu == "Misafir":
        print("Kısıtlı yetki sağlandı. Sadece okuma modundasınız.")
    else:
        print("Tanımsız Rol! Güvenlik protokolü devreye girdi.")

elif secim == "2":
    print("\n[VÜCUT KİTLE İNDEKSİ HESAPLAYICI AKTİF]")
    try:
        kilo = float(input("Kilonuzu giriniz (kg): "))
        boy = float(input("Boyunuzu giriniz (Örn: 1.75): "))
        if boy <= 0 or kilo <= 0:
            print("Hatalı değer! Boy ve kilo sıfırdan büyük olmalıdır.")
        else:
            vki = kilo / (boy ** 2)
            print(f"VKİ değeriniz: {vki:.2f}")
    except ValueError:
        print("Geçersiz giriş! Lütfen sayısal bir değer giriniz.")

elif secim == "3":
    print("\nKod-Asistan v0.3 - Güvenli çıkış yapıldı.")

else:
    print("\nHatalı menü seçimi! Lütfen 1, 2 veya 3 giriniz. Program güvenli şekilde sonlandırıldı.")