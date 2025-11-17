from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime


class WebhookPayload(BaseModel):
    """Schema for AWX webhook payload"""
    id: int
    name: str
    status: str
    created: Optional[str] = None
    started: Optional[str] = None
    finished: Optional[str] = None
    elapsed: Optional[float] = None
    playbook: Optional[str] = None
    inventory: Optional[str] = None
    limit: Optional[str] = None
    url: Optional[str] = None

    # These fields might vary based on AWX version
    # Accepting any additional fields
    class Config:
        extra = "allow"


class JobReportResponse(BaseModel):
    """Response schema for job report"""
    id: int
    job_id: int
    job_name: str
    status: str
    created_at: datetime
    started_at: Optional[datetime]
    finished_at: Optional[datetime]
    duration: Optional[float]
    playbook: Optional[str]
    inventory: Optional[str]
    total_hosts: int
    successful_hosts: int
    failed_hosts: int
    unreachable_hosts: int
    success_rate: float
    duration_formatted: str
    awx_url: Optional[str]

    class Config:
        from_attributes = True
