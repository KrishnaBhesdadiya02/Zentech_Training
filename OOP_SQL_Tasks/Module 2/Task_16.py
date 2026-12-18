# Repository Pattern + SQL
# Create User and UserRepository. Implement create(), get_by_id(), get_all(), update(), and delete().
from abc import ABC,abstractmethod
import mysql.connector

class User:
    def  __init__(self,name,email,age):
        self.name = name
        self.email = email
        self.age = age

class IUserRepository(ABC):
    @abstractmethod
    def create(self,user):
        pass

    @abstractmethod
    def get_by_id(self,user_id):
        pass

    @abstractmethod
    def get_all(self):
        pass

    @abstractmethod
    def update(self,user_id,name,email,age):
        pass

    @abstractmethod
    def delete(self,user_id):
        pass

class UserRepository(IUserRepository):
    def __init__(self):
        self.connection = mysql.connector.connect(
            host="localhost",
            user="root",       
            password="Krishna@2005", 
            database="user_management" 
        )
        self.cursor = self.connection.cursor()
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS Users(
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        email VARCHAR(100) NOT NULL,
        age INT NOT NULL
        )""")
        self.connection.commit()

    def create(self, user):
        query = "INSERT INTO Users(name,email,age) VALUES (%s,%s,%s)"
        values = (user.name,user.email,user.age)
        self.cursor.execute(query,values)
        self.connection.commit()
        print("User created successfully..!")

    def get_by_id(self, user_id):
        query = "SELECT * FROM Users WHERE id = %s"
        self.cursor.execute(query,(user_id,))
        return self.cursor.fetchone()

    def get_all(self):
        self.cursor.execute("SELECT * FROM Users")
        return self.cursor.fetchall()

    def update(self, user_id, name, email, age):
        query = """
            UPDATE Users
            SET name = %s, email=%s, age=%s
            WHERE id = %s
        """
        values = (name,email,age,user_id)
        self.cursor.execute(query,values)
        self.connection.commit()
        print("User updated successfully..!")

    def delete(self, user_id):
        query = "DELETE FROM Users WHERE id = %s"
        self.cursor.execute(query,(user_id,))
        self.connection.commit()
        print("User deleted successfully..!")

u1 = User("Krishna","krishna11@gmail.com",20)
u2 = User("Bansi","bansi12@gmail.com",20)

repo = UserRepository()

repo.create(u1)
repo.create(u2)

print(repo.get_by_id(2))
print(repo.get_all())

repo.update(1,"Krishna","krishna21@gmail.com",21)
print("After updating:")
print(repo.get_by_id(1))

repo.delete(2)
print("After deleting bansi:")
print(repo.get_all())


#In Database
# Create database user_management
# use user_management