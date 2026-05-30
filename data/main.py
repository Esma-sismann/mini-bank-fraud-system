from file_manager import FileManager
from bank import Bank

def main():
    file_manager = FileManager()
    bank = Bank(file_manager)

    while True:
        print("\n" + "="*35)
        print(" 🏦 MİNİ BANKA & FRAUD SİSTEMİ 🏦")
        print("="*35)
        
        if not bank.current_user:
            print("1. Kayıt Ol")
            print("2. Giriş Yap")
            print("3. Çıkış (Sistemden Ayrıl)")
            secim = input("Seçiminiz: ")

            if secim == "1":
                name = input("Adınız Soyadınız: ")
                pwd = input("Şifreniz: ")
                bank.register_user(name, pwd)
            elif secim == "2":
                uid = input("Kullanıcı ID (Örn: USR123): ")
                pwd = input("Şifre: ")
                bank.login(uid, pwd)
            elif secim == "3":
                print("Sistem kapatılıyor. İyi günler!")
                break
            else:
                print("❌ Geçersiz seçim!")
        else:
            print(f"👤 Aktif Kullanıcı: {bank.current_user.name} ({bank.current_user.user_id})")
            print("-" * 35)
            print("1. Hesap Bilgilerimi Gör")
            print("2. Yeni Banka Hesabı Aç")
            print("3. Para Yatır")
            print("4. Para Çek")
            print("5. Para Transferi Yap")
            print("6. Hesap İşlem Geçmişi Sorgula")
            print("7. Oturumu Kapat")
            secim = input("Seçiminiz: ")

            if secim == "1":
                bank.show_account_info()
            elif secim == "2":
                bank.create_account()
            elif secim == "3":
                bank.show_account_info()
                acc_id = input("Para yatırılacak Hesap No: ")
                try:
                    amount = float(input("Yatırılacak Miktar (TL): "))
                    bank.deposit_money(acc_id, amount)
                except ValueError:
                    print("❌ Lütfen geçerli bir sayısal değer girin.")
            elif secim == "4":
                bank.show_account_info()
                acc_id = input("Para çekilecek Hesap No: ")
                try:
                    amount = float(input("Çekilecek Miktar (TL): "))
                    bank.withdraw_money(acc_id, amount)
                except ValueError:
                    print("❌ Lütfen geçerli bir sayısal değer girin.")
            elif secim == "5":
                bank.show_account_info()
                src_id = input("Hangi Hesabınızdan Göndereceksiniz? (Hesap No): ")
                target_id = input("Alıcı Hesap No: ")
                try:
                    amount = float(input("Transfer Miktarı (TL): "))
                    bank.transfer_money(src_id, target_id, amount)
                except ValueError:
                    print("❌ Lütfen geçerli bir sayısal değer girin.")
            elif secim == "6":
                bank.show_account_info()
                acc_id = input("Geçmişini görmek istediğiniz Hesap No: ")
                bank.show_transaction_history(acc_id)
            elif secim == "7":
                bank.logout()
            else:
                print("❌ Geçersiz seçim!")

if __name__ == "__main__":
    main()