from conftest import NAME_PROJECT

# Позитивные тесты


def test_create_project_positive(projects_api):
    title = NAME_PROJECT
    project = projects_api.create_project(title=title, users={})
    assert isinstance(project.get("id"), str)


def test_get_project_positive(projects_api, created_project):
    project_id = created_project["id"]

    maked_project = projects_api.get_project(project_id)
    assert maked_project["id"] == project_id
    assert "title" in maked_project
    assert isinstance(maked_project["title"], str)


def test_update_project_positive(projects_api, created_project):
    new_title = "New Updated Title"
    projects_api.update_project(created_project["id"], {"title": new_title})
    updated_project = projects_api.get_project(created_project["id"])
    assert updated_project["title"] == new_title

# Негативные тесты


def test_create_project_negative(projects_api):
    result = projects_api.create_project(title="", users={})
    assert result.get("status_code") == 400


def test_get_project_negative(projects_api):
    mistake_id = "00000000-0000-0000-0000-000000000000"
    result = projects_api.get_project(mistake_id)
    assert result.get("status_code") == 404


def test_update_project_negative(projects_api):
    mistake_id = "00000000-0000-0000-0000-000000000000"
    result = projects_api.update_project(mistake_id, {"title": "Name change"})
    assert result.get("status_code") == 404
