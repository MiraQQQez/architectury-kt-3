from solid.dip import AlertService, EmailNotifier, SmsNotifier
from solid.isp import HumanWorker, RobotWorker
from solid.lsp import Penguin, Sparrow, describe_bird
from solid.ocp import PriceCalculator, StudentDiscount, VipDiscount
from solid.srp import User, UserRepository, UserService, UserValidator


def run_srp() -> None:
    print("\n=== SRP ===")
    service = UserService(UserValidator(), UserRepository())
    service.register(User(username="igor", email="igor@example.com"))


def run_ocp() -> None:
    print("\n=== OCP ===")
    amount = 1000.0
    student_price = PriceCalculator(StudentDiscount()).final_price(amount)
    vip_price = PriceCalculator(VipDiscount()).final_price(amount)
    print(f"Цена для студента: {student_price}")
    print(f"Цена для VIP: {vip_price}")


def run_lsp() -> None:
    print("\n=== LSP ===")
    birds = [Sparrow(), Penguin()]
    for bird in birds:
        print(describe_bird(bird))


def run_isp() -> None:
    print("\n=== ISP ===")
    human = HumanWorker()
    robot = RobotWorker()
    print(human.work())
    print(human.eat())
    print(robot.work())


def run_dip() -> None:
    print("\n=== DIP ===")
    email_alert = AlertService(EmailNotifier())
    sms_alert = AlertService(SmsNotifier())
    email_alert.send_alert("Сервер перезапущен")
    sms_alert.send_alert("Проверка безопасности завершена")


def main() -> None:
    run_srp()
    run_ocp()
    run_lsp()
    run_isp()
    run_dip()


if __name__ == "__main__":
    main()
