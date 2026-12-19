from project_page import ProjectPage


def test_create_project_positive(
    project_page: ProjectPage, unique_title: str
) -> None:
    """Позитивный тест: создание проекта."""
    response = project_page.create_project(unique_title)
    assert response.status_code in (200, 201), response.text
    data = response.json()
    assert "id" in data


def test_create_project_negative(
    project_page: ProjectPage,
) -> None:
    """Негативный тест: создание проекта с пустым title."""
    response = project_page.create_project("")
    assert response.status_code in (400, 422), response.text


def test_update_project_positive(
    project_page: ProjectPage, unique_title: str
) -> None:
    """Позитивный тест: обновление названия проекта."""
    created = project_page.create_project(unique_title)
    assert created.status_code in (200, 201), created.text
    project_id = created.json()["id"]

    new_title = f"{unique_title} updated"
    updated = project_page.update_project(project_id, new_title)
    assert updated.status_code == 200, updated.text

    fetched = project_page.get_project(project_id)
    assert fetched.status_code == 200, fetched.text
    assert fetched.json().get("title") == new_title


def test_update_project_negative(
    project_page: ProjectPage,
) -> None:
    """Негативный тест: обновление несуществующего проекта."""
    fake_id = "00000000-0000-0000-0000-000000000000"
    response = project_page.update_project(fake_id, "New Title")
    assert response.status_code in (400, 404), response.text


def test_get_project_positive(
    project_page: ProjectPage, unique_title: str
) -> None:
    """Позитивный тест: получение созданного проекта."""
    created = project_page.create_project(unique_title)
    assert created.status_code in (200, 201), created.text
    project_id = created.json()["id"]

    response = project_page.get_project(project_id)
    assert response.status_code == 200, response.text
    data = response.json()
    assert data.get("id") == project_id
    assert data.get("title") == unique_title


def test_get_project_negative(
    project_page: ProjectPage,
) -> None:
    """Негативный тест: получение несуществующего проекта."""
    fake_id = "00000000-0000-0000-0000-000000000000"
    response = project_page.get_project(fake_id)
    assert response.status_code in (400, 404), response.text
