#24##################################################################################################################################



#23B#################################################################################################################################
# def validate_logs(filename):
#     validation_results = []
#     pass_count=0
#     fail_count=0

#     try:
#         with open(filename,"r") as file:
#             data = file.readlines()
#     except FileNotFoundError as e:
#         raise FileNotFoundError("Log file not found") from e
#     total_records=len(data)

#     for line_num, val in enumerate(data,start=1):
#         log_id = None
#         log_level = None
#         try:
#             items=val.strip().split(",")
#             if len(items) != 3:
#                 raise ValueError("Exactly three fields not present")
#             log_id = int(items[0])
#             log_level = items[1]
#             message = items[2]
#             if log_level not in ("INFO","WARNING","ERROR"):
#                 raise ValueError("log_level must be INFO, WARNING, or ERROR")
#             if message.strip() == "":
#                 raise ValueError("message cannot be empty or contain only spaces")
#         except ValueError as e:
#             status = "FAIL"
#             error_message=str(e)
#             fail_count+=1
#         else:
#             status = "PASS"
#             error_message=None
#             pass_count+=1
#         validation_results.append({"line_number":line_num,
#                                    "log_id":log_id,
#                                    "log_level":log_level,
#                                    "status":status,
#                                    "error_message":error_message})

#     failed_line_numbers=[x["line_number"] for x in validation_results if x["status"]=="FAIL"]

#     summary = {
#         "total_records":total_records,
#         "pass_count":pass_count,
#         "fail_count":fail_count,
#         "failed_line_numbers":failed_line_numbers
#     }
    
#     return validation_results, summary

# validation_results, summary = validate_logs("application_logs.txt")
# print(validation_results,"\n")
# print(summary,"\n")


#23##################################################################################################################################
# def validate_employee_file(filename):
#     validation_results = []
#     total_records=0
#     pass_count=0
#     error_count=0
#     try:
#         with open(filename,"r") as file:
#             data = file.readlines()
#     except FileNotFoundError as e:
#         print(str(e))

#     for line_sequence, val in enumerate(data, start=1):
#         emp_id = None
#         emp_name = None
#         salary = None
#         try:
#             items=val.strip().split(",")
#             if len(items) != 3:
#                 raise ValueError("Exactly three fields not present")
#             emp_id = int(items[0])
#             name = items[1].strip()
#             salary = int(items[2])
#             if name == "":
#                 raise ValueError("Employee name cannot be empty")
#             if salary <= 0:
#                 raise ValueError("Salary must be greater than zero")
#         except (ValueError) as e:
#             error_message = str(e)
#             status = "ERROR"
#             error_count+=1
#         else:
#             status = "PASS"
#             pass_count+=1
#             error_message = None
#         finally:
#             total_records+=1
#             validation_results.append({"line_number":line_sequence,
#                                        "emp_id":emp_id,
#                                        "emp_name":name,
#                                        "salary":salary,
#                                        "status":status,
#                                        "error_message":error_message})

#     valid_employee_ids = [x["emp_id"] for x in validation_results if x["status"] == "PASS"]
#     error_line_numbers = [x["line_number"] for x in validation_results if x["status"] == "ERROR"]
#     summary = {
#         "total_records":len(data), #total_records, #len(data) #line_sequence works but avoid
#         "pass_count":pass_count,
#         "error_count":error_count,
#         "valid_employee_ids":valid_employee_ids,
#         "error_line_numbers":error_line_numbers
#     }
#     return validation_results,summary

# def calculate_total_salary(validation_results):
#     total_salary = sum(
#         x["salary"]
#         for x in validation_results
#         if x["status"] == "PASS"
#     )
#     return total_salary

# validation_res,summ=validate_employee_file("employees.txt")
# total_salary=calculate_total_salary(validation_res)
# print(validation_res,"\n")
# print(summ,"\n")


#File-Handling#######################################################################################################################
# with open("employees.txt", "r") as file:
#     data = file.readlines()

#22D#################################################################################################################################
# def create_booking(**kwargs):
#     booking_id=kwargs.get("booking_id")
#     guest_name=kwargs.get("guest_name")
#     room_price=kwargs.get("room_price")
#     room_type=kwargs.get("room_type","Standard")
#     service_charge=kwargs.get("service_charge",0)
#     if booking_id is None or guest_name is None or room_price is None:
#         raise ValueError("Mandatory attributes cannot be missing")
#     if room_price<=0:
#         raise ValueError("room_price cannot be zero or less")
#     if service_charge < 0:
#         raise ValueError("service_charge cannot be less than zero")
#     if room_type not in ("Standard","Deluxe","Suite"):
#         raise ValueError("Invalid room type")
#     booking_info = {
#         "booking_id":booking_id,
#         "guest_name":guest_name,
#         "room_price":room_price,
#         "room_type":room_type,
#         "service_charge":service_charge
#     }
#     return booking_info

