from collections import defaultdict
from app.models import SecurityEvent, Anomaly


class RuleBasedAnomalyDetector:
    def __init__(self) -> None:
        self.failed_logins: dict[str, int] = defaultdict(int)
        self.container_events: dict[str, int] = defaultdict(int)
        self.detected_anomalies: list[Anomaly] = []

    def analyze(self, event: SecurityEvent) -> list[Anomaly]:
        new_anomalies: list[Anomaly] = []

        if event.event_type == "login_failed":
            key = f"{event.user_id}:{event.source_ip}"
            self.failed_logins[key] += 1

            if self.failed_logins[key] == 3:
                anomaly = Anomaly(
                    anomaly_type="repeated_failed_logins",
                    severity="medium",
                    reason="Three failed login attempts detected from the same user and source IP.",
                    user_id=event.user_id,
                    source_ip=event.source_ip,
                    count=self.failed_logins[key],
                )
                new_anomalies.append(anomaly)

        if event.event_type in {
                                "privilege_escalation",
                                "container_shell_exec",
                                "sensitive_file_access",
                                "privileged_container_started",
                                "unexpected_process_execution",
                               }:
            anomaly = Anomaly(
                anomaly_type="suspicious_runtime_event",
                severity="high",
                reason=f"Suspicious runtime event detected: {event.event_type}.",
                user_id=event.user_id,
                source_ip=event.source_ip,
                container_id=event.container_id,
            )
            new_anomalies.append(anomaly)

        if event.container_id:
            self.container_events[event.container_id] += 1

            if self.container_events[event.container_id] == 10:
                anomaly = Anomaly(
                    anomaly_type="high_container_event_volume",
                    severity="medium",
                    reason="Unusual number of events detected for the same container.",
                    container_id=event.container_id,
                    count=self.container_events[event.container_id],
                )
                new_anomalies.append(anomaly)

        self.detected_anomalies.extend(new_anomalies)
        return new_anomalies

    def list_anomalies(self) -> list[Anomaly]:
        return self.detected_anomalies
