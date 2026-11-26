import sqlite3

from blog.exceptions import UserNotFoundException
from blog.person.name import Name
from blog.repositories.users.in_memory import InMemoryUsersRepository
from blog.repositories.users.interface import UserRepository
from blog.repositories.users.sqlite import SqliteUsersRepository
from blog.user import User
from blog.uuid import UUID
from init_db import create_schema


def check_repository(repo: UserRepository, label: str) -> None:
    user = User(UUID.random(), "ivan_delete", Name("Иван", "Иванов"))
    repo.save(user)
    assert repo.get(user.uuid) == user

    repo.delete(user.uuid)

    try:
        repo.get(user.uuid)
        raise AssertionError("Expected UserNotFoundException after delete")
    except UserNotFoundException as error:
        print(f"[{label}] get после delete: {error}")

    try:
        repo.delete(UUID.random())
        raise AssertionError("Expected UserNotFoundException for unknown UUID")
    except UserNotFoundException as error:
        print(f"[{label}] delete несуществующего: {error}")


if __name__ == "__main__":
    check_repository(InMemoryUsersRepository(), "InMemory")

    connection = sqlite3.connect(":memory:")
    create_schema(connection)
    check_repository(SqliteUsersRepository(connection), "Sqlite")
    connection.close()
