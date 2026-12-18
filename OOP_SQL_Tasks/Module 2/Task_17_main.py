# SQL Relationships
# Create customers, orders, order_items, and products.
# Write SQL to find a customer’s orders, products in an order, order total, and most expensive order.
from Task_17_classes import Customer, Product, Order, Order_item
import mysql.connector
from datetime import date

class Ecommerce:
    def __init__(self):
        self.connection = mysql.connector.connect(
            host="localhost",
            user="root",       
            password="Krishna@2005", 
            database="ecommerce" 
        )
        self.cursor = self.connection.cursor()
        self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS Customers(
                id INT AUTO_INCREMENT PRIMARY KEY,
                name VARCHAR(100) NOT NULL,
                email VARCHAR(100) NOT NULL,
                phone VARCHAR(10) NOT NULL,
                address VARCHAR(500) NOT NULL
        )""")
        self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS Products(
                id INT AUTO_INCREMENT PRIMARY KEY,
                product_name VARCHAR(100) NOT NULL,
                price DECIMAL(10, 2) NOT NULL
        )""")
        self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS Orders(
                id INT AUTO_INCREMENT PRIMARY KEY,
                cust_id INT NOT NULL,
                order_date DATE NOT NULL,
                total_amount DECIMAL(10,2) NOT NULL,
                CONSTRAINT fk_customer_to_order
                FOREIGN KEY (cust_id)
                REFERENCES Customers(id)
        )""")
        self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS Order_items(
                id INT AUTO_INCREMENT PRIMARY KEY,
                order_id INT NOT NULL,
                product_id INT NOT NULL,
                quantity INT NOT NULL,
                unit_price DECIMAL(10,2) NOT NULL,
                CONSTRAINT fk_order_to_order_item
                    FOREIGN KEY (order_id)
                    REFERENCES Orders(id),
                CONSTRAINT fk_product_to_order_item
                    FOREIGN KEY (product_id)
                    REFERENCES Products(id)
        )""")
        self.connection.commit()

    # ------ Customers -------
    def create_customer(self, customer):
        query = "INSERT INTO Customers(name,email,phone,address) VALUES (%s,%s,%s,%s)"
        values = (customer.name,customer.email,customer.phone,customer.address)
        self.cursor.execute(query,values)
        self.connection.commit()
        print("Customer created successfully..!")

    def get_customer_by_id(self, customer_id):
        query = "SELECT * FROM Customers WHERE id = %s"
        self.cursor.execute(query,(customer_id,))
        return self.cursor.fetchone()

    def get_all_customers(self):
        self.cursor.execute("SELECT * FROM Customers")
        return self.cursor.fetchall()

    def update_customer(self, customer_id, name, email, phone, address):
        query = """
            UPDATE Customers
            SET name = %s, email=%s, phone=%s, address=%s
            WHERE id = %s
        """
        values = (name,email,phone,address,customer_id)
        self.cursor.execute(query,values)
        self.connection.commit()
        print("Customer updated successfully..!")

    def delete_customer(self, customer_id):
        query = "DELETE FROM Customers WHERE id = %s"
        self.cursor.execute(query,(customer_id,))
        self.connection.commit()
        print("Customer deleted successfully..!")


    #------ Products -------
    def create_product(self, product):
        query = "INSERT INTO Products(product_name,price) VALUES (%s,%s)"
        values = (product.name,product.price)
        self.cursor.execute(query,values)
        self.connection.commit()
        print("Product inserted successfully..!")

    def get_product_by_id(self, product_id):
        query = "SELECT * FROM Products WHERE id = %s"
        self.cursor.execute(query,(product_id,))
        return self.cursor.fetchone()

    def get_all_products(self):
        self.cursor.execute("SELECT * FROM Products")
        return self.cursor.fetchall()

    def update_product(self, product_id, name, price):
        query = """
            UPDATE Products
            SET name = %s, price=%s
            WHERE id = %s
        """
        values = (name,price,product_id)
        self.cursor.execute(query,values)
        self.connection.commit()
        print("Product updated successfully..!")

    def delete_product(self, product_id):
        query = "DELETE FROM Products WHERE id = %s"
        self.cursor.execute(query,(product_id,))
        self.connection.commit()
        print("Product deleted successfully..!")


    #------ Orders -------
    def create_order(self, order):
        query = "INSERT INTO Orders(cust_id,order_date,total_amount) VALUES (%s,%s,%s)"
        values = (order.cust_id,order.order_date,order.total_amount)
        self.cursor.execute(query,values)
        self.connection.commit()
        print("Order placed successfully..!")

    def get_order_by_id(self, order_id):
        query = "SELECT * FROM Orders WHERE id = %s"
        self.cursor.execute(query,(order_id,))
        return self.cursor.fetchone()

    def get_all_orders(self):
        self.cursor.execute("SELECT * FROM Orders")
        return self.cursor.fetchall()

    def update_order(self, order_id, cust_id, order_date, total_amount):
        query = """
            UPDATE Orders
            SET cust_id = %s, order_date=%s, total_amount=%s
            WHERE id = %s
        """
        values = (cust_id, order_date, total_amount, order_id)
        self.cursor.execute(query,values)
        self.connection.commit()
        print("Order updated successfully..!")

    def delete_order(self, order_id):
        query = "DELETE FROM Orders WHERE id = %s"
        self.cursor.execute(query,(order_id,))
        self.connection.commit()
        print("Order deleted successfully..!")

    #------ Order_items -------
    def create_order_item(self, order_item):
        query = "INSERT INTO Order_items(order_id,product_id,quantity,unit_price) VALUES (%s,%s,%s,%s)"
        values = (order_item.order_id,order_item.product_id,order_item.quantity,order_item.unit_price)
        self.cursor.execute(query,values)
        self.connection.commit()
        print("Order items inserted successfully..!")

    def get_order_item_by_id(self, order_item_id):
        query = "SELECT * FROM Order_items WHERE id = %s"
        self.cursor.execute(query,(order_item_id,))
        return self.cursor.fetchone()

    def get_all_order_items(self):
        self.cursor.execute("SELECT * FROM Order_items")
        return self.cursor.fetchall()

    def update_order_item(self, order_item_id,order_id,product_id,quantity,unit_price):
        query = """
            UPDATE Order_items
            SET order_id = %s, product_id=%s, quantity=%s, unit_price=%s
            WHERE id = %s
        """
        values = (order_id, product_id, quantity, unit_price, order_item_id)
        self.cursor.execute(query,values)
        self.connection.commit()
        print("Order item updated successfully..!")

    def delete_order_item(self, order_id_id):
        query = "DELETE FROM Order_items WHERE id = %s"
        self.cursor.execute(query,(order_id_id,))
        self.connection.commit()
        print("Order item deleted successfully..!")


    # ------ Relationship methods ------
    def get_customer_orders(self,customer_id):
        query = """
            SELECT 
            c.name,
            o.id AS order_id,
            o.order_date,
            o.total_amount
            FROM Customers c
            JOIN Orders o
            ON c.id = o.cust_id
            WHERE o.cust_id = %s
        """ 
        self.cursor.execute(query,(customer_id,))
        return self.cursor.fetchall()

    def get_order_products(self,order_id):
        query = """
            SELECT 
                p.product_name,
                p.price,
                oi.quantity,
                oi.unit_price
            FROM Order_items oi
            JOIN Products p
            ON oi.product_id = p.id
            WHERE oi.order_id = %s
        """    
        self.cursor.execute(query,(order_id,))
        return self.cursor.fetchall()

    def get_order_total(self,order_id):
        query = """
            SELECT 
                SUM(quantity * unit_price) AS order_total
                FROM Order_items
                WHERE order_id = %s
                GROUP BY order_id
            """
        self.cursor.execute(query,(order_id,))
        return self.cursor.fetchone()

    def get_most_expensive_order(self):
        query = """
            Select MAX(o.total_amount) as total_amount,
            c.name
            FROM Customers c
            JOIN Orders o
            ON c.id = o.cust_id 
            GROUP BY c.name 
            ORDER BY total_amount DESC
            LIMIT 1
        """
        self.cursor.execute(query)
        return self.cursor.fetchone()


