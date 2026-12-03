# Ergo invocation failure — support brief

Prepared 3 December 2026. This is a draft for the project owner; it has not been sent.

Please investigate why Amazon Ergo inference is rejected for this project, and identify the exact model-authorization or service prerequisite that is missing. A completed paid-plan upgrade did not resolve the latest probe. We have not established whether any additional eligibility, model-authorization or feature prerequisite is missing.

- Experience: new AWS experience; now PAID / ACTIVE, confirmed by GetAccountPlanState after the owner completed the upgrade.
- Local profile: amazon-ergo. Browser sign-in and STS identity verification succeeded.
- Source Region: ap-southeast-2 (Sydney).
- Model: amazon.ergo-1.0; inference profile: global.amazon.ergo-1.0.
- Prompt: Reply with exactly ERGO_OK and no other text.
- Output limit: 8192 tokens. Responses request used medium reasoning.

Read-only checks:

- Model lifecycle: ACTIVE; global inference profile: ACTIVE.
- GetFoundationModelAvailability: agreement AVAILABLE, entitlement AVAILABLE, region AVAILABLE, authorization NOT_AUTHORIZED.
- IAM simulation: bedrock:InvokeModel and bedrock:InvokeModelWithResponseStream allowed for the Sydney inference profile, Sydney foundation-model resource and global foundation-model resource. OrganizationsDecisionDetail.AllowedByOrganizations was true; there were no missing context values. This simulation does not prove actual inference authorization.

Actual attempts:

1. Bedrock Runtime Converse through the official AWS MCP server: ValidationException, message `Operation not allowed`. No model output.
2. Direct documented Responses API, authenticated with a short-term token derived from the same named profile: HTTP 400; error type `invalid_request_error`; code `validation_error`; message `Operation not allowed`. Request ID: `[request ID retained privately]`. No model output or token usage returned.

Responses endpoint: https://bedrock-runtime.ap-southeast-2.amazonaws.com/openai/v1/responses

The owner upgraded the plan and selected a US$20 monthly spend limit with no early cost controls. No IAM policies, advanced features or infrastructure were changed by the assistant. No alternative AWS profile was used. The project owner authorized global routing for this smoke test.

Please distinguish model authorization, new-experience/plan eligibility, rollout/endpoint support, and organization restrictions. If a change is needed, please identify the smallest supported change and its billing consequences.

References:
- [Ergo model and API support](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html)
- [Official Ergo coding-tool and Responses configuration](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-coding-tools.html)
- [Bedrock exception to project Region restrictions](https://docs.aws.amazon.com/accounts/latest/reference/project-regions.html)
- [Managed policies including RegionFloor exceptions](https://docs.aws.amazon.com/accounts/latest/reference/scps-and-rcps-for-projects.html)

## Latest post-upgrade evidence (3 December 2026)

Chrome originally showed a paid-plan requirement for Bedrock. The owner subsequently completed that upgrade. GetAccountPlanState now reports PAID / ACTIVE. A fresh model availability check still reports authorization NOT_AUTHORIZED, while agreement, entitlement and Region availability are AVAILABLE.

One fresh Responses request returned HTTP 400, type invalid_request_error, code validation_error, message Operation not allowed. Request ID: [request ID retained privately]. No model output or token usage was returned. Sanitized evidence: ergo-smoke-after-upgrade.json. Prior probes are preserved separately.

Please investigate the remaining authorization prerequisite; the paid-plan upgrade is already complete. No support message has been sent.
