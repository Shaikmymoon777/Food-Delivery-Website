from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from backend.database import get_db
from backend.schemas.job import JobRunRequest, JobRunResponse
from backend.services.session import clean_expired_sessions_job
from backend.utils.auth import require_trainer

router = APIRouter(prefix="/api/jobs", tags=["jobs"])

@router.post("/clean_expired_sessions/run", response_model=JobRunResponse, status_code=status.HTTP_200_OK)
def run_clean_expired_sessions(
    request: JobRunRequest,
    db: Session = Depends(get_db),
    current_user = Depends(require_trainer)
):
    return clean_expired_sessions_job(db, request.now)
