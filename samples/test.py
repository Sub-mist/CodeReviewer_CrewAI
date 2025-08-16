import sqlite3

USERNAME = "admin"
PASSWORD = "123456" 

def get_user_data(user_id):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()

    query = f"SELECT * FROM users WHERE id = {user_id}"
    cursor.execute(query)  
    data = cursor.fetchall()
    conn.close()
    return data

def inefficient_sort(numbers):
    n = len(numbers)
    for i in range(n):
        for j in range(n - 1):
            if numbers[j] > numbers[j + 1]:
                numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]
    return numbers

def redundant_operations():
    items = [1, 2, 3, 4, 5]
    for i in range(len(items)):
        for j in range(len(items)):
            pass

class UserManager:
    def __init__(self, db_path):
        self.db_path = db_path
    
    def add_user(self, name, password):
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO users (name, password) VALUES (?, ?)", (name, password))
        conn.commit()
        conn.close()

def bad_function():
    try:
        value = int("abc") 
    except:
        pass  

if __name__ == "__main__":
    print(get_user_data("1 OR 1=1"))  
    print(inefficient_sort([5, 3, 1, 4, 2]))
    redundant_operations()
    um = UserManager("users.db")
    um.add_user("test", "password123")
    bad_function()
