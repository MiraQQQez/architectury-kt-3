from abc import ABC, abstractmethod


class Bird(ABC):
    """Любая птица умеет издавать звук."""

    @abstractmethod
    def make_sound(self) -> str:
        raise NotImplementedError


class FlyingBird(Bird):
    """Подтип для птиц, которые действительно летают."""

    @abstractmethod
    def fly(self) -> str:
        raise NotImplementedError


class Sparrow(FlyingBird):
    def make_sound(self) -> str:
        return "чирик"

    def fly(self) -> str:
        return "Воробей летит"


class Penguin(Bird):
    """Пингвин не обязан реализовывать fly, что предотвращает нарушение LSP."""

    def make_sound(self) -> str:
        return "кряк"


def describe_bird(bird: Bird) -> str:
    # Функция работает с любым объектом Bird без неожиданных поломок.
    return f"Птица говорит: {bird.make_sound()}"
