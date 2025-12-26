import pymysql
from pymysql.cursors import DictCursor

class Database:
    def __init__(self):
        self.connection=pymysql.connect(
            user='root',
            password='',
            database='flower_shop',
            cursorclass=pymysql.cursors.DictCursor
        )


    def auth(self, login, passw, role):
        with self.connection.cursor() as cursor:
            cursor.execute("""
                SELECT roles.role, users.* FROM roles
                JOIN users ON roles.id=users.role_id
                WHERE email = %s and passw = %s and role = %s 
            """, (login, passw, role)
            )
            return cursor.fetchone()


    def get_data_clients(self):
        with self.connection.cursor() as cursor:
            cursor.execute("""
                SELECT * FROM users WHERE role_id=2
            """)
            return cursor.fetchall()

    def get_data_flowers(self):
        with self.connection.cursor() as cursor:
            cursor.execute("""SELECT 
                products.id,
                prod_cat.id,
                prod_cat.cat_name,
                products.prod_name,
                products.price,
                products.units
                FROM prod_cat JOIN products ON prod_cat.id=products.cat_id
                WHERE prod_cat.id IN(1, 2)
            """)
            return cursor.fetchall()


    def get_data_orders(self):
        with self.connection.cursor() as cursor:
            cursor.execute("""
                SELECT 
                orders.id,
                CONCAT(users.name, ' ', users.surname) AS name,
                orders.order_date,
                orders.delivery_date,
                orders.status,
                orders.total_amount
                FROM users 
                JOIN orders ON users.id=orders.user_id
            """)
            return cursor.fetchall()

    def get_data_orders_by_client(self, id_client):
        with self.connection.cursor() as cursor:
            cursor.execute("""
                SELECT 
                orders.id,
                products.prod_name,
                products.price,
                orders.quantity,
                CONCAT(users.name, ' ', users.surname) AS name,
                orders.order_date,
                orders.delivery_date,
                orders.status,
                orders.total_amount
                FROM users 
                JOIN orders ON users.id=orders.user_id
                JOIN products ON orders.product_id=products.id
                WHERE users.id=%s
            """, (id_client,))
            return cursor.fetchall()

    def add_new_client(self, name, surname, email):
        with self.connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO users(name, surname, role_id, email)
                VALUES (%s, %s, 2, %s)
            """, (name, surname, email))
            self.connection.commit()
            return True


    def load_for_comboBox(self):
        with self.connection.cursor() as cursor:
            cursor.execute("SELECT id, cat_name FROM prod_cat WHERE id=1 OR id=2")
            return cursor.fetchall()


    def load_prod_to_combobox(self):
        with self.connection.cursor() as cursor:
            cursor.execute("""SELECT 
            products.id,
            prod_cat.cat_name, 
            products.prod_name 
            FROM products JOIN prod_cat ON products.cat_id=prod_cat.id
           """)
            return cursor.fetchall()



    def add_new_flower(self, prod_name, cat_id, price, units):
        with self.connection.cursor() as cursor:
            cursor.execute("""
                INSERT INTO products(prod_name, cat_id, price, units) 
                VALUES (%s, %s, %s, %s)
            """, (prod_name, cat_id, price, units))
            self.connection.commit()
            return True


    def delete_client(self, client_id):
        with self.connection.cursor() as cursor:
            cursor.execute("""
                DELETE FROM users WHERE id = %s AND role_id = 2""",
                 (client_id,)
            )
            self.connection.commit()
            return True


    def delete_order(self, order_id):
        with self.connection.cursor() as cursor:
            cursor.execute("""
                DELETE FROM orders WHERE id=%s
            """, (order_id,)
        )
            self.connection.commit()
            return True


    def add_new_zakaz(self, get_user, get_pr, get_deliv_d, quantity):
        with self.connection.cursor() as cursor:
            cursor.execute("SELECT price FROM products WHERE id=%s", (get_pr,))
            product=cursor.fetchone()
            price=product['price']

            total_amount=float(price)*int(quantity) if price and quantity else 0
            cursor.execute("""
                INSERT INTO orders(
                user_id, product_id, 
                order_date, delivery_date, 
                status, total_amount, quantity) 
                VALUES (%s, %s, CURDATE(), %s, 'в обработке', %s, %s)""", (get_user, get_pr,  get_deliv_d, total_amount, quantity))

            self.connection.commit()
            return True

    def edit_zakaz(self, order_id, product_id, quantity, delivery_date):
        with self.connection.cursor() as cursor:
            # 1. получаем цену товара
            cursor.execute("SELECT price FROM products WHERE id = %s", (product_id,))
            product = cursor.fetchone()
            price = product['price'] if product else 0

            # 2. пересчитываем сумму
            total_amount = float(price) * int(quantity)

            # 3. обновляем заказ
            cursor.execute("""
                UPDATE orders
                SET product_id = %s,
                    delivery_date = %s,
                    quantity = %s,
                    total_amount = %s
                WHERE id = %s
            """, (product_id, delivery_date, quantity, total_amount, order_id))

            self.connection.commit()
            return True

    def get_product_id_by_order(self, order_id):
        """Получить product_id по ID заказа"""
        with self.connection.cursor() as cursor:
            cursor.execute("""
                SELECT product_id 
                FROM orders 
                WHERE id = %s
            """, (order_id,))
            result = cursor.fetchone()
            return result['product_id'] if result else None













