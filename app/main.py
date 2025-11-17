from fastapi import FastAPI, Request, Depends, HTTPException, Query
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from typing import Optional, List
import logging

from app.database import get_db, init_db
from app.models import JobReport
from app.schemas import WebhookPayload, JobReportResponse
from app.report_processor import ReportProcessor
from app.config import settings

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    description="User-friendly reports for AWX/Ansible automation jobs",
    version="1.0.0"
)

# Setup templates
templates = Jinja2Templates(directory="app/templates")

# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    logger.info("Initializing database...")
    init_db()
    logger.info("Database initialized successfully")


@app.get("/", response_class=HTMLResponse)
async def dashboard(
    request: Request,
    db: Session = Depends(get_db),
    status: Optional[str] = Query(None, description="Filter by status"),
    search: Optional[str] = Query(None, description="Search job names")
):
    """
    Main dashboard - list all job reports
    """
    query = db.query(JobReport).order_by(JobReport.created_at.desc())

    # Apply filters
    if status:
        query = query.filter(JobReport.status == status)

    if search:
        query = query.filter(JobReport.job_name.ilike(f"%{search}%"))

    reports = query.limit(100).all()

    # Add status display info to each report
    for report in reports:
        report.status_display = ReportProcessor.get_status_display(report.status)

    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "reports": reports,
            "current_status": status,
            "search_query": search or "",
            "app_name": settings.APP_NAME,
            "platform_name": settings.PLATFORM_NAME,
            "platform_short": settings.PLATFORM_SHORT_NAME
        }
    )


@app.get("/report/{job_id}", response_class=HTMLResponse)
async def view_report(
    job_id: int,
    request: Request,
    db: Session = Depends(get_db)
):
    """
    View detailed report for a specific job
    """
    report = db.query(JobReport).filter(JobReport.job_id == job_id).first()

    if not report:
        raise HTTPException(status_code=404, detail="Report not found")

    # Add status display info
    report.status_display = ReportProcessor.get_status_display(report.status)

    return templates.TemplateResponse(
        "report.html",
        {
            "request": request,
            "report": report,
            "app_name": settings.APP_NAME,
            "platform_name": settings.PLATFORM_NAME,
            "platform_short": settings.PLATFORM_SHORT_NAME
        }
    )


@app.post("/webhook", status_code=201)
async def receive_webhook(
    payload: dict,
    db: Session = Depends(get_db)
):
    """
    Receive webhook from AWX when a job completes
    """
    try:
        logger.info(f"Received webhook for job: {payload.get('id')}")

        # Process the webhook data
        processed_data = ReportProcessor.process_webhook_data(payload)

        # Check if report already exists
        existing_report = db.query(JobReport).filter(
            JobReport.job_id == processed_data["job_id"]
        ).first()

        if existing_report:
            # Update existing report
            for key, value in processed_data.items():
                setattr(existing_report, key, value)
            db.commit()
            logger.info(f"Updated existing report for job {processed_data['job_id']}")
            return {
                "status": "updated",
                "job_id": processed_data["job_id"],
                "report_url": f"/report/{processed_data['job_id']}"
            }
        else:
            # Create new report
            report = JobReport(**processed_data)
            db.add(report)
            db.commit()
            db.refresh(report)
            logger.info(f"Created new report for job {processed_data['job_id']}")
            return {
                "status": "created",
                "job_id": processed_data["job_id"],
                "report_url": f"/report/{processed_data['job_id']}"
            }

    except Exception as e:
        logger.error(f"Error processing webhook: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error processing webhook: {str(e)}")


@app.get("/api/reports", response_model=List[JobReportResponse])
async def list_reports(
    db: Session = Depends(get_db),
    status: Optional[str] = None,
    limit: int = Query(100, le=1000)
):
    """
    API endpoint to list reports (for potential integrations)
    """
    query = db.query(JobReport).order_by(JobReport.created_at.desc())

    if status:
        query = query.filter(JobReport.status == status)

    reports = query.limit(limit).all()
    return reports


@app.get("/api/report/{job_id}", response_model=JobReportResponse)
async def get_report(job_id: int, db: Session = Depends(get_db)):
    """
    API endpoint to get a specific report (for potential integrations)
    """
    report = db.query(JobReport).filter(JobReport.job_id == job_id).first()

    if not report:
        raise HTTPException(status_code=404, detail="Report not found")

    return report


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "service": settings.APP_NAME}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=settings.PORT)
