#27##################################################################################################################################
import logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s - %(message)s"
)

def process_atm_transactions(transactions, initial_balance):
    remaining_balance = initial_balance
    logging.info("ATM processing starts")
    transaction_results = []

    for txn in transactions:
        txn_id = txn["txn_id"]
        amount = txn["amount"]
        try:
            if amount is None:
                logging.warning("Missing transaction amount (None)")
                status = "SKIPPED"
                transaction_results.append({"txn_id":txn_id,"amount":amount,"status":status,"remaining_balance":remaining_balance,"error_message":None})
                continue
            
            elif amount <= 0:
                logging.error("Invalid withdrawal amount: %s",amount)
                raise ValueError("Negative or zero withdrawal amounts not accepted")
            
            elif amount < 100 or amount > 10000:
                logging.error("Invalid withdrawal amount: %s",amount)
                raise ValueError("Amounts below ₹100 or exceeding ₹10000 not accepted")
            
            elif amount > remaining_balance:
                logging.error("Insufficient balance: %s",remaining_balance)
                raise ValueError("Insufficient account balance")
            
            elif amount <= remaining_balance:
                remaining_balance = remaining_balance-amount
                logging.info("Successful withdrawal: %s",amount)
                if remaining_balance==0:
                    logging.warning("Account balance exhausted. ATM processing stopped")
                    transaction_results.append({"txn_id":txn_id,"amount":amount,"status":"SUCCESS","remaining_balance":remaining_balance,"error_message":None})
                    break
        except ValueError as e:
            error_message = str(e)
            logging.error("Transaction failed: %s", e)
            status = "ERROR"
        else:
            status = "SUCCESS"
            error_message = None

        transaction_results.append({"txn_id":txn_id,"amount":amount,"status":status,"remaining_balance":remaining_balance,"error_message":error_message})
    
    logging.info("ATM processing completes")

    successful_transaction_ids = [x["txn_id"] for x in transaction_results if x["status"] == "SUCCESS"]
    error_transaction_ids = [x["txn_id"] for x in transaction_results if x["status"] == "ERROR"]
    skipped_transaction_ids = [x["txn_id"] for x in transaction_results if x["status"] == "SKIPPED"]

    return transaction_results, remaining_balance


transactions = [
    {"txn_id": 101, "amount": 3000},
    {"txn_id": 102, "amount": -500},
    {"txn_id": 103, "amount": 15000},
    {"txn_id": 104, "amount": 5000},
    {"txn_id": 105, "amount": 0},
    {"txn_id": 106, "amount": 8000},
    {"txn_id": 107, "amount": 5000},
    {"txn_id": 108, "amount": 2000},
    {"txn_id": 109, "amount": 1000},
    {"txn_id": 110, "amount": None}
]

transaction_results, remaining_balance=process_atm_transactions(transactions,20000)
print(transaction_results,"\n")
print(remaining_balance,"\n")


#26##################################################################################################################################
# import logging

# logging.basicConfig(
#     level=logging.INFO,
#     format="%(levelname)s - %(message)s"
# )

# def update_inventory(inventory, transactions):

#     logging.info("Inventory processing started")

#     for txn in transactions:
#         try:
#             product = txn["product"]
#             action = txn["action"]
#             quantity = txn["quantity"]

#             if product not in inventory:
#                 logging.error("Product not found",product)
#                 continue

#             if action not in ("ADD","SELL"):
#                 logging.warning("Unknown action", action)
#                 continue

#             if quantity <= 0:
#                 #logging.error("Invalid quantity")
#                 raise ValueError("Invalid quantity")
            
#             if inventory[product] < quantity and action == "SELL":
#                 #logging.error("Insufficient stock")
#                 raise ValueError("Insufficient stock")
            
#             if action == "ADD":
#                 inventory[product] += quantity

#             elif action == "SELL":
#                 inventory[product] -= quantity

#             logging.info("Inventory updated for", product)

#         except ValueError as e:
#             logging.error("Transaction failed: %s", e)
#         except KeyError as e:
#             logging.error("Missing transaction field: %s", e)

#         logging.info("Inventory updated")

#     logging.info("Inventory processing completed")

#     return inventory


# inventory = {
#     "Laptop": 10,
#     "Mouse": 25,
#     "Keyboard": 15
# }

# transactions = [
#     {"product": "Laptop", "action": "SELL", "quantity": 3},
#     {"product": "Mouse", "action": "ADD", "quantity": 10},
#     {"product": "Keyboard", "action": "SELL", "quantity": 20},
#     {"product": "Monitor", "action": "SELL", "quantity": 2},
#     {"product": "Laptop", "action": "ADD", "quantity": -5},
#     {"product": "Mouse", "action": "REMOVE", "quantity": 4},
#     {"product": "Keyboard", "action": "ADD", "quantity": 5}
# ]

# updated_inventory = update_inventory(
#     inventory,
#     transactions
# )


