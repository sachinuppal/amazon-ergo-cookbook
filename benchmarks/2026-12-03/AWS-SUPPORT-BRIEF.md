# Ergo invocation failure — support brief

Prepared 3 December 2026. This is a draft for the project owner; it has not been sent.

Please investigate the relationship between the new-experience advanced-features gate and Amazon Ergo's zero applied quota for this project. A paid-plan upgrade did not resolve inference. The Bedrock console now explicitly requires advanced features, but we have not activated them because that irreversible transition deletes spending controls. Is activation required for Ergo in this project, and would any additional service-side restriction remain afterward?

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

## Later console and quota check (3 December 2026)

- Live Bedrock console: `Activate advanced features to access this service.`
- Service Quotas: `L-A0973153`, global cross-region model inference tokens/minute for Amazon Ergo 1.0; applied value **0**, AWS default **10,000,000**, adjustable **true**.
- Project still PAID / ACTIVE; model authorization still NOT_AUTHORIZED.
- Activation review says the change is irreversible, deletes spend limits and transfers organization/security management. The owner decision is pending. No verification code or activation request has been submitted.
- No further inference request was sent while this prerequisite remained unchanged.

Please distinguish the experience gate from a separate account-security restriction or quota-allocation issue. AWS's [troubleshooting article](https://repost.aws/knowledge-center/bedrock-invokemodel-api-error) describes `Operation not allowed` and zero quotas as possible symptoms of restrictions that need AWS Support. We are asking for diagnosis, not requesting a blanket permission increase. Private project and request identifiers can be supplied through the authenticated support channel if the owner chooses to send this draft.
