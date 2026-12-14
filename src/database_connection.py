import os

import psycopg
from dotenv import load_dotenv

load_dotenv()


class DatabaseConfig:
    host = os.getenv("HOST")
    port = os.getenv("PORT")
    user = os.getenv("USER")
    dbname = os.getenv("DBNAME")
    password = os.getenv("PASSWORD")


class Connection:
    def __init__(self):
        self.connection = None

    def connect_to_db(self):
        self.connection = psycopg.connect(
            host=DatabaseConfig.host,
            port=DatabaseConfig.port,
            user=DatabaseConfig.user,
            dbname=DatabaseConfig.dbname,
            password=DatabaseConfig.password
        )
        return self.connection