#logging#############################################################################################################################
# import logging
# logging.basicConfig(
#     level=logging.INFO,
#     format="%(levelname)s - %(message)s"
# )
# logging.info("Application started")
# logging.warning("File is empty")
# logging.error("Database connection failed")

#25##################################################################################################################################
# from transaction_utils import (validate_transaction,calculate_transaction_fee,calculate_final_amount)

# def process_transactions(data):
#     pass_count=0
#     error_count=0
#     transaction_results = []
#     for val in data:
#         txn_id = None
#         transaction_type = None
#         amount = None
#         trans_fee = None
#         final_amount = None
#         try:
#             txn_id=int(val["txn_id"])
#             transaction_type=val["type"]
#             amount=int(val["amount"])
#             validate_transaction(amount,transaction_type)
#             trans_fee=calculate_transaction_fee(amount,transaction_type)
#             final_amount=calculate_final_amount(amount,trans_fee)
#         except (ValueError,TypeError,KeyError) as e:
#             status = "ERROR"
#             error_message = str(e)
#             error_count+=1
#             trans_fee = None
#             final_amount = None
#         else:
#             status = "PASS"
#             error_message = None
#             pass_count+=1
#         transaction_results.append({"txn_id":txn_id,"amount":amount,"transaction_type":transaction_type,"transaction_fee":trans_fee,
#                                     "final_amount":final_amount,"status":status,"error_message":error_message})

#     successful_transaction_ids = [x["txn_id"] for x in transaction_results if x["status"] == "PASS"]
#     error_transaction_ids = [x["txn_id"] for x in transaction_results if x["status"] == "ERROR"]
#     transaction_amount_map = {x["txn_id"]:x["final_amount"] for x in transaction_results if x["status"] == "PASS"}

#     summary = {
#         "total_transactions":len(data),
#         "pass_count":pass_count,
#         "error_count":error_count,
#         "successful_transaction_ids":successful_transaction_ids,
#         "error_transaction_ids":error_transaction_ids,
#         "transaction_amount_map":transaction_amount_map
#     }
#     return transaction_results,summary

# transactions = [
#     {"txn_id": 101, "amount": 5000, "type": "DEPOSIT"},
#     {"txn_id": 102, "amount": 8000, "type": "WITHDRAWAL"},
#     {"txn_id": 103, "amount": -2000, "type": "TRANSFER"},
#     {"txn_id": 104, "amount": 3000, "type": "INVALID"},
#     {"txn_id": 105, "amount": 0, "type": "DEPOSIT"},
#     {"txn_id": 106, "amount": 6000, "type": "TRANSFER"},
#     {"txn_id": 107, "amount": 4500, "type": "WITHDRAWAL"}
# ]

# transaction_results,summary = process_transactions(transactions)

# print(transaction_results,"\n")
# print(summary,"\n")


#24##################################################################################################################################
# from order_utils import calculate_order_amount,calculate_discount,calculate_shipping

# def process_orders(data):
#     order_results = []
#     pass_count=0
#     error_count=0
#     for val in data:
#         try:
#             order_id = val.get("order_id")
#             order_amount = calculate_order_amount(val["price"],val["quantity"])
#             discounted_amount = calculate_discount(order_amount,val["discount"])
#             shipping_charge = calculate_shipping(discounted_amount)
#             final_payable = discounted_amount+shipping_charge
#         except ValueError as e:
#             final_payable = None
#             status = "ERROR"
#             error_message = str(e)
#             error_count+=1
#         else:
#             status = "PASS"
#             error_message = None
#             pass_count+=1
#         order_results.append({"order_id":order_id,
#                               "final_amount":final_payable,
#                               "status":status,
#                               "error_message":error_message})

#     successful_order_ids = [x["order_id"] for x in order_results if x["status"] == "PASS"]
#     error_order_ids = [x["order_id"] for x in order_results if x["status"] == "ERROR"]
#     order_amount_map = {x["order_id"]:x["final_amount"] for x in order_results if x["status"] == "PASS"}

#     summary = {
#         "total_orders":len(data), #order_count,
#         "pass_count":pass_count,
#         "error_count":error_count,
#         "successful_order_ids":successful_order_ids,
#         "error_order_ids":error_order_ids,
#         "order_amount_map":order_amount_map
#     }
#     return order_results, summary

# orders = [
#     {"order_id": 101, "price": 2000, "quantity": 2, "discount": 10},
#     {"order_id": 102, "price": 5000, "quantity": 1, "discount": 5},
#     {"order_id": 103, "price": -1000, "quantity": 2, "discount": 10},
#     {"order_id": 104, "price": 1500, "quantity": 0, "discount": 0},
#     {"order_id": 105, "price": 3000, "quantity": 3, "discount": 110},
#     {"order_id": 106, "price": 1000, "quantity": 2, "discount": 0}
# ]

# order_results, summary=process_orders(orders)
# print(order_results,"\n")
# print(summary)
