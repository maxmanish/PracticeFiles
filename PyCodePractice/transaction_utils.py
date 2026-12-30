def validate_transaction(amount, transaction_type):
    if amount<=0:
        raise ValueError("Amount must be greater than zero")
    if transaction_type not in ("DEPOSIT","WITHDRAWAL","TRANSFER"):
        raise ValueError("Not allowed transaction type")
    return True

def calculate_transaction_fee(amount, transaction_type):
    if transaction_type == "DEPOSIT":
        transaction_fee = 0
    elif transaction_type == "WITHDRAWAL":
        transaction_fee = amount*(1/100)
    elif transaction_type == "TRANSFER":
        transaction_fee = amount*(2/100)
    return transaction_fee

def calculate_final_amount(amount, fee):
    final_amount = amount+fee
    return final_amount