# def calculate_booking_amount(booking):
#     total_amount = booking["room_price"] + booking["service_charge"]
#     return total_amount

# def process_bookings(data):
#     bookings_processed=0
#     booking_results = []
#     pass_count=0
#     error_count=0
#     for val in data:
#         try:
#             booking = create_booking(**val)
#             total_booking_amount = calculate_booking_amount(booking)
#             status = "PASS"
#             error_message = None
#             pass_count+=1
#         except ValueError as e:
#             total_booking_amount = None
#             status = "ERROR"
#             error_message = str(e)
#             error_count+=1
#         finally:
#             bookings_processed+=1
#         booking_results.append({"booking_id":val.get("booking_id"),
#                             "guest_name":val.get("guest_name"),
#                             "total_amount":total_booking_amount,
#                             "status":status,
#                             "error_message":error_message})
#     successful_booking_ids = [x["booking_id"] for x in booking_results if x["status"] == "PASS"]
#     error_booking_ids = [x["booking_id"] for x in booking_results if x["status"] == "ERROR"]
#     booking_amount_map = {x["booking_id"]:x["total_amount"] for x in booking_results if x["status"] == "PASS"}

#     summary = {
#         "total_processed":bookings_processed,
#         "pass_count":pass_count,
#         "error_count":error_count,
#         "successful_booking_ids":successful_booking_ids,
#         "error_booking_ids":error_booking_ids,
#         "booking_amount_map":booking_amount_map
#     }

#     return booking_results, summary

# booking_data = [
#     {
#         "booking_id": 101,
#         "guest_name": "Manish",
#         "room_price": 3000
#     },
#     {
#         "booking_id": 102,
#         "guest_name": "Rahul",
#         "room_price": 5000,
#         "room_type": "Deluxe",
#         "service_charge": 500
#     },
#     {
#         "booking_id": 103,
#         "guest_name": "Priya",
#         "room_price": -2000
#     },
#     {
#         "booking_id": 104,
#         "guest_name": "Amit",
#         "room_price": 4000,
#         "room_type": "Luxury"
#     },
#     {
#         "booking_id": 105,
#         "guest_name": "Neha",
#         "room_price": 6000,
#         "room_type": "Suite",
#         "service_charge": -100
#     },
#     {
#         "booking_id": 106,
#         "guest_name": "Sneha",
#         "room_price": 3500,
#         "service_charge": 200
#     }
# ]

# bookresult,summ=process_bookings(booking_data)
# print(bookresult,"\n")
# print(summ,"\n")


#22C#################################################################################################################################
# def create_payment(**kwargs):
#     payment_id=kwargs.get("payment_id")
#     customer_name=kwargs.get("customer_name")
#     amount=kwargs.get("amount")
#     payment_method=kwargs.get("payment_method","UPI")
#     transaction_fee=kwargs.get("transaction_fee",0)
#     if payment_id is None or customer_name is None or amount is None:
#         raise ValueError("One of the mandatory attribute is missing")
#     if amount<=0:
#         raise ValueError("Payment amount must be greater than zero")
#     if transaction_fee<0:
#         raise ValueError("Transaction fee cannot be negative")
#     if payment_method not in ("UPI","CARD","NETBANKING"):
#         raise ValueError("Not allowed payment method")
#     payment_details={
#         "payment_id":payment_id,
#         "customer_name":customer_name,
#         "amount":amount,
#         "payment_method":payment_method,
#         "transaction_fee":transaction_fee,
#     }

#     return payment_details

# def calculate_final_payment(payment):
#     final_payment=payment["amount"] + payment["transaction_fee"]
#     return final_payment

# def process_payment(data):
#     processed_payment=0
#     pass_count=0
#     error_count=0
#     payment_results = []
#     for val in data:
#         try:
#             payment = create_payment(**val)
#             final_amount = calculate_final_payment(payment)
#             error_message = None
#             status="PASS"
#             pass_count+=1
#         except (ValueError, TypeError) as e:
#             error_message = str(e)
#             final_amount = None
#             status="ERROR"
#             error_count+=1
#         finally:
#             processed_payment+=1
#         payment_results.append({"payment_id":val.get("payment_id"),
#                 "customer_name":val.get("customer_name"),
#                 "payment_method":val.get("payment_method"),
#                 "final_amount":final_amount,
#                 "status":status,
#                 "error_message":error_message})        
#     successful_payment_ids = [x["payment_id"] for x in payment_results if x["status"] == "PASS"]
#     error_payment_ids = [x["payment_id"] for x in payment_results if x["status"] == "ERROR"]
#     payment_amount_map = {x["payment_id"]:x["final_amount"] for x in payment_results if x["status"] == "PASS"}
    
#     summary = {
#         "total_processed":processed_payment,
#         "pass_count":pass_count,
#         "error_count":error_count,
#         "successful_payment_ids":successful_payment_ids,
#         "error_payment_ids":error_payment_ids,
#         "payment_amount_map":payment_amount_map
#     }
#     return payment_results, summary

