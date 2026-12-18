# Basic SQL + OOP: Create a products SQL table and write Python code to insert, fetch, update, and delete a product.
import mysql.connector

class Product:
    def __init__(self,name,price,quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

connection = mysql.connector.connect(
    host="localhost",
    user="root",       
    password="Krishna@2005", 
    database="shop" 
)

cursor = connection.cursor()

def insert_product(product):
    query = "INSERT INTO products (name, price,quantity) VALUES (%s,%s,%s)"
    values = (product.name, product.price,product.quantity)
    cursor.execute(query,values)
    connection.commit()
    print("Product inserted successfully..!")

def fetch_product():
    cursor.execute("SELECT * FROM products")
    products = cursor.fetchall()
    print("Product List:")

    for product in products:
        print(product)

def update_product(product_id,new_price):
    query = "UPDATE products SET price = %s WHERE id = %s"
    cursor.execute(query,(new_price,product_id))
    connection.commit()
    print("Product updated successfully..!")

def delete_product(product_id):
    query = "DELETE FROM products WHERE id = %s"
    cursor.execute(query,((product_id,)))
    connection.commit()
    print("Product deleted successfully..!")

p1 = Product("Laptop",100000,2)

insert_product(p1)
fetch_product()
update_product(1,50000)
fetch_product()
delete_product(1)
fetch_product()

cursor.close()
connection.close()

# in database (mySQL)
# create database shop
# use shop
# Create table products(
# id Int auto_increment primary key,
# name varchar(100) not null,
# price flot not null,
# quantity int not null
# )