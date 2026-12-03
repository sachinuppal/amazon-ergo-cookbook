# Current Ergo setup status

Updated 3 December 2026 after the owner completed Advanced Features activation. Earlier evidence is preserved; this page describes the latest check.

Activation is confirmed by the supplied completion screenshot and the live AWS Settings success banner. Opening Building Things again from AWS Settings refreshed the console session; Bedrock and the Ergo catalog then loaded without the previous activation gate. The old Model access page is retired and provides no “Modify model access” button.

| Check | Latest result |
| --- | --- |
| Intended project/profile | Same Building Things project, `amazon-ergo` |
| Selected Region | `ap-southeast-2` (Sydney) |
| Advanced Features | Activated by the owner |
| Global Ergo inference profile | ACTIVE |
| Model authorization | NOT_AUTHORIZED |
| Agreement / entitlement / Region | AVAILABLE / AVAILABLE / AVAILABLE |
| Applied Ergo token quota | 0 tokens/minute; AWS default 10,000,000 |
| One bounded Responses request | HTTP 400; error body not captured |
| Old GetAccountPlanState API | ResourceNotFoundException: Missing data |
| Ergo benchmark tasks | Not run; no model output or quality score |
| GPT comparison tasks | All six original runs preserved |

See [the sanitized post-activation record](benchmarks/2026-12-03/ergo-smoke-after-activation.json) and [reproduction guide](docs/test-ergo.md). The earlier Paid / Active and credit readings describe the pre-activation state. The new plan API error is not evidence that credits disappeared. The previous managed US$20 spend limit must not be assumed to survive activation.

Activation removed the observed console gate but has not produced working Ergo inference in this check. This does not establish the cause of the remaining authorization failure or prove that every learner needs activation.

The next action is a proposed [quota request](benchmarks/2026-12-03/QUOTA-REQUEST.md) for 100,000 tokens/minute on the existing Sydney project, with AWS Support escalation if needed. It is awaiting authorization to submit. A quota request does not itself establish model authorization, approval, or a spending cap. The [diagnostic support brief](benchmarks/2026-12-03/AWS-SUPPORT-BRIEF.md) is prepared and unsent.

The helper suite has 11 passing offline tests and the Ergo runner has 7. No default model, alternative AWS project, IAM policy or cloud infrastructure was changed during this verification. Earlier release PDF/ZIP assets remain historical; current source guidance supersedes their activation-pending status.
