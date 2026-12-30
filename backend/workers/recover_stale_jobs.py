from datetime import datetime, timedelta, timezone

from backend.database.connection import SessionLocal
from backend.models.tables import Job
from backend.workers.tasks import generate_video


STALE_AFTER_MINUTES = 3


def recover_stale_jobs():
    cutoff = datetime.now(timezone.utc) - timedelta(
        minutes=STALE_AFTER_MINUTES
    )

    with SessionLocal() as db:
        stale_jobs = (
            db.query(Job)
            .filter(
                Job.status == "processing",
                Job.updated_at < cutoff,
            )
            .with_for_update()
            .all()
        )

        recovered = [
            (job.id, job.prompt) for job in stale_jobs
        ]

        for job in stale_jobs:
            job.status = "queued"

        db.commit()

    submitted = 0

    for job_id, prompt in recovered:
        try:
            generate_video.delay(job_id, prompt)
            submitted += 1
            print(f"Recovered and submitted: {job_id}")
        except Exception as exc:
            print(f"Submission failed for {job_id}: {exc}")

    print(f"Stale jobs found: {len(recovered)}")
    print(f"Jobs submitted: {submitted}")


if __name__ == "__main__":
    recover_stale_jobs()