e = Ecommerce()

c1 = Customer("A","a@gmail.com","8569741235","Rajkot")
c2 = Customer("B","b@gmail.com","8569759235","Rajkot")
c3 = Customer("C","c@gmail.com","8565641235","Rajkot")
c4 = Customer("D","d@gmail.com","8525741235","Rajkot")
c5 = Customer("E","e@gmail.com","8569741852","Rajkot")

p1 = Product("Book","50")
p2 = Product("Pen","10")
p3 = Product("Colour","100")
p4 = Product("Chart paper","5")
p5 = Product("Skechpen","15")

o1 = Order(1,date.today(),70) #1 book, 2 pen
o2 = Order(3,date.today(),125) #1colour,2chart,1skechpen
o3 = Order(1,date.today(),100) #1colour

oi1 = Order_item(1,1,1,50)
oi2 = Order_item(1,2,2,10)
oi3 = Order_item(2,3,1,100)
oi4 = Order_item(2,4,2,5)
oi5 = Order_item(2,5,1,15)
oi6 = Order_item(3,3,1,100)

e.create_customer(c1)
e.create_customer(c2)
e.create_customer(c3)
e.create_customer(c4)
e.create_customer(c5)

e.create_product(p1)
e.create_product(p2)
e.create_product(p3)
e.create_product(p4)
e.create_product(p5)

e.create_order(o1)
e.create_order(o2)
e.create_order(o3)

e.create_order_item(oi1)
e.create_order_item(oi2)
e.create_order_item(oi3)
e.create_order_item(oi4)
e.create_order_item(oi5)
e.create_order_item(oi6)

print("All Orders of customer 1:")
print(e.get_customer_orders(1))

print("Total amount of order 2:")
print(e.get_order_total(2))

print("Products of order 2:")
print(e.get_order_products(2))

print("Get expensive order:")
print(e.get_most_expensive_order())

