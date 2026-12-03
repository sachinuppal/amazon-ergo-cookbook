# Ergo quota request: API rejection and support escalation

Attempted 3 December 2026 with the owner's authorization.

| Field | Value |
| --- | --- |
| Project/profile | Existing `amazon-ergo` project |
| Source Region | `ap-southeast-2` |
| Service / quota | `bedrock` / `L-A0973153` |
| Applied value | 0 tokens/minute |
| AWS default | 10,000,000 tokens/minute |
| Requested value | 100,000 tokens/minute |
| SupportCaseAllowed | true |
| API result | IllegalArgumentException; no quota request created |

AWS rejected the request with: `You must provide a quota value greater than the default quota value of 1.0E7`.

The API compared the requested value with the AWS default, despite the project's applied quota being zero. We did not request an arbitrary value above ten million to bypass this validation. Instead, an **Account and billing → Account Activation → Bedrock Allowlisting** case was submitted through the AWS Support console. Its observed status is **Work in progress**. Basic Support was retained; no paid support upgrade or capacity commitment was made.

The case asks AWS to investigate model eligibility, possible service-side restrictions and the zero allocation for one smoke test followed by three sequential coding experiments. The cause remains unconfirmed. A support case, quota approval and successful inference are separate outcomes. A token quota is not a spending cap.

See [sanitized evidence](ergo-smoke-console-key.json) and [support narrative](AWS-SUPPORT-BRIEF.md). Private case and project identifiers are excluded from this repository. [AWS request API reference](https://docs.aws.amazon.com/servicequotas/2019-06-24/apireference/API_RequestServiceQuotaIncrease.html).
