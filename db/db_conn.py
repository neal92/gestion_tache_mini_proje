import mysql.connector
from mysql.connector import Error
from mysql.connector import pooling

dbconfig = {
    "host": "localhost",
    "port": 3306,
    "user": "root",
    "password": "SV63xo!+25",
    "database": "gestion_taches"
}

try:
    pool = pooling.MySQLConnectionPool(pool_name="mypool", pool_size=5, **dbconfig)
except Error as e:
    print(f"Erreur lors de la création du pool : {e}")
    pool = None

def connexion():
    if pool is None:
        print("Pool non disponible")
        return None
    try:
        connexion = pool.get_connection()
        return connexion
    except Error as e:
        print(f'Erreur lors de la connexion : {e}')
        return None

if __name__ == "__main__":
    conn = connexion()
    if conn:
        print("Test OK : Connexion établie.")
        conn.close()
    else:
        print("Test KO : Connexion impossible.")
