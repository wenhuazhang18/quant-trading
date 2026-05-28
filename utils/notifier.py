"""Notification sender (Feishu webhook)."""

import requests
from loguru import logger


class Notifier:
    """Send trading alerts to Feishu via webhook."""

    def __init__(self, webhook_url: str | None = None):
        self.webhook_url = webhook_url

    def send(self, message: str):
        if not self.webhook_url:
            logger.info(f"[NOTIFY] {message}")
            return
        payload = {"msg_type": "text", "content": {"text": message}}
        try:
            resp = requests.post(self.webhook_url, json=payload, timeout=10)
            resp.raise_for_status()
            logger.info("Notification sent to Feishu")
        except Exception as e:
            logger.error(f"Failed to send notification: {e}")
