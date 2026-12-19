import requests


class ProjectPage:
    """PageObject для работы с API проектов YouGile."""

    def __init__(self, base_url: str, token: str) -> None:
        self.base_url = base_url.rstrip("/")
        self.headers = {
            "Authorization": f"Bearer {token.strip()}",
            "Content-Type": "application/json",
        }

    def create_project(self, title: str) -> requests.Response:
        """POST /api-v2/projects — создание проекта."""
        url = f"{self.base_url}/api-v2/projects"
        return requests.post(
            url,
            json={"title": title},
            headers=self.headers,
            timeout=10,
        )

    def update_project(
        self, project_id: str, title: str
    ) -> requests.Response:
        """PUT /api-v2/projects/{id} — изменение проекта."""
        url = f"{self.base_url}/api-v2/projects/{project_id}"
        return requests.put(
            url,
            json={"title": title},
            headers=self.headers,
            timeout=10,
        )

    def get_project(self, project_id: str) -> requests.Response:
        """GET /api-v2/projects/{id} — получение проекта."""
        url = f"{self.base_url}/api-v2/projects/{project_id}"
        return requests.get(url, headers=self.headers, timeout=10)
