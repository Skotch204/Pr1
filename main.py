from src.security_system import ConsoleUI, InMemorySecurityRepository, SecurityService


def main() -> None:
    repository = InMemorySecurityRepository()
    service = SecurityService(repository)
    ui = ConsoleUI(service)
    ui.run()


if __name__ == "__main__":
    main()
