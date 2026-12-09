# Домашнее задание 5

Все проверки выполнялись в консоли Docker-контейнера (`make up-d`, `docker compose exec app …`).
Итог: **26 тестов passed**, `uvx ruff check .` и `uvx ruff format --check .` без замечаний.

## Задача 1

Новый файл `tests/repositories/users/test_in_memory_users_repository.py`, 4 теста,
структура Arrange–Act–Assert с пустыми строками между блоками, аннотации `-> None`.
Каждый тест по отдельности сломан временной правкой в `in_memory.py` и покраснел:

### 1. `test_it_saves_and_finds_user_by_uuid`

Поломка: `save` перестал сохранять (`self._users[user.uuid] = user` → `pass`).

```text
>       assert repository.get(user.uuid) == user
E       blog.exceptions.UserNotFoundException: User not found: f4aa97fa-7f0c-42f6-a420-187c93a48f14

blog/repositories/users/in_memory.py:16: UserNotFoundException
FAILED tests/repositories/users/test_in_memory_users_repository.py::test_it_saves_and_finds_user_by_uuid
1 failed in 0.50s
```

### 2. `test_it_finds_user_by_username`

Поломка: из `get_by_username` убран цикл поиска, метод всегда бросает исключение.

```text
>       assert repository.get_by_username("petr") == user
E       blog.exceptions.UserNotFoundException: User not found: petr

blog/repositories/users/in_memory.py:20: UserNotFoundException
FAILED tests/repositories/users/test_in_memory_users_repository.py::test_it_finds_user_by_username
1 failed in 0.52s
```

### 3. `test_it_throws_an_exception_when_uuid_not_found`

Поломка: текст сообщения в `get` заменён на «No such user».

```text
>       with pytest.raises(UserNotFoundException, match=f"User not found: {uuid}"):
E       AssertionError: Regex pattern did not match.
E         Expected regex: 'User not found: 31dddb86-5060-4799-8419-df55ad74e424'
E         Actual message: 'No such user'

FAILED tests/repositories/users/test_in_memory_users_repository.py::test_it_throws_an_exception_when_uuid_not_found
1 failed in 0.52s
```

### 4. `test_it_throws_an_exception_when_username_not_found`

Поломка: текст сообщения в `get_by_username` заменён на «No such user».

```text
>       with pytest.raises(UserNotFoundException, match="User not found: nobody"):
E       AssertionError: Regex pattern did not match.
E         Expected regex: 'User not found: nobody'
E         Actual message: 'No such user'

FAILED tests/repositories/users/test_in_memory_users_repository.py::test_it_throws_an_exception_when_username_not_found
1 failed in 0.50s
```

После возврата кода все тесты зелёные. Покрытие:

```text
$ pytest --cov=blog.repositories.users.in_memory --cov-report=term-missing
Name                                   Stmts   Miss  Cover   Missing
--------------------------------------------------------------------
blog/repositories/users/in_memory.py      18      0   100%
--------------------------------------------------------------------
TOTAL                                     18      0   100%
26 passed in 1.48s
```

## Задача 2. `Arguments.get(name, default=None)` (TDD)

Сначала написаны тесты, затем реализация. Красный запуск до реализации
(сигнатура ещё `def get(self, name: str):`):

```text
>       assert arguments.get("some_key", default="x") == "x"
E       TypeError: Arguments.get() got an unexpected keyword argument 'default'
tests/commands/test_arguments.py:48: TypeError

>       assert arguments.get("some_key", default="x") == "some_value"
E       TypeError: Arguments.get() got an unexpected keyword argument 'default'
tests/commands/test_arguments.py:54: TypeError

FAILED tests/commands/test_arguments.py::test_it_returns_default_when_argument_is_absent
FAILED tests/commands/test_arguments.py::test_it_returns_argument_value_instead_of_default
2 failed in 0.31s
```

Реализация: `def get(self, name: str, default: str | None = None) -> str | None:`
если аргумента нет и `default` задан, возвращается `default`; без `default`
по-прежнему `ArgumentException`. Прежние тесты остались зелёными.

Тесты задачи 2 (`tests/commands/test_arguments.py`):

- `test_it_throws_an_exception_when_argument_is_absent` — без `default` исключение (был раньше);
- `test_it_returns_default_when_argument_is_absent` — `get("some_key", default="x") == "x"`;
- `test_it_returns_argument_value_instead_of_default` — присутствующий аргумент важнее `default`;
- `test_it_keeps_zero_value_and_skips_empty_value_from_argv` — `from_argv(["n=0", "e="])`:
  `"0"` сохранён, пустое значение пропущено.

## Задача 3. Покрытие `blog/commands` — 100 %

```text
$ pytest --cov=blog.commands --cov-report=term-missing
Name                                   Stmts   Miss  Cover   Missing
--------------------------------------------------------------------
blog/commands/__init__.py                  0      0   100%
blog/commands/arguments.py                25      0   100%
blog/commands/create_user_command.py      20      0   100%
--------------------------------------------------------------------
TOTAL                                     45      0   100%
26 passed in 1.66s
```

Новая ветка `default` из задачи 2 покрыта тестами выше.

Тест «при дубликате пользователя ничего не сохраняется»:
`test_it_does_not_save_anything_when_user_already_exists` в
`tests/commands/test_create_user_command.py`. Для него написан собственный
тестовый двойник-шпион `DuplicateUserSpyRepository`: `save` записывает
пользователей в список `saved`, `get_by_username` возвращает существующего
пользователя (имитирует дубликат). Тест передаёт полный набор аргументов,
ожидает `CommandException("User already exists: Ivan")` и проверяет
`assert repository.saved == []`.

Двойник проверен мутацией: если в `CreateUserCommand.handle` переставить
`save` перед проверкой дубликата, тест краснеет:

```text
>       assert repository.saved == []
E       AssertionError: assert [User(uuid=UUID('b7066045-…'), username='Ivan', …)] == []
E         Left contains one more item: User(uuid=UUID('b7066045-df2c-445b-8d02-4ee4014dd454'), username='Ivan', name=Name(first_name='Ivan', last_name='Ivanov'))
```

(существующий тест на исключение при этом остаётся зелёным, он не проверяет
факт вызова `save`). После возврата кода все тесты зелёные.

**Строка, которую 100 % покрытие не защищает от ошибки:**
`UUID.random()` в `blog/commands/create_user_command.py:22` (внутри `save(User(...))`).
Покрытие гарантирует только то, что строка выполнилась, но не корректность её
результата: если заменить `UUID.random()` на константный UUID, все тесты
останутся зелёными, тк ни один тест не проверяет значение или уникальность uuid
сохранённого пользователя. Ошибка привела бы к перезаписи пользователей в репозитории,
а тесты бы её не поймали.

## Дополнительно

`tests/test_cli.py`: `test_it_returns_exit_code_1_when_no_arguments` запускает
`cli.py` как подпроцесс (`subprocess.run([sys.executable, "cli.py"], check=False, …)`)
без аргументов и проверяет `result.returncode == 1`.