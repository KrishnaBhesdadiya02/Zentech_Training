class Customer:
    def __init__(self,name,email,phone,address):
        self.name = name
        self.email = email
        self.phone = phone
        self.address = address

class Product:
    def __init__(self,name,price):
        self.name = name
        self.price = price

class Order:
    def __init__(self, cust_id, order_date, total_amount):
        self.cust_id = cust_id
        self.order_date = order_date
        self.total_amount = total_amount

class Order_item:
    def __init__(self,order_id,product_id,quantity,unit_price):
        self.order_id = order_id
        self.product_id = product_id
        self.quantity = quantity
        self.unit_price = unit_price
        