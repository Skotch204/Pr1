from dataclasses import dataclass


@dataclass
class Incident:
    incident_id: int
    title: str
    location: str
    priority: str
    status: str = "NEW"
    assigned_team: str | None = None


@dataclass
class PatrolTask:
    task_id: int
    incident_id: int
    team_name: str
    status: str = "ASSIGNED"
