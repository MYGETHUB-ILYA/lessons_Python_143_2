from sqlalchemy import create_engine
from sqlalchemy.sql import text


class StudentTable:
    __scripts = {
        "select": text("SELECT * FROM student"),
        "format_select": text(
            "SELECT * FROM student WHERE format ='personal'"),
        "select_by_id": text(
            "SELECT * FROM student WHERE id = :student_id"),
        "create": text(
            "INSERT INTO student ("
            "id, level, format, teacher_id) "
            "VALUES (:id, :level, :format, :teacher_id)"),
        "update": text("UPDATE student SET format = :format WHERE id = :id"),
        "delete": text("DELETE FROM student WHERE id = :id")}

    def __init__(self, connection_string):
        self.__db = create_engine(connection_string)

    def get_students(self):
        return self.__db.execute(self.__scripts["select"]).fetchall()

    def get_personal_students(self):
        return self.__db.execute(self.__scripts["format_select"]).fetchall()

    def get_student_by_id(self, student_id):
        return self.__db.execute(
            (self.__scripts["select_by_id"]).params(
                student_id=student_id)).fetchall()

    def create_new_student(self, id, level, format, teacher_id):
        self.__db.execute(
            (self.__scripts["create"]),
            {"id": id, "level": level, "format": format,
             "teacher_id": teacher_id}
            )

    def change_text_data_row(self, id, format):
        self.__db.execute(
            (self.__scripts["update"]), {
                "id": id, "format": format})

    def delete_student_by_id(self, id):
        self.__db.execute((self.__scripts["delete"]), {"id": id})