# payment_data = [
#     {"payment_id": 101, "customer_name": "Manish",
#      "amount": 5000, "payment_method": "UPI"},

#     {"payment_id": 102, "customer_name": "Rahul",
#      "amount": 8000, "payment_method": "CARD",
#      "transaction_fee": 100},

#     {"payment_id": 103, "customer_name": "Amit",
#      "amount": -2000, "payment_method": "UPI"},

#     {"payment_id": 104, "customer_name": "Priya",
#      "amount": 3000, "payment_method": "CASH"},

#     {"payment_id": 105, "customer_name": "Neha",
#      "amount": 0, "payment_method": "UPI"},

#     {"payment_id": 106, "customer_name": "Sneha",
#      "amount": 6000, "transaction_fee": -50},

#     {"payment_id": 107, "customer_name": "Vijay",
#      "amount": 4500, "payment_method": "NETBANKING"}
# ]

# res,summ=process_payment(payment_data)
# print(res,"\n")
# print(summ,"\n")


#22B#################################################################################################################################
# def calculate_total_expenses(*args):
#     if len(args)==0:
#         return 0
#     else:
#         total=0
#         for val in args:
#             if val < 0:
#                 raise ValueError("Negative expenses not acceptable")
#             total=total+val
#         return total

# def create_reimbursement(**kwargs):
#     if kwargs.get("emp_id") is None or kwargs.get("emp_name") is None or kwargs.get("expense_amount") is None:
#         raise ValueError("One of the mandatory attribute is missing")
#     else:
#         emp_id=kwargs.get("emp_id")
#         emp_name=kwargs.get("emp_name")
#         if kwargs.get("expense_amount") < 0:
#             raise ValueError("expense_amount cannot be negative")
#         else:
#             expense_amount=kwargs.get("expense_amount")

#         if kwargs.get("reimbursement_limit") is None:
#             reimbursement_limit=5000
#         elif kwargs.get("reimbursement_limit") < 0:
#             raise ValueError("reimbursement_limit cannot be negative")
#         else:
#             reimbursement_limit=kwargs.get("reimbursement_limit")
#         department=kwargs.get("department")
#         expense_type=kwargs.get("expense_type")
#         reimbursement = {
#             "emp_id":emp_id,
#             "emp_name":emp_name,
#             "expense_amount":expense_amount,
#             "reimbursement_limit":reimbursement_limit,
#             "department":department,
#             "expense_type":expense_type,
#         }
#         return reimbursement

# def calculate_reimbursement(employee):
#     expense=employee.get("expense_amount") #employee["expense_amount"]
#     limit=employee.get("reimbursement_limit") #employee["reimbursement_limit"]
#     if expense <= limit:
#         approved_amount = expense
#     else:
#         approved_amount = limit
#     #approved_amount = min(expense, limit)
#     return approved_amount

# em1 = create_reimbursement(emp_id=101,emp_name="Manish",expense_amount=4500,reimbursement_limit=5000)
# em2 = create_reimbursement(emp_id=102,emp_name="Rahul",expense_amount=8000,reimbursement_limit=6000)
# em3 = create_reimbursement(emp_id=103,emp_name="Priya",expense_amount=3000)
# employees=[em1,em2,em3]

# approved_amounts = [calculate_reimbursement(x) for x in employees]
# reimbursement_map = {
#     x["emp_id"]:calculate_reimbursement(x) for x in employees
# }

# print(approved_amounts)
# print(reimbursement_map)


#22##################################################################################################################################
# def calculate_cart_total(*args):
#     #i=0
#     # if len(args)==0:
#     #     return 0
#     # while i < len(args):
#     #     if args[i]<0:
#     #         raise ValueError("Negative prices not acceptable")
#     #     else:
#     #         summ=summ+args[i]
#     #     i+=1
#     # return summ

#     summ=0
#     for price in args:
#         if price < 0:
#             raise ValueError("Negative prices not acceptable")
#         summ += price
#     return summ

# def create_product(**kwargs):
#     product_id = kwargs.get("product_id")
#     product_name = kwargs.get("product_name")
#     price = kwargs.get("price")
#     brand=kwargs.get("brand")
#     category=kwargs.get("category")
#     discount=0 if kwargs.get("discount") is None else kwargs.get("discount")
#     if product_id is None or product_name is None or price is None:
#         raise ValueError("One of the mandatory fields is missing")
#     elif price < 0:
#         raise ValueError("Product price is negative")
#     elif discount < 0 or discount > 100:
#         raise ValueError("Discount is outside the range 0-100")
#     product_details = {
#         "product_id":product_id,
#         "product_name":product_name,
#         "price":price,
#         "brand":brand,
#         "category":category,
#         "discount":discount
#     }
#     return product_details

# def calculate_discounted_price(product):
#     final_price=product.get("price") - (product.get("price")*product.get("discount")/100)
#     return final_price


