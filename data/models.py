import datetime

class User:
    def __init__(self, user_id, name, password, failed_login_count=0):
        self.user_id = user_id
        self.name = name
        self.password = password
        self.failed_login_count = int(failed_login_count)

    def check_password(self, password):
        if self.password == password:
            self.failed_login_count = 0
            return True
        else:
            self.failed_login_count += 1
            return False

    def is_locked(self):
        return self.failed_login_count >= 3


class Account:
    def __init__(self, account_id, user_id, balance=0.0, is_blocked=False):
        self.account_id = account_id
        self.user_id = user_id
        self.balance = float(balance)
        self.is_blocked = str(is_blocked).lower() in ['true', '1']

    def deposit(self, amount):
        if self.is_blocked:
            print("❌ Bu hesap bloke durumdadır. İşlem yapılamaz!")
            return False
        if amount <= 0:
            print("❌ Yatırılacak miktar 0'dan büyük olmalıdır.")
            return False
        self.balance += amount
        return True

    def withdraw(self, amount):
        if self.is_blocked:
            print("❌ Bu hesap bloke durumdadır. İşlem yapılamaz!")
            return False
        if amount <= 0:
            print("❌ Çekilecek miktar 0'dan büyük olmalıdır.")
            return False
        if self.balance < amount:
            print("❌ Yetersiz bakiye!")
            return False
        self.balance -= amount
        return True

    def transfer(self, target_account, amount):
        if self.is_blocked:
            print("❌ Hesabınız bloke durumdadır. Transfer yapılamaz!")
            return False
        if target_account.is_blocked:
            print("❌ Alıcı hesap bloke durumdadır. Transfer yapılamaz!")
            return False
        if amount <= 0:
            print("❌ Transfer miktarı 0'dan büyük olmalıdır.")
            return False
        if self.balance < amount:
            print("❌ Yetersiz bakiye!")
            return False
        
        self.balance -= amount
        target_account.balance += amount
        return True


class Transaction:
    def __init__(self, transaction_id, account_id, transaction_type, amount, target_account_id="None", date_str=None):
        self.transaction_id = transaction_id
        self.account_id = account_id
        self.transaction_type = transaction_type  # DEPOSIT, WITHDRAW, TRANSFER
        self.amount = float(amount)
        self.target_account_id = target_account_id
        self.date = date_str if date_str else datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_log_format(self):
        # Örnek format: TX001 | ACC001 | TRANSFER | 5000 | ACC002 | 2026-05-17
        return f"{self.transaction_id} | {self.account_id} | {self.transaction_type} | {self.amount} | {self.target_account_id} | {self.date}"