import os
from models import User, Account, Transaction

class FileManager:
    def __init__(self, data_dir="data"):
        self.data_dir = data_dir
        self.users_file = os.path.join(data_dir, "users.txt")
        self.accounts_file = os.path.join(data_dir, "accounts.txt")
        self.transactions_file = os.path.join(data_dir, "transactions.txt")
        self.suspicious_file = os.path.join(data_dir, "suspicious_logs.txt")
        self._ensure_files_exist()

    def _ensure_files_exist(self):
        if not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
        for file_path in [self.users_file, self.accounts_file, self.transactions_file, self.suspicious_file]:
            if not os.path.exists(file_path):
                with open(file_path, "w", encoding="utf-8") as f:
                    pass

    def load_users(self):
        users = {}
        with open(self.users_file, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    uid, name, pwd, failed_count = line.strip().split(" | ")
                    users[uid] = User(uid, name, pwd, int(failed_count))
        return users

    def save_users(self, users):
        with open(self.users_file, "w", encoding="utf-8") as f:
            for u in users.values():
                f.write(f"{u.user_id} | {u.name} | {u.password} | {u.failed_login_count}\n")

    def load_accounts(self):
        accounts = {}
        with open(self.accounts_file, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    acc_id, uid, balance, is_blocked = line.strip().split(" | ")
                    accounts[acc_id] = Account(acc_id, uid, float(balance), is_blocked)
        return accounts

    def save_accounts(self, accounts):
        with open(self.accounts_file, "w", encoding="utf-8") as f:
            for a in accounts.values():
                f.write(f"{a.account_id} | {a.user_id} | {a.balance} | {a.is_blocked}\n")

    def load_transactions(self):
        transactions = []
        with open(self.transactions_file, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    tx_id, acc_id, tx_type, amount, target_id, date_str = line.strip().split(" | ")
                    transactions.append(Transaction(tx_id, acc_id, tx_type, float(amount), target_id, date_str))
        return transactions

    def append_transaction(self, tx):
        with open(self.transactions_file, "a", encoding="utf-8") as f:
            f.write(tx.to_log_format() + "\n")

    def log_suspicious_activity(self, message):
        with open(self.suspicious_file, "a", encoding="utf-8") as f:
            f.write(f"⚠️ [ŞÜPHELİ İŞLEM] - {message}\n")