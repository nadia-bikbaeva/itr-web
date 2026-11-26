from blog.person.name import Name
from blog.repositories.users.in_memory import InMemoryUsersRepository
from blog.repositories.users.interface import UserRepository
from blog.user import User
from blog.uuid import UUID


def create_sqlite_repository() -> UserRepository:
    import sqlite3

    from blog.repositories.users.sqlite import SqliteUsersRepository
    from init_db import create_schema

    connection = sqlite3.connect(":memory:")
    create_schema(connection)
    return SqliteUsersRepository(connection)


users_repository: UserRepository = InMemoryUsersRepository()
users_repository.save(User(UUID.random(), "ivan_1", Name("Иван", "Иванов")))
users_repository.save(User(UUID.random(), "maria_2", Name("Мария", "Петрова")))

print(users_repository.get_by_username("ivan_1"))
print(users_repository.get_by_username("maria_2"))

# Интерфейс UserRepository гарантирует, что любая его реализация предоставляет единый контракт
# (одинаковые сигнатуры методов save, get_by_username и др., а также выброс UserNotFoundException).
# Благодаря этому остальной код не зависит от способа хранения данных и подменяется в одной строке.
# users_repository: UserRepository = create_sqlite_repository()
