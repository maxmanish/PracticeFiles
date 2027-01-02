#30##################################################################################################################################



#Decorators##########################################################################################################################
#A decorator is a function that adds extra functionality to another function without modifying its original code
# def my_decorator1(func1):

#     def wrapper1():
#         print("Before function execution")
#         func1()
#         print("After function execution")

#     return wrapper1

# @my_decorator1
# def greet():
#     print("Hello Manish")

# greet()

#######################################
def my_decorator1(func):

    print("Inside decorator")

    def wrapper1():
        print("Inside wrapper")
        func()

    return wrapper1


@my_decorator1
def greet():
    print("Hello Manish")
#greet = my_decorator1(greet)

greet()


#29C#################################################################################################################################
# import logging
# logging.basicConfig(
#     level=logging.INFO,
#     format="%(levelname)s - %(message)s"
# )

# food_orders = [
#     {"order_id": 101, "customer": "Manish", "amount": 1200},
#     {"order_id": 102, "customer": "Rahul", "amount": 500},
#     {"order_id": 103, "customer": "Amit", "amount": -200},
#     {"order_id": 104, "customer": "Priya", "amount": 1800},
#     {"order_id": 105, "customer": "Neha", "amount": None},
#     {"order_id": 106, "customer": "Sneha", "amount": 0},
#     {"order_id": 107, "customer": "Vijay", "amount": 2500},
#     {"order_id": 108, "customer": "Karan", "amount": 700}
# ]

# def get_valid_orders(orders):
#     for order in orders:
#         order_id = order.get("order_id")
#         amount = order.get("amount")
#         try:
#             if amount is None:
#                 logging.warning("Amount cannot be None - OrderID: %s",order_id)
#                 continue
#             if amount <= 0:
#                 raise ValueError("Amount cannot be zero or less")
#         except ValueError as e:
#             logging.error("Invalid order %s",e)
#         else:
#             logging.info("Valid order %s", order_id)
#             yield order

# def calculate_average_order(orders):
#     total_amount = 0
#     valid_order_cnt = 0
#     for valid_order in get_valid_orders(orders):
#         total_amount = total_amount + valid_order.get("amount")
#         valid_order_cnt += 1
#     return total_amount/valid_order_cnt if valid_order_cnt > 0 else 0

# def get_high_value_orders(orders, threshold):
#     for val_order in get_valid_orders(orders):
#         if val_order.get("amount") > threshold:
#             yield val_order



# gen1 = get_valid_orders(food_orders)
# first_valid_order = next(gen1)
# second_valid_order = next(gen1)

# gen2 = get_valid_orders(food_orders)
# first_valid_order_gen2 = next(gen2)
# # the second generator gen2 will start the generator function from beginning and will return the first valid order

# for val in gen1:
#     print("Next valid order:",val)

# try:
#     next(gen1)
#     #raise StopIteration("the generator is exhausted") # no need to raise this exception manually
# except StopIteration:
#     logging.warning("Generator is exhausted")

# average = calculate_average_order(food_orders)

# for order in get_high_value_orders(food_orders, 1000):
#     print("High-value order:", order)


#29B#################################################################################################################################
# import logging
# logging.basicConfig(
#     level=logging.INFO,
#     format="%(levelname)s - %(message)s"
# )

# def get_valid_employees(employees):
#     for employee in employees:
#         try:
#             emp_id = employee.get("emp_id")
#             rating = employee.get("rating")
#             if rating is None:
#                 logging.warning("Invalid rating for %s",emp_id)
#                 logging.warning("Rating cannot be None %s",rating)
#                 continue
#             if rating < 1 or rating > 5:
#                 logging.warning("Invalid rating for %s",emp_id)
#                 raise ValueError("Ratings outside 1 to 5 not allowed")
#             else:
#                 logging.info("valid employee: %s",emp_id)
#                 yield employee
#         except ValueError as e:
#             logging.error("Invalid rating: %s",e)

# def calculate_average_rating(employees):
#     valid_ratings = 0
#     valid_employee_count = 0
#     for valid_emp in get_valid_employees(employees):
#         valid_ratings = valid_ratings + valid_emp.get("rating")
#         valid_employee_count += 1
#     if valid_employee_count == 0:
#         return 0
#     else:
#         average_rating = valid_ratings/valid_employee_count
#         return average_rating

# def get_top_performers(employees):
#     for valid_emp in get_valid_employees(employees):
#         if valid_emp.get("rating") == 4 or valid_emp.get("rating") == 5:
#             yield valid_emp

# employees = [
#     {"emp_id": 101, "name": "Manish", "rating": 5},
#     {"emp_id": 102, "name": "Rahul", "rating": 3},
#     {"emp_id": 103, "name": "Amit", "rating": -1},
#     {"emp_id": 104, "name": "Priya", "rating": 4},
#     {"emp_id": 105, "name": "Neha", "rating": None},
#     {"emp_id": 106, "name": "Sneha", "rating": 6},
#     {"emp_id": 107, "name": "Vijay", "rating": 2},
#     {"emp_id": 108, "name": "Karan", "rating": 5}
# ]

