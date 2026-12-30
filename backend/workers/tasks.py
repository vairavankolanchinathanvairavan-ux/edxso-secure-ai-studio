
import random
import time

from sqlalchemy import update

from backend.database.connection import SessionLocal
from backend.models.tables import User, Job, CreditTransaction
from backend.workers.celery_app import celery_app


@celery_app.task(bind=True, name="generate_video", max_retries=2)
def generate_video(self, job_id: str, prompt: str):

    with SessionLocal() as db:
        result = db.execute(
            update(Job)
            .where(
                Job.id == job_id,
                Job.status == "queued",
            )
            .values(status="processing")
        )
        db.commit()

        if result.rowcount != 1:
            job = db.query(Job).filter(Job.id == job_id).first()

            if not job:
                raise ValueError("Job not found")

            print(f"Skipping duplicate task: {job_id}")
            return {"job_id": job_id, "status": job.status}

    try:
        duration = random.randint(30, 90)
        print(f"Starting video generation: {job_id}")
        time.sleep(duration)

        with SessionLocal() as db:
            job = db.query(Job).filter(Job.id == job_id).with_for_update().first()

            if not job:
                raise ValueError("Job not found")

            existing = db.query(CreditTransaction).filter_by(
                idempotency_key=f"job:{job_id}:success"
            ).first()

            if not existing:
                result = db.execute(
                    update(User)
                    .where(
                        User.id == job.user_id,
                        User.credits >= job.reserved_credits,
                    )
                    .values(credits=User.credits - job.reserved_credits)
                )

                if result.rowcount != 1:
                    job.status = "failed"
                    db.commit()
                    return {"job_id": job_id, "status": "failed"}

                db.add(CreditTransaction(
                    user_id=job.user_id,
                    job_id=job.id,
                    amount=-job.reserved_credits,
                    transaction_type="generation_success",
                    idempotency_key=f"job:{job_id}:success",
                ))

            job.status = "completed"
            db.commit()

        print(f"Generation completed: {job_id}")
        return {
            "job_id": job_id,
            "status": "completed",
            "duration_seconds": duration,
        }

    except Exception as exc:
        if self.request.retries >= self.max_retries:
            with SessionLocal() as db:
                job = db.query(Job).filter(Job.id == job_id).first()
                if job and job.status == "processing":
                    job.status = "failed"
                    db.commit()
            raise

        with SessionLocal() as db:
            job = db.query(Job).filter(Job.id == job_id).first()
            if job and job.status == "processing":
                job.status = "queued"
                db.commit()

        raise self.retry(exc=exc, countdown=5)


