#!/usr/bin/env python3
"""
Test script to send a sample webhook payload to the AWX Report Viewer
This simulates what AWX would send when a job completes.
"""

import requests
import json
from datetime import datetime, timedelta

# Sample successful job payload
successful_job = {
    "id": 101,
    "name": "Deploy Production Web Servers",
    "status": "successful",
    "created": "2025-01-15T10:00:00Z",
    "started": "2025-01-15T10:00:05Z",
    "finished": "2025-01-15T10:05:30Z",
    "elapsed": 325.5,
    "playbook": "deploy_webservers.yml",
    "inventory": "Production",
    "limit": "webservers",
    "url": "https://awx.example.com/#/jobs/playbook/101",
    "host_status_counts": {
        "ok": 8,
        "changed": 5,
        "failures": 0,
        "dark": 0
    }
}

# Sample failed job payload
failed_job = {
    "id": 102,
    "name": "Update Database Servers",
    "status": "failed",
    "created": "2025-01-15T11:00:00Z",
    "started": "2025-01-15T11:00:10Z",
    "finished": "2025-01-15T11:02:45Z",
    "elapsed": 155.0,
    "playbook": "update_database.yml",
    "inventory": "Production",
    "limit": "db-servers",
    "url": "https://awx.example.com/#/jobs/playbook/102",
    "host_status_counts": {
        "ok": 2,
        "changed": 1,
        "failures": 2,
        "dark": 1
    }
}

# Sample mixed results job
mixed_job = {
    "id": 103,
    "name": "System Updates - All Servers",
    "status": "successful",
    "created": "2025-01-15T12:00:00Z",
    "started": "2025-01-15T12:00:15Z",
    "finished": "2025-01-15T12:15:00Z",
    "elapsed": 885.0,
    "playbook": "system_updates.yml",
    "inventory": "All Servers",
    "limit": None,
    "url": "https://awx.example.com/#/jobs/playbook/103",
    "host_status_counts": {
        "ok": 25,
        "changed": 18,
        "failures": 0,
        "dark": 0
    }
}


def send_webhook(payload, base_url="http://localhost:8000"):
    """Send webhook payload to the service"""
    webhook_url = f"{base_url}/webhook"

    try:
        response = requests.post(webhook_url, json=payload)
        response.raise_for_status()

        print(f"✓ Successfully sent webhook for job {payload['id']}: {payload['name']}")
        print(f"  Status: {response.status_code}")
        print(f"  Response: {response.json()}")
        print(f"  View at: {base_url}{response.json().get('report_url')}")
        print()

    except requests.exceptions.ConnectionError:
        print(f"✗ Error: Could not connect to {webhook_url}")
        print(f"  Make sure the service is running (docker-compose up)")
        return False
    except requests.exceptions.HTTPError as e:
        print(f"✗ HTTP Error: {e}")
        print(f"  Response: {e.response.text}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False

    return True


def main():
    print("=" * 60)
    print("AWX Report Viewer - Webhook Test Script")
    print("=" * 60)
    print()

    base_url = "http://localhost:8000"

    # Test health endpoint first
    try:
        health = requests.get(f"{base_url}/health")
        health.raise_for_status()
        print(f"✓ Service is healthy: {health.json()}")
        print()
    except:
        print(f"✗ Service is not responding at {base_url}")
        print("  Please start the service with: docker-compose up -d")
        return

    # Send test payloads
    print("Sending test webhooks...")
    print("-" * 60)
    print()

    send_webhook(successful_job, base_url)
    send_webhook(failed_job, base_url)
    send_webhook(mixed_job, base_url)

    print("-" * 60)
    print(f"\nView the dashboard at: {base_url}/")
    print()


if __name__ == "__main__":
    main()
