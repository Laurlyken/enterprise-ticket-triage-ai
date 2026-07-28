# AWS IAM AccessDenied Runbook

Use this runbook when a user receives `AccessDenied` in AWS.

1. Capture the exact action, resource ARN, request ID, timestamp, account, role, and region.
2. Verify identity-based policies, resource policies, permission boundaries, session policies, and AWS Organizations SCPs.
3. Use IAM Policy Simulator or CloudTrail authorization details when permitted.
4. Do not request long-lived access keys in a support ticket.
5. Escalate production-wide access loss to IAM Support as P1 or P2 depending on scope.