# print("Average rating of valid employees:",calculate_average_rating(employees))

# for val in get_top_performers(employees):
#     print("Top performers:",val)

# gen1 = get_valid_employees(employees)
# first_employee = next(gen1)
# second_employee = next(gen1)

# gen2 = get_valid_employees(employees)
# first_employee_gen2 = next(gen2)
# # gen2 is a new generator object with its own execution state. Therefore, it starts yielding from the first valid employee.


#29##################################################################################################################################
# import logging

# logging.basicConfig(
#     level=logging.INFO,
#     format="%(levelname)s - %(message)s"
# )

# orders = [
#     {"order_id": 101, "customer": "Manish", "amount": 5000},
#     {"order_id": 102, "customer": "Rahul", "amount": -2000},
#     {"order_id": 103, "customer": "Priya", "amount": 8000},
#     {"order_id": 104, "customer": "Amit", "amount": 0},
#     {"order_id": 105, "customer": "Neha", "amount": 6000},
#     {"order_id": 106, "customer": "Sneha", "amount": None},
#     {"order_id": 107, "customer": "Vijay", "amount": 3000}
# ]

# def get_valid_orders(orders):

#     for order in orders:
#         try:
#             # TO DO 1: Extract order_id and amount
#             #order_id=order.get("order_id")
#             amount=order.get("amount")

#             # TO DO 2: Handle amount = None
#             # Log a warning and skip the order
#             if amount is None:
#                 logging.warning("Amount cannot be None")
#                 continue

#             # TO DO 3: Validate amount
#             # Raise ValueError if amount <= 0
#             if amount <= 0:
#                 raise ValueError("Amount cannot be zero or less")
            
#         # TO DO 4: Handle exceptions
#         # Log invalid orders and continue processing
#         except ValueError as e:
#             logging.error("Invalid amount values %s",e)

#         # TO DO 5: Use yield to produce valid orders
#         else:
#             logging.info("Valid order")
#             yield order


# def calculate_total_sales(orders):

#     total_sales = 0

#     # TO DO 6: Use get_valid_orders()
#     # to process valid orders
#     gen = get_valid_orders(orders)

#     for order in gen:
#         total_sales = total_sales + order["amount"]

#     # TO DO 7: Calculate total sales

#     return total_sales

# tot_sales = calculate_total_sales(orders)
# print(tot_sales)


#Python Generators and yield#########################################################################################################
#A generator is a special Python function that produces values one at a time using yield. yield pauses a function without losing its execution position
# def get_numbers():
#     for num in range(1, 4):
#         yield num

# for number in get_numbers():
#     print(number)



#28##################################################################################################################################
# import logging
# logging.basicConfig(
#     level=logging.INFO,
#     format="%(levelname)s - %(message)s"    
# )

# def process_bookings(booking_requests, available_seats):
#     remaining_seats = available_seats
#     logging.info("Booking processing starts")
#     booking_results = []
#     total_seats_booked = 0
#     for request in booking_requests:
#         booking_id = request["booking_id"]
#         customer = request["customer"]
#         requested_seats = request["seats"]
#         try:
#             if requested_seats is None:
#                 booking = "SKIPPED"
#                 logging.warning("Missing seat quantity: Booking skipped as requested seats are None")
#                 booking_results.append({"booking_id":booking_id,"customer":customer,"seats_requested":requested_seats,
#                                                             "status":booking,"remaining_seats":remaining_seats,"error_message":None})
#                 continue
#             elif requested_seats <= 0:
#                 raise ValueError("Invalid seat quantity: Negative or zero seat requests not accepted")
            
#             elif requested_seats > 6:
#                 raise ValueError("Invalid seat quantity: More than 6 seat requests not accepted")
            
#             elif requested_seats > remaining_seats:
#                 raise ValueError("Booking limit exceeded: Available seats are insufficient")
            
#             else:
#                 remaining_seats = remaining_seats-requested_seats
#                 total_seats_booked += requested_seats
#                 if remaining_seats == 0:
#                     booking = "CONFIRMED"
#                     logging.info("Booking confirmed. Seats booked: %s",requested_seats)
#                     logging.warning("Theatre sold out. Booking processing stopped")
#                     booking_results.append({"booking_id":booking_id,"customer":customer,"seats_requested":requested_seats,
#                                             "status":booking,"remaining_seats":remaining_seats,"error_message":None})
#                     break
        
#         except ValueError as e:
#             error_message = str(e)
#             logging.error("Invalid value %s",e)
#             booking = "ERROR"
#         else:
#             booking = "CONFIRMED"
#             logging.info("Booking confirmed. Seats booked: %s",requested_seats)
#             error_message = None

#         booking_results.append({"booking_id":booking_id,"customer":customer,"seats_requested":requested_seats,
#                                 "status":booking,"remaining_seats":remaining_seats,"error_message":error_message})
#     logging.info("Booking processing completed")

