from psycopg.rows import dict_row

ROOMS_WITH_STUDENT_COUNT = """
    SELECT 
        r.id, 
        r.name, 
        COUNT(s.id) AS students_count
    FROM 
        rooms r LEFT JOIN students s 
        ON s.room = r.id
    GROUP BY r.id
    ORDER BY r.id
"""

SMALLEST_AVERAGE_AGE = """
    SELECT 
        r.id, 
        r.name,
        ROUND(AVG(CURRENT_DATE - s.birthday::date) / 365.0, 2)::float AS average_age
    FROM rooms r
    JOIN students s ON s.room = r.id
    GROUP BY r.id
    ORDER BY AVG(CURRENT_DATE - s.birthday::date), r.id
    LIMIT 5
"""

LARGEST_AGE_DIFFERENCE = """ 
    SELECT 
        r.id, 
        r.name,
        EXTRACT(YEAR FROM age(MAX(s.birthday), MIN(s.birthday)))::int AS age_difference
    FROM 
        rooms r JOIN students s 
        ON s.room = r.id
    GROUP BY r.id
    ORDER BY MAX(s.birthday) - MIN(s.birthday) DESC, r.id
    LIMIT 5
"""

DIFFERENT_SEX_ROOMS = """
    SELECT 
        r.id, 
        r.name
    FROM 
        rooms r JOIN students s 
        ON s.room = r.id
    GROUP BY r.id
    HAVING COUNT(DISTINCT s.sex) > 1
    ORDER BY r.id
"""

REPORTS = {
    "rooms_with_student_count": ROOMS_WITH_STUDENT_COUNT,
    "smallest_average_age": SMALLEST_AVERAGE_AGE,
    "largest_age_difference": LARGEST_AGE_DIFFERENCE,
    "different_sex_rooms": DIFFERENT_SEX_ROOMS
}


class Report:
    def __init__(self, connection, reports=None):
        if reports is None:
            reports = REPORTS
        self.connection = connection
        self.reports = reports

    def fetch_all(self):
        with self.connection.cursor(row_factory=dict_row) as cursor:
            return {name: cursor.execute(query).fetchall() for name, query in self.reports.items()}