# cart1 = calculate_cart_total(1500,2000,3500,500)
# prod1 = create_product(product_id=101,product_name="Laptop",price=50000,brand="Dell",category="Electronics",discount=10)
# prod2 = create_product(product_id=102,product_name="Keyboard",price=2000,brand="Logitech")
# prods = [prod1,prod2]

# #discounted_price = calculate_discounted_price(prod1)
# discounted_prices = [calculate_discounted_price(x) for x in prods]

# print("Cart total value is:",cart1)
# print("Product details of:",prod1.get("product_name"),prod1)
# print("Product details of:",prod1.get("product_name"),prod2)

# print("Discounted final prices:",discounted_prices)


#21B#################################################################################################################################
# import json
# def validate_attendance(data):
#     validate_result=[]
#     pass_count = 0
#     fail_count = 0
#     error_count = 0
#     total_processed = 0
#     for val in data:
#         emp_id = None
#         hours = None
#         status = None
#         try:
#             attendata=json.loads(val)
#             emp_id = attendata["emp_id"]
#             hours = int(attendata["hours"])
#             status = attendata["status"]
#         except (json.JSONDecodeError, TypeError, KeyError, ValueError) as e:
#             validation_status = "ERROR"
#             hours = None
#             error_message = str(e)
#             error_count+=1
#         else:
#             error_message = None
#             if 0 <= hours <= 12 and status in ("Present","Absent","Leave"):
#                 pass_count+=1
#                 validation_status = "PASS"
#             else:
#                 fail_count+=1
#                 validation_status = "FAIL"
#         finally:
#             total_processed+=1
#         validate_result.append({"emp_id":emp_id,"hours":hours,"status":status,"validation_status":validation_status,"error_message":error_message})
    
#     passed_employee_ids=[x["emp_id"] for x in validate_result if x["validation_status"]=="PASS" and x["emp_id"] is not None]
#     failed_employee_ids=[x["emp_id"] for x in validate_result if x["validation_status"]=="FAIL" and x["emp_id"] is not None]
#     error_employee_ids=[x["emp_id"] for x in validate_result if x["validation_status"]=="ERROR" and x["emp_id"] is not None]
#     employee_hours_map={x["emp_id"]:x["hours"] for x in validate_result if x["validation_status"]=="PASS" and x["emp_id"] is not None}

#     summary = {
#         "total_processed": total_processed,
#         "pass_count": pass_count,
#         "fail_count": fail_count,
#         "error_count": error_count,
#         "passed_employee_ids":passed_employee_ids,
#         "failed_employee_ids":failed_employee_ids,
#         "error_employee_ids":error_employee_ids,
#         "employee_hours_map":employee_hours_map
#     }

#     return validate_result, summary

# attendance_data = [
#     '{"emp_id": 101, "hours": "8", "status": "Present"}',
#     '{"emp_id": 102, "hours": "9", "status": "Present"}',
#     '{"emp_id": 103, "hours": "ABC", "status": "Present"}',
#     '{"emp_id": 104, "hours": "7", "status": ""}',
#     '{"emp_id": 105, "hours": "15", "status": "Present"}',
#     '{"emp_id": 106, "hours": "-2", "status": "Present"}',
#     '{"emp_id": 107, "hours": "0", "status": "Absent"}',
#     '{"emp_id": 108, "hours": "8", "status": "Invalid"}',
#     '{"emp_id": 109, "hours": "8", "status": "Present"'
# ]

# val_res,summ = validate_attendance(attendance_data)
# print(val_res,"\n")
# print(summ,"\n")


#21##################################################################################################################################
# import json
# def validate_incidents(data):
#     validate_results = []
#     total_processed=0
#     pass_count = 0
#     fail_count = 0
#     error_count = 0
#     for val in data:
#         incident_id = None
#         priority = None
#         status = None
#         try:
#             incidentdata=json.loads(val)
#             incident_id = incidentdata["incident_id"]
#             priority = int(incidentdata["priority"])
#             # if priority < 0:
#             #     raise ValueError("priority cannot be negative")
#             status = incidentdata["status"]
#         except (json.JSONDecodeError, ValueError, TypeError, KeyError) as e:
#             priority = None
#             #status = incidentdata["status"]
#             validation_status = "ERROR"
#             error_count+=1
#             error_message = str(e)
#         else:
#             error_message = None
#             if 1 <= priority <= 5 and status in ("Open","Closed","In Progress","Resolved"):
#                 validation_status = "PASS"
#                 pass_count+=1
#             else:
#                 validation_status = "FAIL"
#                 fail_count+=1
#             # if status in ("Open","Closed","In Progress","Resolved"):
#             #     validation_status = "PASS"
#             # else:
#             #     validation_status = "FAIL"
#         finally:
#             total_processed+=1
#         validate_results.append({"incident_id":incident_id,
#                                 "priority":priority,
#                                 "status":status,
#                                 "validation_status":validation_status,
#                                 "error_message":error_message})

