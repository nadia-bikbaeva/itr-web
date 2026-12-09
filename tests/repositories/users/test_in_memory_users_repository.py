import pytest

from blog.exceptions import UserNotFoundException
from blog.person.name import Name
from blog.repositories.users.in_memory import InMemoryUsersRepository
from blog.user import User
from blog.uuid import UUID


def make_user(username: str = "ivan") -> User:
    return User(UUID.random(), username, Name("Ivan", "Nikitin"))


def test_it_deletes_user() -> None:
    repository = InMemoryUsersRepository()
    user = make_user()
    repository.save(user)

    repository.delete(user.uuid)

    with pytest.raises(UserNotFoundException, match=f"User not found: {user.username}"):
        repository.get_by_username(user.username)


def test_it_throws_an_exception_when_deleting_missing_user() -> None:
    repository = InMemoryUsersRepository()
    uuid = UUID.random()

    with pytest.raises(UserNotFoundException, match=f"User not found: {uuid}"):
        repository.delete(uuid)
