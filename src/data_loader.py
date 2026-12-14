class DataLoader:
    def __init__(self, connection, reader):
        self.connection = connection
        self.reader = reader

    def _load(self, file_path, query):
        rows = self.reader.read(file_path)
        with self.connection.cursor() as cursor:
            cursor.executemany(query, rows)

    def load_rooms(self, file_path):
        query = """
            INSERT INTO rooms (id, name) VALUES (%(id)s, %(name)s)
            ON CONFLICT (id) DO NOTHING
        """
        self._load(file_path, query)

    def load_students(self, file_path):
        query = """
            INSERT INTO students (id, birthday, name, sex, room)
            VALUES (%(id)s, %(birthday)s, %(name)s, %(sex)s, %(room)s)
            ON CONFLICT (id) DO NOTHING
        """
        self._load(file_path, query)

