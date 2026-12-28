#24B#################################################################################################################################




#24##################################################################################################################################
from order_utils import calculate_order_amount,calculate_discount,calculate_shipping

def process_orders(data):
    order_results = []
    pass_count=0
    error_count=0
    for val in data:
        try:
            order_id = val.get("order_id")
            order_amount = calculate_order_amount(val["price"],val["quantity"])
            discounted_amount = calculate_discount(order_amount,val["discount"])
            shipping_charge = calculate_shipping(discounted_amount)
            final_payable = discounted_amount+shipping_charge
        except ValueError as e:
            final_payable = None
            status = "ERROR"
            error_message = str(e)
            error_count+=1
        else:
            status = "PASS"
            error_message = None
            pass_count+=1
        order_results.append({"order_id":order_id,
                              "final_amount":final_payable,
                              "status":status,
                              "error_message":error_message})

    successful_order_ids = [x["order_id"] for x in order_results if x["status"] == "PASS"]
    error_order_ids = [x["order_id"] for x in order_results if x["status"] == "ERROR"]
    order_amount_map = {x["order_id"]:x["final_amount"] for x in order_results if x["status"] == "PASS"}

    summary = {
        "total_orders":len(data), #order_count,
        "pass_count":pass_count,
        "error_count":error_count,
        "successful_order_ids":successful_order_ids,
        "error_order_ids":error_order_ids,
        "order_amount_map":order_amount_map
    }
    return order_results, summary

orders = [
    {"order_id": 101, "price": 2000, "quantity": 2, "discount": 10},
    {"order_id": 102, "price": 5000, "quantity": 1, "discount": 5},
    {"order_id": 103, "price": -1000, "quantity": 2, "discount": 10},
    {"order_id": 104, "price": 1500, "quantity": 0, "discount": 0},
    {"order_id": 105, "price": 3000, "quantity": 3, "discount": 110},
    {"order_id": 106, "price": 1000, "quantity": 2, "discount": 0}
]

order_results, summary=process_orders(orders)
print(order_results,"\n")
print(summary)
