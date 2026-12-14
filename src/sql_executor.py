from pathlib import Path


class SQLExecutor:
    def __init__(self, connection):
        self.connection = connection

    def execute(self, query_name):
        query = (Path("sql") / query_name).read_text(encoding="utf-8")
        with self.connection.cursor() as cursor:
            cursor.execute(query)
