import json
from wsgiref.util import setup_testing_defaults

import pytest

# Побочный эффект импорта http_server: на уровне модуля выполняется
# sqlite3.connect(...) к настоящему файлу blog.sqlite и создаётся
# SqliteUsersRepository, а вместе с ним — действия в routes. Поэтому тест
# маршрутов, которые ходят в базу (/users/show, /users/create, /users/delete),
# не изолирован: он читает и изменяет реальный файл базы рядом с репозиторием.
# Способ изоляции: вынести создание соединения и таблицы routes в фабрику
# create_app(users_repository: UsersRepository) и передавать в тестах
# InMemoryUsersRepository — тогда маршруты не касаются настоящего файла.
import http_server
from blog.http.actions.action import Action
from blog.http.request import Request
from blog.http.response import Response


def make_environ(method: str = "GET", path: str = "/nothing") -> dict[str, object]:
    environ: dict[str, object] = {"REQUEST_METHOD": method, "PATH_INFO": path}
    setup_testing_defaults(environ)
    return environ


def test_it_returns_404_for_unknown_route() -> None:
    responses: list[tuple[str, list[tuple[str, str]]]] = []

    def start_response(status: str, headers: list[tuple[str, str]]) -> None:
        responses.append((status, headers))

    body = b"".join(http_server.application(make_environ(), start_response))

    status, headers = responses[0]
    assert status == "404 Not Found"
    assert ("Content-Type", "application/json; charset=utf-8") in headers
    assert json.loads(body) == {"success": False, "reason": "Route not found: GET /nothing"}


def test_it_returns_405_for_known_path_with_wrong_method() -> None:
    responses: list[tuple[str, list[tuple[str, str]]]] = []

    def start_response(status: str, headers: list[tuple[str, str]]) -> None:
        responses.append((status, headers))

    body = b"".join(http_server.application(make_environ("POST", "/users/show"), start_response))

    status, headers = responses[0]
    assert status == "405 Method Not Allowed"
    assert ("Allow", "GET") in headers
    assert json.loads(body) == {
        "success": False,
        "reason": "Method not allowed: POST /users/show",
    }


def test_it_returns_500_with_generic_text_when_action_raises(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    class BrokenAction(Action):
        def handle(self, request: Request) -> Response:
            raise RuntimeError("boom: secret detail")

    monkeypatch.setitem(http_server.routes, "GET", {"/broken": BrokenAction()})

    responses: list[tuple[str, list[tuple[str, str]]]] = []

    def start_response(status: str, headers: list[tuple[str, str]]) -> None:
        responses.append((status, headers))

    body = b"".join(http_server.application(make_environ("GET", "/broken"), start_response))

    status, _ = responses[0]
    assert status == "500 Internal Server Error"
    assert json.loads(body) == {"success": False, "reason": "Internal server error"}
    assert "boom: secret detail" in capsys.readouterr().out
