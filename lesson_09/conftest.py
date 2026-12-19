import os
import uuid

import pytest
from sqlalchemy import create_engine

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg2://postgres:postgres@127.0.0.1:5432/postgres",
)


@pytest.fixture(scope="session")
def engine():
    """Подключение к локальной PostgreSQL."""
    eng = create_engine(DATABASE_URL)
    yield eng
    eng.dispose()


@pytest.fixture
def teacher_data():
    """Уникальные данные преподавателя для каждого теста."""
    suffix = uuid.uuid4().hex[:8]
    teacher_id = uuid.uuid4().int % 10_000_000 + 100_000
    return {
        "teacher_id": teacher_id,
        "email": f"teacher_{suffix}@example.com",
        "group_id": 101,
    }
