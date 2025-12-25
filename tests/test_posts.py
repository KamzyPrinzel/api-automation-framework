import allure
from services.posts_services import PostService

@allure.feature("Posts API")
@allure.story("Post Management")
def test_get_post():
    service = PostService()
    response = service.get_post()

    assert response.status_code == 200
    assert len(response.json()) > 0

@allure.story("Create Post")
def test_create_post(base_headers):
    service = PostService()
    response = service.create_post(
        "QA API Automation",
        "This is a simple test for post creation using automation",
        1,
        base_headers
    )

    assert response.status_code == 201
    assert response.json()["title"] == "QA API Automation"

@allure.story("Update Post")
def test_update_post(base_headers):
    service = PostService()
    response = service.update_post(
        1,
        "API Automation",
        base_headers
        )

    assert response.status_code == 200
    assert response.json()["title"] == "API Automation"

@allure.story("Delete Post")
def test_delete_post():
    service = PostService()
    response = service.delete_post(1)

    assert response.status_code == 200
