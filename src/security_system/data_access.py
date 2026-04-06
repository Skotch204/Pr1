from __future__ import annotations

from typing import Dict, List

from .models import Incident, PatrolTask


class InMemorySecurityRepository:
    def __init__(self) -> None:
        self._incidents: Dict[int, Incident] = {}
        self._tasks: Dict[int, PatrolTask] = {}
        self._incident_seq = 1
        self._task_seq = 1

    def add_incident(self, title: str, location: str, priority: str) -> Incident:
        incident = Incident(
            incident_id=self._incident_seq,
            title=title,
            location=location,
            priority=priority.upper(),
        )
        self._incidents[self._incident_seq] = incident
        self._incident_seq += 1
        return incident

    def get_incident(self, incident_id: int) -> Incident | None:
        return self._incidents.get(incident_id)

    def list_incidents(self) -> List[Incident]:
        return list(self._incidents.values())

    def update_incident(self, incident: Incident) -> None:
        self._incidents[incident.incident_id] = incident

    def save_patrol_task(self, incident_id: int, team_name: str) -> PatrolTask:
        task = PatrolTask(
            task_id=self._task_seq,
            incident_id=incident_id,
            team_name=team_name,
        )
        self._tasks[self._task_seq] = task
        self._task_seq += 1
        return task

    def list_patrol_tasks(self) -> List[PatrolTask]:
        return list(self._tasks.values())
