# OOP + SQL Relationships
# Create Customer, Order, OrderItem, and Product objects loaded from SQL so customer.orders, order.items, and item.product work.
import mysql.connector


class Customer:
    orders = []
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
    items = []
    def __init__(self, cust_id, order_date, total_amount):
        self.cust_id = cust_id
        self.order_date = order_date
        self.total_amount = total_amount
        

class Order_item:
    product = None
    def __init__(self,order_id,product_id,quantity,unit_price):
        self.order_id = order_id
        self.product_id = product_id
        self.quantity = quantity
        self.unit_price = unit_price
        


connection = mysql.connector.connect(
    host="localhost",
    user="root",       
    password="Krishna@2005", 
    database="ecommerce" 
)
cursor = connection.cursor()

def get_Customer_orders(cust_id):
    query = """
        SELECT order_date,total_amount FROM Orders
        WHERE cust_id = %s
    """
    cursor.execute(query,(cust_id,))
    res = (i for i in cursor.fetchall()) 
    for tuple in res:
        Customer.orders.append(tuple)

    return Customer.orders

def get_order_items(order_id):
    query = """
        SELECT p.product_name,o.quantity,o.unit_price FROM Order_items o
        join Products p ON p.id = o.product_id
        WHERE o.order_id = %s
    """
    cursor.execute(query,(order_id,))
    res = (i for i in cursor.fetchall())
    for tuple in res:
        Order.items.append(tuple)

    return Order.items 

def get_orderitem_product(order_item_id):
    query = """
        SELECT p.product_name,o.quantity,o.unit_price FROM Order_items o
        join Products p ON p.id = o.product_id
        WHERE o.id = %s
    """
    cursor.execute(query, (order_item_id,))
    res = tuple(cursor.fetchone())
    Order_item.product = res
    return Order_item.product

print("Orders of customer id:1")
print(get_Customer_orders(1))

print("Items of second order:")
print(get_order_items(2))

print("Product in third order_item:")
print(get_orderitem_product(3))

