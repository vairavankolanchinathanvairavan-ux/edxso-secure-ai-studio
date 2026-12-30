# Incident Postmortem: Failed AI Generations and Credit Loss

**Incident type:** Production availability and billing integrity  
**Environment:** Fictional AI generation platform  
**Severity:** SEV-1  
**Status:** Remediation plan proposed

## 1. Executive Summary

A frontend deployment introduced an incorrect API endpoint configuration. Generation requests failed for users, while credits were deducted without successful generation.

The incident affected 312 generation attempts. Credits associated with failed generations were not automatically refunded.

This postmortem focuses on system improvements rather than individual blame.

## 2. Customer Impact

- 312 failed generation attempts.
- Users experienced failed generation requests.
- Credits were deducted incorrectly.
- Support complaints increased.
- User confidence in billing reliability was affected.

## 3. Incident Timeline

| Time | Event |
|---|---|
| Friday 10:05 | Manual frontend deployment |
| 10:20 | Generation failures begin |
| 12:40 | First WhatsApp complaint |
| 13:30 | Incorrect localhost API endpoint discovered |
| 14:10 | Previous frontend version restored |

## 4. Root Cause

The frontend deployment contained an incorrect API endpoint:

http://localhost:8000/api

The browser interpreted localhost as the user's own device instead of the application server.

A second contributing weakness was that credit deduction was not safely coupled to successful generation completion.

## 5. Detection Gaps

- No deployment smoke tests.
- No frontend API endpoint validation.
- Insufficient generation failure alerting.
- Delayed customer complaint detection.
- No automatic credit reconciliation.

## 6. Corrective Actions

| Action | Priority | Owner |
|---|---|---|
| Refund credits for 312 failed attempts | P0 | Billing team |
| Add deployment smoke tests | P0 | DevOps |
| Validate frontend API configuration | P0 | Frontend team |
| Deduct credits only after success | P0 | Backend team |
| Add generation failure alerts | P1 | SRE |
| Add automated rollback | P1 | DevOps |
| Add periodic credit reconciliation | P1 | Backend team |

## 7. Prevention

- Use environment-based API configuration.
- Require CI checks before deployment.
- Introduce health checks and smoke tests.
- Maintain idempotent credit transactions.
- Monitor job failure and queue metrics.
- Test rollback procedures regularly.

## 8. Credit Refund Plan

1. Identify all 312 failed generation attempts.
2. Verify corresponding debit transactions.
3. Exclude already-refunded transactions.
4. Issue one idempotent refund per eligible failed job.
5. Reconcile account balances.
6. Notify affected users.

## 9. Lessons Learned

- Frontend configuration requires deployment validation.
- Billing operations must be idempotent.
- Background job status must determine billing outcomes.
- Monitoring should detect failures before customers report them.
- Blameless incident reviews improve system reliability.
