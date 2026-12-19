from sqlalchemy import text


def _delete_teacher(engine, teacher_id: int) -> None:
    """Удаляет тестовую запись из БД."""
    with engine.begin() as conn:
        conn.execute(
            text("DELETE FROM teacher WHERE teacher_id = :id"),
            {"id": teacher_id},
        )


def test_create_teacher(engine, teacher_data) -> None:
    """Позитивный тест: добавление преподавателя."""
    tid = teacher_data["teacher_id"]
    email = teacher_data["email"]
    group_id = teacher_data["group_id"]

    try:
        with engine.begin() as conn:
            conn.execute(
                text(
                    "INSERT INTO teacher "
                    "(teacher_id, email, group_id) "
                    "VALUES (:id, :email, :group_id)"
                ),
                {"id": tid, "email": email, "group_id": group_id},
            )

        with engine.connect() as conn:
            row = conn.execute(
                text(
                    "SELECT teacher_id, email, group_id "
                    "FROM teacher WHERE teacher_id = :id"
                ),
                {"id": tid},
            ).one()

        assert row.teacher_id == tid
        assert row.email == email
        assert row.group_id == group_id
    finally:
        _delete_teacher(engine, tid)


def test_update_teacher(engine, teacher_data) -> None:
    """Позитивный тест: изменение преподавателя."""
    tid = teacher_data["teacher_id"]
    old_email = teacher_data["email"]
    group_id = teacher_data["group_id"]
    new_email = f"updated_{old_email}"

    try:
        with engine.begin() as conn:
            conn.execute(
                text(
                    "INSERT INTO teacher "
                    "(teacher_id, email, group_id) "
                    "VALUES (:id, :email, :group_id)"
                ),
                {"id": tid, "email": old_email, "group_id": group_id},
            )
            conn.execute(
                text(
                    "UPDATE teacher SET email = :email, group_id = :gid "
                    "WHERE teacher_id = :id"
                ),
                {"email": new_email, "gid": 202, "id": tid},
            )

        with engine.connect() as conn:
            row = conn.execute(
                text(
                    "SELECT email, group_id FROM teacher "
                    "WHERE teacher_id = :id"
                ),
                {"id": tid},
            ).one()

        assert row.email == new_email
        assert row.group_id == 202
    finally:
        _delete_teacher(engine, tid)


def test_delete_teacher(engine, teacher_data) -> None:
    """Позитивный тест: удаление преподавателя."""
    tid = teacher_data["teacher_id"]
    email = teacher_data["email"]
    group_id = teacher_data["group_id"]

    with engine.begin() as conn:
        conn.execute(
            text(
                "INSERT INTO teacher "
                "(teacher_id, email, group_id) "
                "VALUES (:id, :email, :group_id)"
            ),
            {"id": tid, "email": email, "group_id": group_id},
        )

    try:
        with engine.begin() as conn:
            conn.execute(
                text("DELETE FROM teacher WHERE teacher_id = :id"),
                {"id": tid},
            )

        with engine.connect() as conn:
            row = conn.execute(
                text(
                    "SELECT teacher_id FROM teacher "
                    "WHERE teacher_id = :id"
                ),
                {"id": tid},
            ).first()

        assert row is None
    finally:
        _delete_teacher(engine, tid)
