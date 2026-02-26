from abc import ABC, abstractmethod


class Workable(ABC):
    """Маленький интерфейс только для работы."""

    @abstractmethod
    def work(self) -> str:
        raise NotImplementedError


class Eatable(ABC):
    """Отдельный интерфейс только для приёма пищи."""

    @abstractmethod
    def eat(self) -> str:
        raise NotImplementedError


class HumanWorker(Workable, Eatable):
    def work(self) -> str:
        return "Человек выполняет задачу"

    def eat(self) -> str:
        return "Человек обедает"


class RobotWorker(Workable):
    """Робот реализует только то, что ему нужно."""

    def work(self) -> str:
        return "Робот собирает детали"
