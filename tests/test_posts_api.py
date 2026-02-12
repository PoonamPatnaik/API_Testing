import pytest
from src.services.posts_service import PostsService
from data.test_data import INVALID_POST_IDS, VALID_POST_IDS


@pytest.fixture (scope="module")
def posts_service():
    return PostsService()


def test_get_all_posts_success(posts_service):
    response = posts_service.get_all_posts()

    assert response.status_code == 200
    data = response.json()

    assert isinstance(data, list)
    assert len(data) > 0

    first_post = data[0]
    assert "userId" in first_post
    assert "id" in first_post
    assert "title" in first_post
    assert "body" in first_post


@pytest.mark.parametrize("valid_id", VALID_POST_IDS)
def test_get_single_post_success(posts_service,valid_id):
    response = posts_service.get_post_by_id(valid_id)

    assert response.status_code == 200
    data = response.json()

    assert data["id"] == valid_id
    assert isinstance(data["title"], str)
    assert isinstance(data["body"], str)

@pytest.mark.parametrize("invalid_id", INVALID_POST_IDS)
def test_get_post_invalid_id_negative(posts_service,invalid_id):
    response = posts_service.get_post_by_id(invalid_id)

    # Negative scenario
    assert response.status_code == 404
