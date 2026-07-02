gorevler = []

while True:
    print("\nGörev Listesi Uygulaması")
    print("1. Görev Ekle")
    print("2. Görevleri Listele")
    print("3. Görev Sil")
    print("4. Görev Durumu Güncelle")
    print("5. Çıkış")
    secim = input("Seçiminizi yapın (1-5): ").strip()
    if secim == "1":
        gorev_adi = input("Görev adını girin: ").strip()
        if gorev_adi.strip() == "":
            print("Görev adı boş olamaz. Lütfen geçerli bir görev adı girin.")
        else:
            gorevler.append({"ad": gorev_adi, "durum": "Tamamlanmadı"})
            print(f"'{gorev_adi}' görevi eklendi.")
    elif secim == "2":
        if not gorevler:
            print("Görev listesi boş.")
        else:
            print("\nGörev Listesi:")
            for i, gorev in enumerate(gorevler, start=1):
                print(f"{i}. {gorev['ad']} - Durum: {gorev['durum']}")
    elif secim == "3":
        if not gorevler:
            print("Görev listesi boş. Silinecek görev yok.")
        else:
            print("\nGörev Listesi:")
            for i, gorev in enumerate(gorevler, start=1):
                print(f"{i}. {gorev['ad']} - Durum: {gorev['durum']}")
            try:
                silinecek_index = int(input("Silmek istediğiniz görevin numarasını girin: ").strip())
                if 1 <= silinecek_index <= len(gorevler):
                    silinen_gorev = gorevler.pop(silinecek_index - 1)
                    print(f"'{silinen_gorev['ad']}' görevi silindi.")
                else:
                    print("Geçersiz görev numarası.")
            except ValueError:
                print("Lütfen geçerli bir sayı girin.")
    elif secim == "4":
        if not gorevler:
            print("Görev listesi boş. Güncellenecek görev yok.")
        else:
            print("\nGörev Listesi:")
            for i, gorev in enumerate(gorevler, start=1):
                print(f"{i}. {gorev['ad']} - Durum: {gorev['durum']}")
            try:
                guncellenecek_index = int(input("Durumunu güncellemek istediğiniz görevin numarasını girin: ").strip())
                if 1 <= guncellenecek_index <= len(gorevler):
                    yeni_durum = input("Yeni durumu girin (Tamamlandı/Tamamlanmadı): ").strip().lower()
                    if yeni_durum in ["tamamlandı", "tamamlanmadı"]:
                        gorevler[guncellenecek_index - 1]["durum"] = yeni_durum
                        print(f"'{gorevler[guncellenecek_index - 1]['ad']}' görevinin durumu '{yeni_durum}' olarak güncellendi.")
                    else:
                        print("Geçersiz durum. Lütfen 'Tamamlandı' veya 'Tamamlanmadı' girin.")
                else:
                    print("Geçersiz görev numarası.")
            except ValueError:
                print("Lütfen geçerli bir sayı girin.")
    elif secim == "5":
        print("Uygulamadan çıkılıyor...")
        break
    else:
        print("Geçersiz seçim. Lütfen 1-5 arasında bir sayı girin.")