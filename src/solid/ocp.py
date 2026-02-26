from abc import ABC, abstractmethod


class DiscountStrategy(ABC):
    """Базовая стратегия скидки: система расширяется новыми классами без изменения текущих."""

    @abstractmethod
    def apply(self, amount: float) -> float:
        raise NotImplementedError


class NoDiscount(DiscountStrategy):
    def apply(self, amount: float) -> float:
        return amount


class StudentDiscount(DiscountStrategy):
    def apply(self, amount: float) -> float:
        return amount * 0.9


class VipDiscount(DiscountStrategy):
    def apply(self, amount: float) -> float:
        return amount * 0.8


class PriceCalculator:
    """Калькулятор не меняется при добавлении новых скидок."""

    def __init__(self, discount_strategy: DiscountStrategy) -> None:
        self.discount_strategy = discount_strategy

    def final_price(self, amount: float) -> float:
        return self.discount_strategy.apply(amount)
