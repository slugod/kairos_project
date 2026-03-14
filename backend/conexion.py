import mysql.connector
from mysql.connector import Error


def get_connection():
    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="kairos_campeonato"
        )

        if connection.is_connected():
            print("Conectado a MySQL - kairos_campeonato")

        return connection

    except Error as e:
        print("Error conectando a MySQL:", e)
        return None