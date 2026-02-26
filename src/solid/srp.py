from dataclasses import dataclass


@dataclass
class User:
    """Сущность пользователя хранит только данные пользователя."""

    username: str
    email: str


class UserValidator:
    """Отвечает только за валидацию пользователя."""

    def validate(self, user: User) -> bool:
        # Проверяем, что имя не пустое и почта похожа на email.
        return bool(user.username.strip()) and "@" in user.email


class UserRepository:
    """Отвечает только за сохранение пользователя."""

    def save(self, user: User) -> None:
        # В учебном примере имитируем сохранение в базу данных.
        print(f"[SRP] Пользователь {user.username} сохранён")


class UserService:
    """Координирует работу валидатора и репозитория."""

    def __init__(self, validator: UserValidator, repository: UserRepository) -> None:
        self.validator = validator
        self.repository = repository

    def register(self, user: User) -> None:
        if not self.validator.validate(user):
            raise ValueError("Некорректные данные пользователя")
        self.repository.save(user)
