from typing import Dict, Any, List
from datetime import datetime
from dateutil import parser as date_parser


class ReportProcessor:
    """Process AWX webhook data into user-friendly report data"""

    @staticmethod
    def parse_date(date_string: str) -> datetime:
        """Parse ISO date string to datetime"""
        if not date_string:
            return None
        try:
            return date_parser.parse(date_string)
        except:
            return None

    @staticmethod
    def process_webhook_data(payload: Dict[str, Any]) -> Dict[str, Any]:
        """
        Transform AWX webhook payload into structured report data

        AWX webhook typically includes:
        - Job metadata (id, name, status, etc.)
        - Timing information
        - Results summary
        """
        # Extract basic job info
        job_data = {
            "job_id": payload.get("id"),
            "job_name": payload.get("name", "Unknown Job"),
            "status": payload.get("status", "unknown"),
            "playbook": payload.get("playbook"),
            "inventory": payload.get("inventory"),
            "limit": payload.get("limit"),
            "awx_url": payload.get("url"),
        }

        # Parse dates
        job_data["created_at"] = ReportProcessor.parse_date(payload.get("created"))
        job_data["started_at"] = ReportProcessor.parse_date(payload.get("started"))
        job_data["finished_at"] = ReportProcessor.parse_date(payload.get("finished"))
        job_data["duration"] = payload.get("elapsed")

        # Extract host statistics
        # AWX typically sends these in various formats, we'll handle common ones
        host_summary = payload.get("host_status_counts", {})
        job_data["successful_hosts"] = host_summary.get("ok", 0) + host_summary.get("changed", 0)
        job_data["failed_hosts"] = host_summary.get("failures", 0)
        job_data["unreachable_hosts"] = host_summary.get("dark", 0)
        job_data["total_hosts"] = (
            job_data["successful_hosts"] +
            job_data["failed_hosts"] +
            job_data["unreachable_hosts"]
        )

        # Process host results if available
        job_data["host_results"] = ReportProcessor.process_host_results(payload)

        # Process task summary if available
        job_data["task_summary"] = ReportProcessor.process_task_summary(payload)

        # Store raw payload for reference
        job_data["raw_payload"] = payload

        return job_data

    @staticmethod
    def process_host_results(payload: Dict[str, Any]) -> Dict[str, Any]:
        """
        Extract per-host results from payload

        Returns: {
            "host1": {
                "status": "success",
                "ok": 5,
                "changed": 2,
                "failures": 0,
                "tasks": [...]
            }
        }
        """
        # This structure varies by AWX version
        # We'll create a flexible parser
        hosts = {}

        # Try to get host summaries
        if "host_status_counts" in payload:
            # Basic summary exists
            pass

        # If we have detailed results (may need to fetch from AWX API)
        # For now, we'll structure it for future enhancement
        return hosts

    @staticmethod
    def process_task_summary(payload: Dict[str, Any]) -> List[Dict[str, Any]]:
        """
        Extract task execution summary

        Returns: [
            {
                "name": "Install packages",
                "status": "ok",
                "changed": 3,
                "failed": 0
            }
        ]
        """
        tasks = []

        # This would typically require fetching additional data from AWX API
        # For webhook-only data, we may have limited task details
        # Structure is prepared for future enhancement

        return tasks

    @staticmethod
    def get_status_display(status: str) -> Dict[str, str]:
        """
        Get display properties for job status

        Returns: {
            "text": "Success",
            "color": "success",
            "icon": "✓"
        }
        """
        status_map = {
            "successful": {
                "text": "Successful",
                "color": "success",
                "icon": "✓",
                "badge": "bg-success"
            },
            "failed": {
                "text": "Failed",
                "color": "danger",
                "icon": "✗",
                "badge": "bg-danger"
            },
            "error": {
                "text": "Error",
                "color": "danger",
                "icon": "✗",
                "badge": "bg-danger"
            },
            "canceled": {
                "text": "Canceled",
                "color": "warning",
                "icon": "⊘",
                "badge": "bg-warning"
            },
            "running": {
                "text": "Running",
                "color": "info",
                "icon": "⟳",
                "badge": "bg-info"
            },
        }

        return status_map.get(status.lower(), {
            "text": status.title(),
            "color": "secondary",
            "icon": "?",
            "badge": "bg-secondary"
        })
