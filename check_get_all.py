import sqlite3

from blog.person.name import Name
from blog.repositories.users.in_memory import InMemoryUsersRepository
from blog.repositories.users.interface import UserRepository
from blog.repositories.users.sqlite import SqliteUsersRepository
from blog.user import User
from blog.uuid import UUID
from init_db import create_schema


def check_get_all(repo: UserRepository, label: str) -> None:
    assert repo.get_all() == []

    user_1 = User(UUID.random(), "user_1", Name("Иван", "Иванов"))
    user_2 = User(UUID.random(), "user_2", Name("Анна", "Смирнова"))
    repo.save(user_1)
    repo.save(user_2)

    all_users = repo.get_all()
    assert all_users == [user_1, user_2]

    all_users.clear()
    assert len(repo.get_all()) == 2
    print(f"[{label}] get_all: {repo.get_all()}")


if __name__ == "__main__":
    check_get_all(InMemoryUsersRepository(), "InMemory")

    connection = sqlite3.connect(":memory:")
    create_schema(connection)
    check_get_all(SqliteUsersRepository(connection), "Sqlite")
    connection.close()
