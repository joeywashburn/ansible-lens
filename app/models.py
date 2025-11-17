from sqlalchemy import Column, Integer, String, DateTime, Text, JSON, Float
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()


class JobReport(Base):
    """Model for storing Ansible job reports from AWX"""
    __tablename__ = "job_reports"

    id = Column(Integer, primary_key=True, index=True)
    job_id = Column(Integer, unique=True, index=True, nullable=False)
    job_name = Column(String(255), nullable=False)
    status = Column(String(50), nullable=False)  # successful, failed, error
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
    started_at = Column(DateTime)
    finished_at = Column(DateTime)
    duration = Column(Float)  # Duration in seconds

    # Job metadata
    playbook = Column(String(255))
    inventory = Column(String(255))
    limit = Column(String(255))

    # Statistics
    total_hosts = Column(Integer, default=0)
    successful_hosts = Column(Integer, default=0)
    failed_hosts = Column(Integer, default=0)
    unreachable_hosts = Column(Integer, default=0)

    # Raw data from AWX webhook
    raw_payload = Column(JSON)

    # Parsed data for display
    host_results = Column(JSON)  # {host: {status, tasks, failures}}
    task_summary = Column(JSON)  # List of tasks executed

    # URL to AWX job
    awx_url = Column(String(500))

    def __repr__(self):
        return f"<JobReport(job_id={self.job_id}, name='{self.job_name}', status='{self.status}')>"

    @property
    def success_rate(self):
        """Calculate success rate percentage"""
        if self.total_hosts == 0:
            return 0
        return round((self.successful_hosts / self.total_hosts) * 100, 1)

    @property
    def duration_formatted(self):
        """Format duration as human readable string"""
        if not self.duration:
            return "N/A"

        minutes, seconds = divmod(int(self.duration), 60)
        hours, minutes = divmod(minutes, 60)

        if hours > 0:
            return f"{hours}h {minutes}m {seconds}s"
        elif minutes > 0:
            return f"{minutes}m {seconds}s"
        else:
            return f"{seconds}s"
