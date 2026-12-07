from StudentTable import StudentTable


db = StudentTable("postgresql://postgres:postgres@localhost:5432/mydatabase")

# все записи в таблице student


def test_get_all_students():
    db_result = db.get_students()
    assert len(db_result) > 0
    # print(f"Всего записей в базе = {len(db_result)}")  # = 1673

# все записи в таблице student format personal


def test_get_all_personal_students():
    db_result_personal = db.get_personal_students()
    db_result_all = db.get_students()
    assert len(db_result_personal) > 0
    assert len(db_result_all) - len(db_result_personal) != 0
    # print(f"Всего записей формат персональный в базе =
    # {len(db_result_personal)}")  # = 1003

# запись по id


def test_get_student_by_id():
    db_result = db.get_students()
    numb_id = 4378
    expected_student = next(i for i in db_result if i['id'] == numb_id)
    select_student = db.get_student_by_id(numb_id)
    assert select_student[0] == expected_student, "Студента с таким id нет"


def test_create_new_student():
    new_id = 9191919
    new_level = 'НАЧИНАЮЩИЙ'
    new_format = 'personal'
    new_teacher = 9999

    db.create_new_student(new_id, new_level, new_format, new_teacher)

    student = db.get_student_by_id(new_id)
    assert len(student) > 0, "Запись не создана"
    assert student[0]['id'] == new_id

    db.delete_student_by_id(new_id)


def test_change_text_data_row():
    new_id = 7777771
    new_level = 'Опытный'
    new_format = 'group'
    new_teacher = 555

    db.create_new_student(new_id, new_level, new_format, new_teacher)
    # student_before = db.get_student_by_id(new_id)
    # print("До: ", student_before)

    new_format_2 = 'Personal'
    db.change_text_data_row(new_id, new_format_2)

    student_after = db.get_student_by_id(new_id)
    # print("После: ", student_after)

    assert student_after[0]['format'] == new_format_2

    db.delete_student_by_id(new_id)

    student_deleted = db.get_student_by_id(new_id)
    # print("После удаления:", student_deleted)
    assert len(student_deleted) == 0, "Запись не была удалена"


def test_delete_student_by_id():
    new_id = 1234321
    new_level = 'Почти Продвинутый'
    new_format = 'group'
    new_teacher = 343

    db.create_new_student(new_id, new_level, new_format, new_teacher)

    student_before = db.get_student_by_id(new_id)
    # print("До :", student_before)
    assert len(student_before) > 0, "Запись не создана"

    db.delete_student_by_id(new_id)

    student_after = db.get_student_by_id(new_id)
    # print("После :", student_after)
    assert len(student_after) == 0, "Запись не удалена"