#     passed_incident_ids = [x["incident_id"] for x in validate_results if x["validation_status"] == "PASS"]
#     failed_incident_ids = [x["incident_id"] for x in validate_results if x["validation_status"] == "FAIL"]
#     error_incident_ids = [x["incident_id"] for x in validate_results if x["validation_status"] == "ERROR" and x["incident_id"] is not None]
#     incident_priority_map = {x["incident_id"]:x["priority"] for x in validate_results if x["validation_status"] == "PASS"}

#     summary={
#         "total_processed":total_processed,
#         "pass_count":pass_count,
#         "fail_count":fail_count,
#         "error_count":error_count,
#         "passed_incident_ids":passed_incident_ids,
#         "failed_incident_ids":failed_incident_ids,
#         "error_incident_ids":error_incident_ids,
#         "incident_priority_map":incident_priority_map
#     }

#     return validate_results, summary

# incident_data = [
#     '{"incident_id": 1001, "priority": "1", "status": "Open"}',
#     '{"incident_id": 1002, "priority": "2", "status": "Closed"}',
#     '{"incident_id": 1003, "priority": "ABC", "status": "Open"}',
#     '{"incident_id": 1004, "priority": "3", "status": ""}',
#     '{"incident_id": 1005, "priority": "5", "status": "In Progress"}',
#     '{"incident_id": 1006, "priority": "-1", "status": "Open"}',
#     '{"incident_id": 1007, "priority": "2", "status": "Resolved"}',
#     '{"incident_id": 1008, "priority": "4", "status": "Invalid"}',
#     '{"incident_id": 1009, "priority": "3", "status": "Closed"'
# ]

# val_res,summ = validate_incidents(incident_data)
# print(val_res,"\n")
# print(summ,"\n")


#Concept#############################################################################################################################
# import json
# json_data = '{"emp_id": 101, "name": "Manish"}'
# employee = json.loads(json_data)
# emp_name = employee["name"]

#20C#################################################################################################################################
# def validate_sales_data(data):
#     total_processed = 0
#     validation_results = []
#     pass_count = 0
#     fail_count = 0
#     error_count = 0
#     for val in data:
#         try:
#             amt = int(val["amount"])
#             if amt < 0:
#                 raise ValueError("amount cannot be negative")
#         except (ValueError,TypeError) as e:
#             amt = None
#             errormessage = str(e)
#             status="ERROR"
#             error_count+=1
#         else:
#             errormessage = None
#             if amt==0:
#                 status="FAIL"
#                 fail_count+=1
#             else:
#                 status="PASS"
#                 pass_count+=1
#         finally:
#             total_processed+=1

#         validation_results.append({"txn_id":val["txn_id"],
#                                   "source":val["source"],
#                                   "amount":amt,
#                                   "status":status,
#                                   "errormessage":errormessage}
#                                   )
#     error_transaction_ids = [x["txn_id"] for x in validation_results if x["status"]=="ERROR"]
#     failed_transaction_ids = [x["txn_id"] for x in validation_results if x["status"]=="FAIL"]
#     valid_transactions = [x for x in validation_results if x["status"]=="PASS"]
#     transaction_amount_map = {x["txn_id"]:x["amount"] for x in validation_results if x["status"]=="PASS"}

#     summary = {
#         "total_processed":total_processed,
#         "pass_count":pass_count,
#         "fail_count":fail_count,
#         "error_count":error_count,
#         "error_transaction_ids":error_transaction_ids,
#         "failed_transaction_ids":failed_transaction_ids,
#         "transaction_amount_map":transaction_amount_map
#     }

#     return validation_results, summary

# sales_data = [
#     {"txn_id": 1001, "source": "ServiceNow", "amount": "15000"},
#     {"txn_id": 1002, "source": "Qualtrics", "amount": "8500"},
#     {"txn_id": 1003, "source": "Ramco", "amount": "INVALID"},
#     {"txn_id": 1004, "source": "SharePoint", "amount": None},
#     {"txn_id": 1005, "source": "ServiceNow", "amount": "-3000"},
#     {"txn_id": 1006, "source": "Qualtrics", "amount": "0"},
#     {"txn_id": 1007, "source": "Ramco", "amount": "12000"},
#     {"txn_id": 1008, "source": "SharePoint", "amount": "25000"}
# ]

# val_res,summ=validate_sales_data(sales_data)
# print(val_res,"\n")
# print(summ,"\n")


#20B#################################################################################################################################