#     confirmed_booking_ids = [x["booking_id"] for x in booking_results if x["status"] == "CONFIRMED"]
#     error_booking_ids = [x["booking_id"] for x in booking_results if x["status"] == "ERROR"]
#     skipped_booking_ids = [x["booking_id"] for x in booking_results if x["status"] == "SKIPPED"]

#     return booking_results, remaining_seats

# booking_requests = [
#     {"booking_id": 101, "customer": "Manish", "seats": 4},
#     {"booking_id": 102, "customer": "Rahul", "seats": -2},
#     {"booking_id": 103, "customer": "Priya", "seats": 6},
#     {"booking_id": 104, "customer": "Amit", "seats": 12},
#     {"booking_id": 105, "customer": "Neha", "seats": None},
#     {"booking_id": 106, "customer": "Sneha", "seats": 0},
#     {"booking_id": 107, "customer": "Vijay", "seats": 5},
#     {"booking_id": 108, "customer": "Karan", "seats": 3},
#     {"booking_id": 109, "customer": "Anjali", "seats": 2},
#     {"booking_id": 110, "customer": "Rohit", "seats": 1}
# ]

# booking_results, remaining_seats = process_bookings(booking_requests, 20)
# print("Booking results",booking_results,"\n")
# print("Remaining seats",remaining_seats,"\n")


#27##################################################################################################################################
# import logging
# logging.basicConfig(
#     level=logging.INFO,
#     format="%(levelname)s - %(message)s"
# )

# def process_atm_transactions(transactions, initial_balance):
#     remaining_balance = initial_balance
#     logging.info("ATM processing starts")
#     transaction_results = []

#     for txn in transactions:
#         txn_id = txn["txn_id"]
#         amount = txn["amount"]
#         try:
#             if amount is None:
#                 logging.warning("Missing transaction amount (None)")
#                 status = "SKIPPED"
#                 transaction_results.append({"txn_id":txn_id,"amount":amount,"status":status,"remaining_balance":remaining_balance,"error_message":None})
#                 continue
            
#             elif amount <= 0:
#                 logging.error("Invalid withdrawal amount XOXO: %s",amount)
#                 raise ValueError("Negative or zero withdrawal amounts not accepted")
            
#             elif amount < 100 or amount > 10000:
#                 logging.error("Invalid withdrawal amount XAXA: %s",amount)
#                 raise ValueError("Amounts below ₹100 or exceeding ₹10000 not accepted")
            
#             elif amount > remaining_balance:
#                 logging.error("Unable to withdraw HAHA: %s",amount)
#                 logging.error("Insufficient balance HOHO: %s",remaining_balance)
#                 raise ValueError("Insufficient account balance")
            
#             else:
#                 remaining_balance = remaining_balance-amount
#                 logging.info("Successful withdrawal: %s",amount)
#                 logging.info("Remaining balance: %s",remaining_balance)
#                 if remaining_balance==0:
#                     logging.warning("Account balance exhausted. ATM processing stopped")
#                     transaction_results.append({"txn_id":txn_id,"amount":amount,"status":"SUCCESS","remaining_balance":remaining_balance,"error_message":None})
#                     break
#         except ValueError as e:
#             error_message = str(e)
#             logging.error("Transaction failed: %s", e)
#             status = "ERROR"
#         else:
#             status = "SUCCESS"
#             error_message = None

#         transaction_results.append({"txn_id":txn_id,"amount":amount,"status":status,"remaining_balance":remaining_balance,"error_message":error_message})
    
#     logging.info("ATM processing completes")

#     successful_transaction_ids = [x["txn_id"] for x in transaction_results if x["status"] == "SUCCESS"]
#     error_transaction_ids = [x["txn_id"] for x in transaction_results if x["status"] == "ERROR"]
#     skipped_transaction_ids = [x["txn_id"] for x in transaction_results if x["status"] == "SKIPPED"]

#     return transaction_results, remaining_balance


# transactions = [
#     {"txn_id": 101, "amount": 3000},
#     {"txn_id": 102, "amount": -500},
#     {"txn_id": 103, "amount": 15000},
#     {"txn_id": 104, "amount": 5000},
#     {"txn_id": 105, "amount": 0},
#     {"txn_id": 106, "amount": 8000},
#     {"txn_id": 107, "amount": 5000},
#     {"txn_id": 108, "amount": 2000},
#     {"txn_id": 109, "amount": 1000},
#     {"txn_id": 110, "amount": None}
# ]

# # transactions = [
# #     {"txn_id": 201, "amount": 10000},
# #     {"txn_id": 202, "amount": 10000},
# #     {"txn_id": 203, "amount": 1000}
# # ]

# transaction_results, remaining_balance=process_atm_transactions(transactions,20000)
# print("Transaction results",transaction_results,"\n")
# print("Remaining balance",remaining_balance,"\n")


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
