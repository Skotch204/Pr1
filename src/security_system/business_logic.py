from __future__ import annotations

from .data_access import InMemorySecurityRepository
from .models import Incident, PatrolTask


class SecurityService:
    def __init__(self, repository: InMemorySecurityRepository) -> None:
        self.repository = repository

    def report_incident(self, title: str, location: str, priority: str) -> Incident:
        if not title.strip():
            raise ValueError("Название инцидента не может быть пустым.")
        if not location.strip():
            raise ValueError("Локация не может быть пустой.")
        if priority.upper() not in {"LOW", "MEDIUM", "HIGH"}:
            raise ValueError("Приоритет должен быть LOW, MEDIUM или HIGH.")
        return self.repository.add_incident(title=title, location=location, priority=priority)

    def assign_patrol(self, incident_id: int, team_name: str) -> PatrolTask:
        incident = self.repository.get_incident(incident_id)
        if incident is None:
            raise ValueError("Инцидент не найден.")
        if not team_name.strip():
            raise ValueError("Название группы охраны не может быть пустым.")
        if incident.status == "RESOLVED":
            raise ValueError("Нельзя назначить патруль на закрытый инцидент.")
        incident.assigned_team = team_name
        incident.status = "IN_PROGRESS"
        self.repository.update_incident(incident)
        return self.repository.save_patrol_task(incident_id=incident_id, team_name=team_name)

    def resolve_incident(self, incident_id: int) -> Incident:
        incident = self.repository.get_incident(incident_id)
        if incident is None:
            raise ValueError("Инцидент не найден.")
        incident.status = "RESOLVED"
        self.repository.update_incident(incident)
        return incident

    def list_active_incidents(self) -> list[Incident]:
        return [incident for incident in self.repository.list_incidents() if incident.status != "RESOLVED"]

    def list_all_incidents(self) -> list[Incident]:
        return self.repository.list_incidents()