# def validate_employee_salary(data):
#     validation_results = []
#     total_processed = 0
#     pass_count = 0
#     fail_count = 0
#     error_count = 0
#     #error_employee_ids = 0
#     for val in data:
#         try:
#             sal = int(val["salary"])
#             if sal < 0:
#                 raise ValueError("Salary can not be negative")
#         except (ValueError,TypeError) as e:
#             sal = None
#             status = "ERROR"
#             error_message = str(e)
#             error_count+=1
#         else:
#             if sal>0:
#                 status = "PASS"
#                 error_message = None
#                 pass_count+=1
#             else:
#                 status = "FAIL"
#                 error_message = "Salary cannot be zero"
#                 fail_count+=1
#         finally:
#             total_processed+=1
#         validation_results.append(
#             {"emp_id":val["emp_id"],
#             "name":val["name"],
#             "salary":sal,
#             "status":status,
#             "error_message":error_message}
#         )

#     error_employee_ids = [x["emp_id"] for x in validation_results if x["status"]=="ERROR"]

#     summary = {
#         "total_processed":total_processed,
#         "pass_count":pass_count,
#         "fail_count":fail_count,
#         "error_count":error_count,
#         "error_employee_ids":error_employee_ids
#     }

#     return validation_results,summary

# employee_data = [
#     {"emp_id": 101, "name": "Rahul", "salary": "50000"},
#     {"emp_id": 102, "name": "Manish", "salary": "75000"},
#     {"emp_id": 103, "name": "Amit", "salary": "ABC"},
#     {"emp_id": 104, "name": "Priya", "salary": None},
#     {"emp_id": 105, "name": "Neha", "salary": "-20000"},
#     {"emp_id": 106, "name": "Sneha", "salary": "90000"},
#     {"emp_id": 107, "name": "Vijay", "salary": "0"}
# ]

# val_res,summ=validate_employee_salary(employee_data)
# print(val_res,"\n")
# print(summ,"\n")


#20-ReDone###########################################################################################################################
# def validate_pipeline_counts(data):

#     validation_results = []

#     pass_count = 0
#     fail_count = 0
#     error_count = 0
#     total_processed = 0

#     for val in data:

#         source = val["source"]

#         try:
#             source_cnt = int(val["source_count"])
#             target_cnt = int(val["target_count"])

#             if source_cnt < 0 or target_cnt < 0:
#                 raise ValueError("Record counts cannot be negative")

#             diff = source_cnt - target_cnt

#             status = "PASS" if diff == 0 else "FAIL"

#         except (ValueError, TypeError) as e:

#             status = "ERROR"
#             diff = None
#             error_message = str(e)

#         else:

#             error_message = None

#         finally:

#             total_processed += 1

#         validation_results.append({
#             "source": source,
#             "status": status,
#             "difference": diff,
#             "error_message": error_message
#         })

#         if status == "PASS":
#             pass_count += 1

#         elif status == "FAIL":
#             fail_count += 1

#         else:
#             error_count += 1

#     error_sources = [
#         x["source"]
#         for x in validation_results
#         if x["status"] == "ERROR"
#     ]

#     summary = {
#         "total_pipelines": total_processed,
#         "pass_count": pass_count,
#         "fail_count": fail_count,
#         "error_count": error_count,
#         "error_sources": error_sources
#     }

#     return validation_results, summary

#20-Incorrect#########################################################################################################################
# pipeline_data = [
#     {"source": "ServiceNow", "source_count": "10000", "target_count": "10000"},
#     {"source": "Qualtrics", "source_count": "8000", "target_count": "7950"},
#     {"source": "Ramco", "source_count": "ABC", "target_count": "5000"},
#     {"source": "SharePoint", "source_count": "3000", "target_count": None},
#     {"source": "Workday", "source_count": "-500", "target_count": "500"},
#     {"source": "Salesforce", "source_count": "6000", "target_count": "6000"}
# ]

# def validate_pipeline_counts(data):
#     try:
#         source_cnt = [int(x["source_count"]) for x in data]
#         target_cnt = [int(x["target_count"]) for x in data]
#     except ValueError:
#         print("value cannot be converted into an integer")
#     except TypeError:
#         print("value is None or an unsupported type")
#     pass_count=0
#     fail_count=0
#     error_records = [x for x in data if x["source_count"]]
    
#     for val in source_cnt:
#         diff = abs(source_cnt - target_cnt)
#         if diff==0:
#             pass_count+=1
#         else:
#             fail_count+=1
#         return "PASS" if diff==0 else "FAIL"

#     validation_results = [x for x in data]
#     # for val in data:
#     #     validation_results = [
#     #         {"source":data["source"]},
#     #         {"status":data["status"]},
#     #         {"difference":data["diff"]},
#     #         {""}
#     #    ]

#     total_pipelines=len(data)
#     pass_count



#Try-Catch-Try-Except-Learning#######################################################################################################
# try:
#     result = 100 / 0
# except ZeroDivisionError:
#     print("Except code:Handles errors occurring inside try - Cannot divide by zero")
# else:
#     print("Else code:Executes when no exception occurs - Calculation successful")
# finally:
#     print("Finally code:Executes regardless of whether an exception occurs - Processing completed")



