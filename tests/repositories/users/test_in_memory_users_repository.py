import pytest

from blog.exceptions import UserNotFoundException
from blog.person.name import Name
from blog.repositories.users.in_memory import InMemoryUsersRepository
from blog.user import User
from blog.uuid import UUID


def make_user(username: str = "ivan") -> User:
    return User(UUID.random(), username, Name("ivan", "ivanov"))


def test_it_saves_and_finds_user_by_uuid() -> None:
    repository = InMemoryUsersRepository()
    user = make_user()

    repository.save(user)

    assert repository.get(user.uuid) == user


def test_it_finds_user_by_username() -> None:
    repository = InMemoryUsersRepository()
    user = make_user("petr")

    repository.save(user)

    assert repository.get_by_username("petr") == user


def test_it_throws_an_exception_when_uuid_not_found() -> None:
    repository = InMemoryUsersRepository()
    uuid = UUID.random()

    # match — это regex, но текст "User not found: {uuid}" экранировать не нужно:
    # uuid состоит из hex-цифр и дефисов, а дефис вне [...] — обычный символ.
    with pytest.raises(UserNotFoundException, match=f"User not found: {uuid}"):
        repository.get(uuid)


def test_it_throws_an_exception_when_username_not_found() -> None:
    repository = InMemoryUsersRepository()

    # В тексте "User not found: nobody" нет спецсимволов regex, поэтому match
    # сработает как обычное сравнение подстроки — экранирование не нужно.
    with pytest.raises(UserNotFoundException, match="User not found: nobody"):
        repository.get_by_username("nobody")
