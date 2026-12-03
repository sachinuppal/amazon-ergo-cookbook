# Proposed Ergo quota request after activation

Prepared 3 December 2026. Not submitted.

| Field | Proposed value |
| --- | --- |
| Project/profile | The existing `amazon-ergo` project; no profile switch |
| AWS Region | `ap-southeast-2` |
| Service | Amazon Bedrock (`bedrock`) |
| Quota | Global cross-region model inference tokens per minute for Amazon Ergo 1.0 |
| Quota code | `L-A0973153` |
| Current applied value | `0` |
| Requested value | `100000` tokens/minute |
| Open AWS Support case if needed | Yes, only after the owner authorizes submission |

This requests inference capacity for one bounded smoke test followed by three sequential, single-response coding experiments. The benchmark request ceiling is 32,768 output tokens per task; actual generated usage is billed separately. The requested quota is not a spending limit and does not resolve model authorization by itself.

AWS's [request API](https://docs.aws.amazon.com/servicequotas/2019-06-24/apireference/API_RequestServiceQuotaIncrease.html) may open a Support case. Its documentation says disabling that behavior can leave the request Not approved. Do not silently create a support case or treat a submitted request as an approved quota. Check the returned status and applied quota before retrying inference.

If AWS needs diagnostic context: Advanced Features activation completed, the console gate disappeared after reopening Building Things from AWS Settings, the global inference profile is ACTIVE, model availability remains NOT_AUTHORIZED, applied quota is 0 and one new Responses probe returned HTTP 400. The helper did not capture the error body. The old plan API now returns ResourceNotFoundException with Missing data; this does not establish that credits disappeared. Include private identifiers only in the authenticated AWS support channel, never in this repository.
