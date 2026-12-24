#21##################################################################################################################################
incident_data = [
    '{"incident_id": 1001, "priority": "1", "status": "Open"}',
    '{"incident_id": 1002, "priority": "2", "status": "Closed"}',
    '{"incident_id": 1003, "priority": "ABC", "status": "Open"}',
    '{"incident_id": 1004, "priority": "3", "status": ""}',
    '{"incident_id": 1005, "priority": "5", "status": "In Progress"}',
    '{"incident_id": 1006, "priority": "-1", "status": "Open"}',
    '{"incident_id": 1007, "priority": "2", "status": "Resolved"}',
    '{"incident_id": 1008, "priority": "4", "status": "Invalid"}',
    '{"incident_id": 1009, "priority": "3", "status": "Closed"'
]

import json

def validate_incidents(data):
    try:
        jsonparse={
            json.loads(data)
    }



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
pipeline_data = [
    {"source": "ServiceNow", "source_count": "10000", "target_count": "10000"},
    {"source": "Qualtrics", "source_count": "8000", "target_count": "7950"},
    {"source": "Ramco", "source_count": "ABC", "target_count": "5000"},
    {"source": "SharePoint", "source_count": "3000", "target_count": None},
    {"source": "Workday", "source_count": "-500", "target_count": "500"},
    {"source": "Salesforce", "source_count": "6000", "target_count": "6000"}
]

def validate_pipeline_counts(data):
    try:
        source_cnt = [int(x["source_count"]) for x in data]
        target_cnt = [int(x["target_count"]) for x in data]
    except ValueError:
        print("value cannot be converted into an integer")
    except TypeError:
        print("value is None or an unsupported type")
    pass_count=0
    fail_count=0
    error_records = [x for x in data if x["source_count"]]
    
    for val in source_cnt:
        diff = abs(source_cnt - target_cnt)
        if diff==0:
            pass_count+=1
        else:
            fail_count+=1
        return "PASS" if diff==0 else "FAIL"

    validation_results = [x for x in data]
    # for val in data:
    #     validation_results = [
    #         {"source":data["source"]},
    #         {"status":data["status"]},
    #         {"difference":data["diff"]},
    #         {""}
    #    ]

    total_pipelines=len(data)
    pass_count



#Try-Catch-Learning##################################################################################################################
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