#19##################################################################################################################################
# def validate_transactions(data):
#     invalid_amount_records = [x for x in data if x["amount"]<=0]
#     missing_customer_records = [x for x in data if x["customer"].strip() == ""]
#     invalid_status_records = [x for x in data if x["status"] not in ("SUCCESS","FAILED","PENDING")]
#     valid_transaction_ids = [x["txn_id"] for x in data if x["amount"]>0 and x["customer"].strip() != "" and x["status"] in ("SUCCESS","FAILED","PENDING")]
#     transaction_amount_map = {x["txn_id"]:x["amount"] for x in data if x["txn_id"] in valid_transaction_ids}

#     total_records=len(data)
#     valid_records=len(valid_transaction_ids)
#     invalid_amount_count=len(invalid_amount_records)
#     missing_customer_count=len(missing_customer_records)
#     invalid_status_count=len(invalid_status_records)
#     invalid_transaction_ids=list(set(x["txn_id"] for x in data if x["txn_id"] not in valid_transaction_ids))

#     validation_results = {
#         "invalid_amount_records":invalid_amount_records,
#         "missing_customer_records":missing_customer_records,
#         "invalid_status_records":invalid_status_records,
#         "valid_transaction_ids":valid_transaction_ids,
#         "transaction_amount_map":transaction_amount_map
#     }

#     summary = {
#         "total_records":total_records,
#         "valid_records":valid_records,
#         "invalid_amount_count":invalid_amount_count,
#         "missing_customer_count":missing_customer_count,
#         "invalid_status_count":invalid_status_count,
#         "invalid_transaction_ids":invalid_transaction_ids
#     }

#     return validation_results, summary

# transaction_data = [
#     {"txn_id": 1001, "customer": "Rahul", "amount": 5000, "status": "SUCCESS"},
#     {"txn_id": 1002, "customer": "Manish", "amount": -2000, "status": "SUCCESS"},
#     {"txn_id": 1003, "customer": "", "amount": 3000, "status": "SUCCESS"},
#     {"txn_id": 1004, "customer": "Priya", "amount": 8000, "status": "FAILED"},
#     {"txn_id": 1005, "customer": "Amit", "amount": 0, "status": "SUCCESS"},
#     {"txn_id": 1006, "customer": "Neha", "amount": 4500, "status": ""},
#     {"txn_id": 1007, "customer": "Sneha", "amount": 6000, "status": "SUCCESS"},
#     {"txn_id": 1008, "customer": "Vijay", "amount": 7000, "status": "PENDING"}
# ]

# result, summ = validate_transactions(transaction_data)
# print(result,"\n")
# print(summ,"\n")


#18##################################################################################################################################
# def validate_customers(data):
#     invalid_age_records = [x for x in data if x["age"]<=0]
#     missing_name_records = [x for x in data if x["name"].strip() == ""]
#     missing_city_records = [x for x in data if x["city"].strip() == ""]

#     valid_customer_ids = [x["cust_id"] for x in data if x["age"] > 0 and x["name"].strip() != "" and x["city"].strip() != ""] #list comprehension
#     customer_city_map = {x["cust_id"]:x["city"] for x in data if x["age"] > 0 and x["name"].strip() != "" and x["city"].strip() != ""} #dictionary comprehension

#     total_records = len(data)
#     valid_records = len(valid_customer_ids)
#     invalid_age_count = len(invalid_age_records)
#     missing_name_count = len(missing_name_records)
#     missing_city_count = len(missing_city_records)
#     invalid_customer_ids = list(set([x["cust_id"] for x in data if x["age"] <= 0 or x["name"].strip() == "" or x["city"].strip() == ""]))

#     validation_results={
#         "invalid_age_records":invalid_age_records,
#         "missing_name_records":missing_name_records,
#         "missing_city_records":missing_city_records,
#         "valid_customer_ids":valid_customer_ids,
#         "customer_city_map":customer_city_map
#     }

#     summary={
#         "total_records":total_records,
#         "valid_records":valid_records,
#         "invalid_age_count":invalid_age_count,
#         "missing_name_count":missing_name_count,
#         "missing_city_count":missing_city_count,
#         "invalid_customer_ids":invalid_customer_ids
#     }

#     return validation_results,summary

# customer_data = [
#     {"cust_id": 101, "name": "Rahul", "age": 30, "city": "Pune"},
#     {"cust_id": 102, "name": "Manish", "age": -5, "city": "Mumbai"},
#     {"cust_id": 103, "name": "", "age": 25, "city": "Delhi"},
#     {"cust_id": 104, "name": "Priya", "age": 28, "city": "Pune"},
#     {"cust_id": 105, "name": "Amit", "age": 0, "city": "Bangalore"},
#     {"cust_id": 106, "name": "Neha", "age": 35, "city": ""},
#     {"cust_id": 107, "name": "Sneha", "age": 32, "city": "Hyderabad"}
# ]

# result,summ = validate_customers(customer_data)
# print(result,"\n")
# print(summ,"\n")



