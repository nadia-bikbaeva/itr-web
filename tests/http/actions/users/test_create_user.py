import json

from blog.http.actions.users.create_user import CreateUser
from blog.repositories.users.in_memory import InMemoryUsersRepository
from tests.http.helpers import make_request


def test_it_returns_error_response_if_username_is_a_number() -> None:
    action = CreateUser(InMemoryUsersRepository())

    response = action.handle(
        make_request(
            "POST",
            "/users/create",
            body={"username": 5, "first_name": "Ivan", "last_name": "Nikitin"},
        )
    )

    assert response.status == 400
    assert json.loads(response.body()) == {
        "success": False,
        "reason": "Field must be a string: username",
    }


def test_it_returns_error_response_if_username_is_a_list() -> None:
    action = CreateUser(InMemoryUsersRepository())

    response = action.handle(
        make_request(
            "POST",
            "/users/create",
            body={"username": ["a"], "first_name": "Ivan", "last_name": "Nikitin"},
        )
    )

    assert response.status == 400
    assert json.loads(response.body()) == {
        "success": False,
        "reason": "Field must be a string: username",
    }
