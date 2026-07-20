import json
import os
from datetime import datetime, timezone
from typing import Any

import boto3


class S3EventLogger:
    def __init__(self) -> None:
        self.bucket_name = os.getenv("S3_BUCKET_NAME")
        self.s3_client = boto3.client("s3") if self.bucket_name else None

    def is_enabled(self) -> bool:
        return self.bucket_name is not None and self.s3_client is not None

    def export_events(self, events: list[Any]) -> dict:
        if not self.is_enabled():
            return {
                "exported": False,
                "reason": "S3_BUCKET_NAME environment variable is not configured",
            }

        timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H-%M-%SZ")
        key = f"security-events/events-{timestamp}.json"

        payload = []
        for event in events:
            if hasattr(event, "model_dump"):
                payload.append(event.model_dump(mode="json"))
            else:
                payload.append(event)

        self.s3_client.put_object(
            Bucket=self.bucket_name,
            Key=key,
            Body=json.dumps(payload, indent=2),
            ContentType="application/json",
        )

        return {
            "exported": True,
            "bucket": self.bucket_name,
            "key": key,
            "event_count": len(payload),
        }