#17##################################################################################################################################
# def generate_summary(data):

#     invalid_salary_records = [
#         x for x in data if x["salary"] <= 0
#     ]

#     missing_name_records = [
#         x for x in data if x["name"].strip() == ""
#     ]

#     valid_employee_ids = [
#         x["emp_id"]
#         for x in data
#         if x["salary"] > 0 and x["name"].strip() != ""
#     ]

#     invalid_employee_ids = list(set(
#         x["emp_id"]
#         for x in invalid_salary_records + missing_name_records
#     ))

#     summary = {
#         "total_records": len(data),
#         "valid_records": len(valid_employee_ids),
#         "invalid_salary_count": len(invalid_salary_records),
#         "missing_name_count": len(missing_name_records),
#         "invalid_employee_ids": invalid_employee_ids
#     }

#     return summary


# def validate_employees(data):

#     invalid_salary_records = [
#         x for x in data if x["salary"] <= 0
#     ]

#     missing_name_records = [
#         x for x in data if x["name"].strip() == ""
#     ]

#     valid_employee_ids = [
#         #[OUTPUT for ITEM in ITERABLE if CONDITION]
#         x["emp_id"]
#         for x in data
#         if x["salary"] > 0 and x["name"].strip() != ""
#     ]

#     employee_salary_map = {
#         #{KEY: VALUE for ITEM in ITERABLE if CONDITION}
#         x["emp_id"]: x["salary"] #this is output (key:value)
#         for x in data #this is iterating loop
#         if x["salary"] > 0 and x["name"].strip() != "" #this is condition
#     }

#     validation_results = {
#         "invalid_salary_records": invalid_salary_records,
#         "missing_name_records": missing_name_records,
#         "valid_employee_ids": valid_employee_ids,
#         "employee_salary_map": employee_salary_map
#     }

#     summary = generate_summary(data)

#     return validation_results, summary

# employee_data = [
#     {"emp_id": 101, "name": "Manish", "salary": 80000, "department": "IT"},
#     {"emp_id": 102, "name": "Rahul", "salary": 60000, "department": "HR"},
#     {"emp_id": 103, "name": "Amit", "salary": -5000, "department": "IT"},
#     {"emp_id": 104, "name": "", "salary": 45000, "department": "Finance"},
#     {"emp_id": 105, "name": "Priya", "salary": 90000, "department": "IT"},
#     {"emp_id": 106, "name": "Neha", "salary": 0, "department": "HR"}
# ]

# results, summary = validate_employees(employee_data)
# print(results,"\n")
# print(summary,"\n")


#16##################################################################################################################################
# class data_validation: #there is no need to create classes and objects
#     def __init__(self,pipeline_data):
#         self.pipeline_data=pipeline_data

# def validate_pipeline(data):
#     validation_results=[]
#     pipelines_validated=0
#     failedPipelines=[]
#     total_pass=0
#     total_fail=0
#     for val in data:
#         #print(val.get("source"), "| Source equals target:", "Pass" if val.get("source_count") == val.get("target_count") else "Fail")
#         if val.get("source_count") < 0 or val.get("target_count") < 0:
#             raise ValueError("source or target count can not be negative")
#         else:
#             print(val.get("source"), "| Source equals target:", "Pass") if val.get("source_count") == val.get("target_count") else print(val.get("source"), "| Source equals target:", "Fail")
            
#             print(val.get("source"),
#                 "| Source minus target count:",
#                 val.get("source_count")-val.get("target_count"),"\n")

#             validation_results.append({"source":val.get("source"),
#                                     "difference":val.get("source_count")-val.get("target_count"),
#                                     "status":"Pass" if val.get("source_count") == val.get("target_count") else "Fail"},)
#             pipelines_validated+=1
#             if val.get("source_count") != val.get("target_count"):
#                 failedPipelines.append(val.get("source"))
#                 total_fail+=1
#             else:
#                 total_pass+=1

#     #print("Pipelines validated:",pipelines_validated,"| Total PASS count:",total_pass,"| Total FAIL count:",total_fail,"| Failed pipelines:",failedPipelines,"\n")
#     summary = {
#     "pipelines_validated": pipelines_validated,
#     "total_pass": total_pass,
#     "total_fail": total_fail,
#     "failed_pipelines": failedPipelines}

#     return validation_results, summary

# pipeline_data = [
#     {
#         "source": "ServiceNow",
#         "source_count": 10000,
#         "target_count": 10000
#     },
#     {
#         "source": "Qualtrics",
#         "source_count": 8000,
#         "target_count": 7950
#     },
#     {
#         "source": "Ramco",
#         "source_count": 5000,
#         "target_count": 5000
#     },
#     {
#         "source": "SharePoint",
#         "source_count": 3000,
#         "target_count": 2900
#     }
# ]

# results, summary = validate_pipeline(pipeline_data)
# print(results)
# print(summary)
