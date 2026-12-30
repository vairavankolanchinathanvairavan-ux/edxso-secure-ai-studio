from uuid import uuid4

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from backend.database.dependencies import get_db
from backend.models.tables import User, Job
from backend.api.security import get_current_user
from backend.workers.tasks import generate_video

router = APIRouter(prefix="/api", tags=["Jobs"])


class GenerateRequest(BaseModel):
    prompt: str = Field(min_length=3, max_length=500)


@router.post("/generate", status_code=202)
def create_job(
    request: GenerateRequest,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    if user.credits < 1:
        raise HTTPException(status_code=402, detail="Insufficient credits")

    job_id = str(uuid4())

    job = Job(
        id=job_id,
        user_id=user.id,
        prompt=request.prompt,
        status="queued",
        reserved_credits=1,
    )

    db.add(job)
    db.commit()

    try:
        generate_video.delay(job_id, request.prompt)
    except Exception:
        job.status = "failed"
        db.commit()
        raise HTTPException(
            status_code=503,
            detail="Unable to submit background job",
        )

    return {
        "job_id": job_id,
        "status": "queued",
        "message": "Background job submitted",
    }


@router.get("/jobs/{job_id}")
def get_job(
    job_id: str,
    db: Session = Depends(get_db),
    user: User = Depends(get_current_user),
):
    job = db.query(Job).filter(
        Job.id == job_id,
        Job.user_id == user.id,
    ).first()

    if not job:
        raise HTTPException(status_code=404, detail="Job not found")

    return {
        "job_id": job.id,
        "status": job.status,
        "created_at": job.created_at,
    }
