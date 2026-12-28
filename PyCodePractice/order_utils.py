def calculate_order_amount(price, quantity):
    if price<0:
        raise ValueError("Price cannot be negative")
    if quantity<=0:
        raise ValueError("Quantity must be greater than zero")
    return price*quantity

def calculate_discount(amount, discount_percentage):
    if discount_percentage < 0 or discount_percentage > 100:
        raise ValueError("Discount percentage must be between 0 and 100")
    return (amount - (amount*discount_percentage/100))

def calculate_shipping(amount):
    return 0 if amount>= 5000 else 200
