import random
from models import User, Account, Transaction
from fraud import FraudDetector

class Bank:
    def __init__(self, file_manager):
        self.file_manager = file_manager
        self.users = self.file_manager.load_users()
        self.accounts = self.file_manager.load_accounts()
        self.transactions = self.file_manager.load_transactions()
        self.fraud_detector = FraudDetector(self.file_manager)
        self.current_user = None

    def generate_id(self, prefix, existing_keys):
        while True:
            new_id = f"{prefix}{random.randint(100, 999)}"
            if new_id not in existing_keys:
                return new_id

    def register_user(self, name, password):
        user_id = self.generate_id("USR", self.users.keys())
        new_user = User(user_id, name, password)
        self.users[user_id] = new_user
        self.file_manager.save_users(self.users)
        print(f"✔️ Kullanıcı başarıyla kaydoldu! ID'niz: {user_id}")
        return user_id

    def login(self, user_id, password):
        if user_id not in self.users:
            print("❌ Kullanıcı bulunamadı!")
            return False
        
        user = self.users[user_id]
        
        if user.is_locked():
            print("❌ Bu hesap hatalı giriş denemelerinden dolayı KİLİTLENMİŞTİR!")
            return False

        if user.check_password(password):
            self.current_user = user
            self.file_manager.save_users(self.users)
            print(f"👋 Giriş başarılı! Hoş geldiniz, {user.name}.")
            return True
        else:
            self.file_manager.save_users(self.users)
            if user.is_locked():
                print("❌ 3 Kez hatalı giriş yaptınız! Hesabınız bloke edildi.")
            else:
                print(f"❌ Hatalı şifre! Kalan deneme hakkı: {3 - user.failed_login_count}")
            return False

    def logout(self):
        self.current_user = None
        print("🚪 Güvenli çıkış yapıldı.")

    def create_account(self):
        if not self.current_user:
            print("❌ Önce giriş yapmalısınız.")
            return
        account_id = self.generate_id("ACC", self.accounts.keys())
        new_account = Account(account_id, self.current_user.user_id)
        self.accounts[account_id] = new_account
        self.file_manager.save_accounts(self.accounts)
        print(f"✔️ Yeni banka hesabınız açıldı! Hesap No: {account_id}")

    def get_user_accounts(self):
        if not self.current_user:
            return []
        return [acc for acc in self.accounts.values() if acc.user_id == self.current_user.user_id]

    def deposit_money(self, account_id, amount):
        if account_id not in self.accounts:
            print("❌ Hesap bulunamadı!")
            return
        account = self.accounts[account_id]
        if account.deposit(amount):
            tx_id = self.generate_id("TX", [t.transaction_id for t in self.transactions])
            tx = Transaction(tx_id, account_id, "DEPOSIT", amount)
            
            self.transactions.append(tx)
            self.file_manager.append_transaction(tx)
            self.file_manager.save_accounts(self.accounts)
            print(f"✔️ {amount} TL hesaba başarıyla yatırıldı.")
            self.fraud_detector.analyze(tx, account, self.transactions)

    def withdraw_money(self, account_id, amount):
        if account_id not in self.accounts:
            print("❌ Hesap bulunamadı!")
            return
        account = self.accounts[account_id]
        if account.withdraw(amount):
            tx_id = self.generate_id("TX", [t.transaction_id for t in self.transactions])
            tx = Transaction(tx_id, account_id, "WITHDRAW", amount)
            
            self.transactions.append(tx)
            self.file_manager.append_transaction(tx)
            self.file_manager.save_accounts(self.accounts)
            print(f"✔️ {amount} TL hesaptan çekildi.")
            self.fraud_detector.analyze(tx, account, self.transactions)

    def transfer_money(self, source_account_id, target_account_id, amount):
        if source_account_id not in self.accounts or target_account_id not in self.accounts:
            print("❌ Gönderen veya alıcı hesap bulunamadı!")
            return
        
        source_acc = self.accounts[source_account_id]
        target_acc = self.accounts[target_account_id]
        
        if source_acc.transfer(target_acc, amount):
            tx_id = self.generate_id("TX", [t.transaction_id for t in self.transactions])
            tx = Transaction(tx_id, source_account_id, "TRANSFER", amount, target_account_id)
            
            self.transactions.append(tx)
            self.file_manager.append_transaction(tx)
            self.file_manager.save_accounts(self.accounts)
            print(f"✔️ {amount} TL, {target_account_id} hesabına transfer edildi.")
            # Sahtekarlık Analizi tetiklenir
            self.fraud_detector.analyze(tx, source_acc, self.transactions)

    def show_account_info(self):
        accs = self.get_user_accounts()
        if not accs:
            print("ℹ️ Tanımlı banka hesabınız bulunmamaktadır.")
            return
        print("\n=== HESAPLARINIZ ===")
        for acc in accs:
            status = "🔴 BLOKELİ" if acc.is_blocked else "🟢 AKTİF"
            print(f"Hesap No: {acc.account_id} | Bakiye: {acc.balance} TL | Durum: {status}")

    def show_transaction_history(self, account_id):
        history = [t for t in self.transactions if t.account_id == account_id or t.target_account_id == account_id]
        if not history:
            print("ℹ️ Bu hesaba ait işlem geçmişi temiz.")
            return
        print(f"\n=== {account_id} İŞLEM GEÇMİŞİ ===")
        for tx in history:
            print(tx.to_log_format())