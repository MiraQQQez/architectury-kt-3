from abc import ABC, abstractmethod


class Notifier(ABC):
    """Абстракция уведомления, а не конкретная реализация."""

    @abstractmethod
    def send(self, message: str) -> None:
        raise NotImplementedError


class EmailNotifier(Notifier):
    def send(self, message: str) -> None:
        print(f"[DIP][Email] {message}")


class SmsNotifier(Notifier):
    def send(self, message: str) -> None:
        print(f"[DIP][SMS] {message}")


class AlertService:
    """Высокоуровневый модуль зависит от абстракции Notifier."""

    def __init__(self, notifier: Notifier) -> None:
        self.notifier = notifier

    def send_alert(self, text: str) -> None:
        self.notifier.send(text)
