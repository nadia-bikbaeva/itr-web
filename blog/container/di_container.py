import inspect
from typing import Any, get_type_hints
from blog.exceptions import CircularDependencyException, NotFoundException


class DIContainer:
    def __init__(self) -> None:
        self._resolves: dict[type, Any] = {}
        self._resolving: list[type] = []

    def bind(self, type_: type, resolver: type | object) -> None:
        self._resolves[type_] = resolver

    def singleton[T](self, type_: type[T], cls: type[T]) -> None:
        """Привязывает тип к единственному объекту, собранному из cls."""
        self.bind(type_, self.get(cls))

    def get[T](self, type_: type[T]) -> T:
        if type_ in self._resolving:
            chain = " -> ".join(t.__qualname__ for t in [*self._resolving, type_])
            raise CircularDependencyException(f"Circular dependency: {chain}")

        self._resolving.append(type_)
        try:
            if type_ in self._resolves:
                resolver = self._resolves[type_]
                if isinstance(resolver, type):
                    return self.get(resolver)
                return resolver

            if not self._can_create(type_):
                raise NotFoundException(f"Cannot resolve type: {self._type_name(type_)}")

            constructor = type_.__init__
            if constructor is object.__init__:
                return type_()

            if not inspect.isfunction(constructor):
                # нативный конструктор (например sqlite3.Connection) имеет сигнатуру (*args, **kwargs)
                raise NotFoundException(f"Cannot resolve type: {self._type_name(type_)}")

            hints = get_type_hints(constructor)
            arguments: dict[str, Any] = {}

            for name, parameter in inspect.signature(constructor).parameters.items():
                if name == "self" or parameter.kind in (
                    parameter.VAR_POSITIONAL,
                    parameter.VAR_KEYWORD,
                ):
                    continue

                if name not in hints:
                    raise NotFoundException(
                        f"Cannot resolve parameter without type hint: {type_.__qualname__}.{name}"
                    )

                try:
                    arguments[name] = self.get(hints[name])
                except CircularDependencyException:
                    # цикл — ошибка конфигурации, дефолт не должен её маскировать
                    raise
                except NotFoundException:
                    if parameter.default is parameter.empty:
                        raise

            return type_(**arguments)
        finally:
            self._resolving.pop()

    def has(self, type_: type) -> bool:
        try:
            self.get(type_)
        except NotFoundException:
            return False
        return True

    @staticmethod
    def _can_create(type_: object) -> bool:
        return (
            isinstance(type_, type)
            and type_.__module__ != "builtins"
            and not inspect.isabstract(type_)
        )

    @staticmethod
    def _type_name(type_: object) -> str:
        if isinstance(type_, type):
            return f"{type_.__module__}.{type_.__qualname__}"
        return repr(type_)
