import sqlite3

def setup_db():
    conn = sqlite3.connect("example.db")
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product TEXT NOT NULL,
            user_id INTEGER,
            FOREIGN KEY(user_id) REFERENCES users (id)
        )
    ''')
    conn.commit()
    return conn
def view_element(conn):
    cursor = conn.cursor()
    try:
        user_id = int(input("Enter user ID: "))

        cursor.execute('''
            SELECT users.name, orders.product 
            FROM users
            JOIN orders ON users.id = orders.user_id
            WHERE users.id = ?
        ''', (user_id,))

        results = cursor.fetchall()

        if results:
            print(f"\nЗаказы пользователя {results[0][0]}:")
            for row in results:
                print(f"- {row[1]}")
        else:
            print("Пользователь не найден или у него н указано заказов")
    except ValueError:
        print("Ошибка: Введите числовой ID")

if __name__ == "__main__":
    conn = setup_db()
    cursor = conn.cursor()
    cursor.execute('''INSERT OR IGNORE INTO users (id, name) VALUES (1, 'Иван')''')
    cursor.execute('''INSERT OR IGNORE INTO users (id, name) VALUES (2, 'Мария')''')
    cursor.execute('''INSERT OR IGNORE INTO users (id, name) VALUES (3, 'Михаил')''')
    cursor.execute('''INSERT OR IGNORE INTO orders (product, user_id) VALUES ('Ноутбук', 1)''')
    cursor.execute('''INSERT OR IGNORE INTO orders (product, user_id) VALUES ('Телефон', 3)''')
    cursor.execute('''INSERT OR IGNORE INTO orders (product, user_id) VALUES ('Мышка', 2)''')
    conn.commit()

    view_element(conn)
    conn.close()