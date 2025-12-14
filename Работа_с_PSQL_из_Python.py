import psycopg2

def create_db(conn):
    with conn.cursor() as cursor:
        cursor.execute("CREATE TABLE IF NOT EXISTS clients "
                       "(id Serial primary key, "
                       "first_name varchar(50) not null, "
                       "last_name varchar(50) not null,"
                       "email varchar(80) not null unique);")
        cursor.execute("CREATE TABLE IF NOT EXISTS clients_phone "
                       "(id serial primary key, "
                       "phone integer unique,"
                       "client_id integer not null references clients(id));")
        conn.commit()

def add_client(conn, first_name, last_name, email, phones=None):
    with conn.cursor() as cursor:
        data = [first_name, last_name, email]
        query = ("INSERT INTO clients(first_name, last_name, email) "
                       "VALUES (%s, %s, %s);")
        cursor.execute(query, data)
        conn.commit()

def add_phone(conn, client_id, phone):
    with conn.cursor() as cursor:
        data = [client_id, phone]
        query = ("INSERT INTO clients_phone(client_id, phone) "
                 "VALUES (%s, %s);")
        cursor.execute(query, data)
        conn.commit()

def change_client(conn, client_id, first_name=None, last_name=None, email=None, phones=None):
    with conn.cursor() as cursor:
        if first_name is not None:
            data = [first_name, client_id]
            query = ("UPDATE clients SET first_name = %s, "
                     "last_name = last_name, email = email "
                     "WHERE id = %s;")
            cursor.execute(query, data)
            conn.commit()
        if last_name is not None:
            data = [last_name, client_id]
            query = ("UPDATE clients SET last_name = %s "
                     "WHERE id = %s;")
            cursor.execute(query, data)
            conn.commit()
        if email is not None:
            data = [email, client_id]
            query = ("UPDATE clients SET email = %s "
                     "WHERE id = %s;")
            cursor.execute(query, data)
            conn.commit()

def delete_phone(conn, client_id, phone):
    with conn.cursor() as cursor:
        data = [client_id, phone]
        query = ("DELETE FROM clients_phone "
                 "WHERE client_id = %s AND phone = %s;")
        cursor.execute(query, data)
        conn.commit()

def delete_client(conn, client_id):
    with conn.cursor() as cursor:
        data = [client_id]
        query = ("DELETE FROM clients_phone "
                 "WHERE client_id = %s;")
        cursor.execute(query, data)
        query = ("DELETE FROM clients "
                 "WHERE id = %s;")
        cursor.execute(query, data)
        conn.commit()

def find_client(conn, first_name=None, last_name=None, email=None, phone=None):
    with conn.cursor() as cursor:
        if first_name is not None:
            data = [first_name]
            query = ("SELECT id FROM clients "
                     "WHERE first_name = %s;")
            cursor.execute(query, data)
            id = cursor.fetchall()
            for i in id:
                data = [i[0]]
                query = ("SELECT * FROM clients "
                         "WHERE id = %s;")
                cursor.execute(query, data)
                print(cursor.fetchone())
                query = ("SELECT phone FROM clients_phone "
                         "WHERE client_id = %s;")
                cursor.execute(query, data)
                print(cursor.fetchall())
                conn.commit()
        conn.commit()





with psycopg2.connect(database="clients_db", user="postgres", password="157953") as conn:
    # create_db(conn)
    # add_client(conn, "Фамилия 1", "Имя 1", "email 8")
    # add_client(conn, "Фамилия 1", "Имя 2", "email 9")
    # add_client(conn, "Фамилия 1", "Имя 3", "email 10")
    # add_client(conn, "Фамилия 4", "Имя 4", "email 4")
    # add_client(conn, "Фамилия 5", "Имя 5", "email 5")
    # add_phone(conn,6, 8926)
    # add_phone(conn, 6, 8927)
    # add_phone(conn, 7, 8928)
    # add_phone(conn, 4, 8924)
    # add_phone(conn, 1, 8925)
    # change_client(conn,1, "Фамилия 1изм")
    # change_client(conn, 2, last_name="Имя 2изм")
    # change_client(conn, 3, email="email 3изм")
    # change_client(conn, 4, first_name="Фамилия 4изм", last_name="Имя 4изм", email="email 4изм")
    # delete_phone(conn, client_id= 1, phone= 8925)
    # delete_client(conn, 1)
    find_client(conn, first_name="Фамилия 1")





conn.close()