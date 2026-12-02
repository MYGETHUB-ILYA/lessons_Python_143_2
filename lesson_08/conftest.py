from faker import Faker
import pytest
from project_api import AuthApi, ProjectsApi

fake = Faker()

#  ---- ГЛОБАЛЬНЫЕ ПЕРЕМЕННЫЕ ----
BASE_URL = "https://yougile.com/api-v2"
LOGIN = "******************"
PASSWORD = "******************"
NAME_PROJECT = fake.sentence(nb_words=7).replace('.', '')
# NAME_PROJECT = "My Tests New Projects"


@pytest.fixture(scope="session")
def auth_api():
    return AuthApi(BASE_URL)


@pytest.fixture(scope="session")
def api_token(auth_api):
    assert LOGIN and PASSWORD

    all_company = auth_api.get_all_company(LOGIN, PASSWORD)
    if not all_company:
        return None

    selected_company = all_company[0]
    company_id = selected_company["id"]

    token = auth_api.get_token(LOGIN, PASSWORD, company_id)
    return token


@pytest.fixture
def projects_api(api_token):
    return ProjectsApi(BASE_URL, api_token)


@pytest.fixture
def created_project(projects_api):
    title = NAME_PROJECT
    project_response = projects_api.create_project(title=title, users={})
    yield {"id": project_response["id"], "title": title}
    # Delete
    projects_api.update_project(project_response["id"], {"deleted": True})
