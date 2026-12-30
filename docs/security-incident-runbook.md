# Security Incident Response Runbook

## 1. Preparation
- Maintain dependency and image scans.
- Keep credentials outside source control.
- Monitor API errors and worker availability.
- Maintain database backups.

## 2. Identification
- Review application JSON logs.
- Check Prometheus alerts.
- Inspect suspicious API requests.
- Identify affected jobs and accounts.

## 3. Containment
- Disable compromised API credentials.
- Stop affected workers if necessary.
- Restrict exposed services.
- Preserve relevant logs.

## 4. Eradication
- Patch vulnerable dependencies.
- Remove exposed credentials.
- Rebuild affected Docker images.
- Review unauthorized job submissions.

## 5. Recovery
- Restore healthy services.
- Verify database consistency.
- Reconcile affected credit transactions.
- Confirm API and worker health.

## 6. Lessons Learned
- Document the incident timeline.
- Identify root causes.
- Assign corrective actions.
- Retest security controls.
