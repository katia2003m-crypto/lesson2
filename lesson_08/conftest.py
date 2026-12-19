import os
import uuid

import pytest

from project_page import ProjectPage

BASE_URL = os.getenv("YOUGILE_BASE_URL", "https://ru.yougile.com")
TOKEN = os.getenv("YOUGILE_TOKEN")


@pytest.fixture(scope="session")
def project_page() -> ProjectPage:
    """Фикстура PageObject. Требует YOUGILE_TOKEN."""
    if not TOKEN:
        pytest.skip("Не задана переменная YOUGILE_TOKEN")
    return ProjectPage(BASE_URL, TOKEN)


@pytest.fixture
def unique_title() -> str:
    """Уникальное имя проекта для стабильности тестов."""
    return f"Test Project {uuid.uuid4().hex[:8]}"
