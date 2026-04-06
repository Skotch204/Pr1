from __future__ import annotations

from .business_logic import SecurityService


class ConsoleUI:
    def __init__(self, service: SecurityService) -> None:
        self.service = service

    def run(self) -> None:
        self._print_banner()
        while True:
            self.show_menu()
            choice = input("Введите номер действия: ").strip()

            if choice == "1":
                self._report_incident()
            elif choice == "2":
                self._assign_patrol()
            elif choice == "3":
                self._resolve_incident()
            elif choice == "4":
                self._show_active_incidents()
            elif choice == "5":
                self._show_all_incidents()
            elif choice == "0":
                print("\nЗавершение работы.\n")
                return
            else:
                self._print_error("Неизвестная команда. Выберите пункт из меню.")

    @staticmethod
    def _print_banner() -> None:
        print("=" * 64)
        print(" СИСТЕМА БЕЗОПАСНОСТИ ЖИЛОГО КОМПЛЕКСА ".center(64, "="))
        print("=" * 64)
        print()

    @staticmethod
    def show_menu() -> None:
        print("Главное меню")
        print("  1. Зарегистрировать инцидент")
        print("  2. Назначить патруль")
        print("  3. Закрыть инцидент")
        print("  4. Показать активные инциденты")
        print("  5. Показать все инциденты")
        print("  0. Выход")

    def _report_incident(self) -> None:
        print("\n[Регистрация инцидента]")
        title = input("Краткое описание: ").strip()
        location = input("Локация: ").strip()
        priority = input("Приоритет (LOW / MEDIUM / HIGH): ").strip()
        try:
            incident = self.service.report_incident(title, location, priority)
            print(
                f"\nИнцидент успешно создан.\n"
                f"ID: {incident.incident_id}\n"
                f"Статус: {incident.status}\n"
            )
        except ValueError as exc:
            self._print_error(str(exc))

    def _assign_patrol(self) -> None:
        print("\n[Назначение патруля]")
        try:
            incident_id = int(input("ID инцидента: ").strip())
            team_name = input("Название группы охраны: ").strip()
            task = self.service.assign_patrol(incident_id, team_name)
            print(
                f"\nПатруль назначен.\n"
                f"ID задачи: {task.task_id}\n"
                f"ID инцидента: {task.incident_id}\n"
                f"Группа: {task.team_name}\n"
            )
        except ValueError as exc:
            self._print_error(str(exc))

    def _resolve_incident(self) -> None:
        print("\n[Закрытие инцидента]")
        try:
            incident_id = int(input("ID инцидента: ").strip())
            incident = self.service.resolve_incident(incident_id)
            print(
                f"\nИнцидент закрыт.\n"
                f"ID: {incident.incident_id}\n"
                f"Финальный статус: {incident.status}\n"
            )
        except ValueError as exc:
            self._print_error(str(exc))

    def _show_active_incidents(self) -> None:
        incidents = self.service.list_active_incidents()
        self._print_incidents(incidents, "Активные инциденты")

    def _show_all_incidents(self) -> None:
        incidents = self.service.list_all_incidents()
        self._print_incidents(incidents, "Все инциденты")

    @staticmethod
    def _print_incidents(incidents, header: str) -> None:
        print(f"\n[{header}]")
        if not incidents:
            print("Список пуст.\n")
            return

        print("-" * 64)
        for incident in incidents:
            assigned_team = incident.assigned_team or "не назначена"
            print(f"ID:         {incident.incident_id}")
            print(f"Событие:    {incident.title}")
            print(f"Локация:    {incident.location}")
            print(f"Приоритет:  {incident.priority}")
            print(f"Статус:     {incident.status}")
            print(f"Патруль:    {assigned_team}")
            print("-" * 64)
        print()

    @staticmethod
    def _print_error(message: str) -> None:
        print(f"\nОшибка: {message}\n")
