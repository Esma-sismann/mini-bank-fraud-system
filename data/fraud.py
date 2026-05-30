class FraudDetector:
    def __init__(self, file_manager):
        self.file_manager = file_manager

    def analyze(self, transaction, account, all_transactions):
        # Kural 1: Çok Yüksek Transfer (> 50.000 TL)
        if transaction.transaction_type == "TRANSFER" and transaction.amount > 50000:
            msg = f"Hesap: {account.account_id} - 50.000 TL üzeri yüksek transfer! Miktar: {transaction.amount} TL -> Alıcı: {transaction.target_account_id}"
            self.file_manager.log_suspicious_activity(msg)
            print(f"\n⚠️ Fraud Uyarısı: {msg}")

        # Kural 2: Bakiyenin %80'inden Fazlasını Gönderme
        # (İşlem gerçekleştikten sonraki bakiye üzerinden orantılarsak; eski bakiye = güncel bakiye + gönderilen miktar)
        if transaction.transaction_type == "TRANSFER":
            previous_balance = account.balance + transaction.amount
            if previous_balance > 0 and transaction.amount >= (previous_balance * 0.8):
                msg = f"Hesap: {account.account_id} - Bakiyesinin %80'inden fazlasını transfer etti! Gönderilen: {transaction.amount} TL, Önceki Bakiye: {previous_balance} TL"
                self.file_manager.log_suspicious_activity(msg)
                print(f"\n⚠️ Fraud Uyarısı: {msg}")

        # Kural 3: Art Arda Aynı Hesaba Transfer (Son 3 işlem aynı hesaba mı?)
        if transaction.transaction_type == "TRANSFER":
            # Bu hesaba ait eski transferleri kronolojik filtrele
            user_transfers = [t for t in all_transactions if t.account_id == account.account_id and t.transaction_type == "TRANSFER"]
            # Mevcut işlemi de listeye dahil edilmiş gibi düşünerek kontrol edelim
            if len(user_transfers) >= 2: # Listede en az 2 eski + 1 yeni = 3 işlem olmalı
                last_targets = [t.target_account_id for t in user_transfers[-2:]]
                last_targets.append(transaction.target_account_id)
                
                if len(set(last_targets)) == 1: # Set uzunluğu 1 ise hepsi aynı hedeftir
                    msg = f"Hesap: {account.account_id} - Üst üste 3 kez aynı hesaba ({transaction.target_account_id}) transfer gerçekleştirdi!"
                    self.file_manager.log_suspicious_activity(msg)
                    print(f"\n⚠️ Fraud Uyarısı: {msg}")