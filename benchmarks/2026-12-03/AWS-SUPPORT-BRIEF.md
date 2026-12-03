# Ergo access case: submitted for Bedrock Allowlisting

Submitted 3 December 2026 through the authenticated AWS Support console. Observed status: **Work in progress**. Route: **Account and billing → Account Activation → Bedrock Allowlisting**, General question, Web response, English. Basic Support was retained. Case and project identifiers are retained privately.

The Support API returned `SubscriptionRequiredException` because API access requires a premium support subscription. The browser offered the allowlisting category under Basic Support and accepted the case. The console's initial AI interaction was not itself a submitted case; submission was verified on the case detail page.

## Diagnostic narrative sent to AWS

Please investigate Amazon Bedrock Ergo activation and zero applied quota in this existing project. This is a service-access/eligibility issue. Please route it to the team that can review service-side restrictions.

- Source Region: `ap-southeast-2` (Sydney).
- Model: `amazon.ergo-1.0`; inference profile: `global.amazon.ergo-1.0`, ACTIVE.
- Availability: authorization NOT_AUTHORIZED; agreement, entitlement and Region AVAILABLE.
- The owner completed the paid upgrade and Advanced Features activation. A fresh project console session removed the activation gate. Browser login, STS identity verification and AWS MCP access work.
- A fresh Responses request using a console-generated short-term key returned HTTP 400, type `invalid_request_error`, code `validation_error`, message `Operation not allowed`. Named-profile authentication produced the same failure earlier.
- Endpoint: `https://bedrock-runtime.ap-southeast-2.amazonaws.com/openai/v1/responses`.
- Prompt: `Reply with exactly ERGO_OK and no other text.` Reasoning: medium. Output ceiling: 8192. No model output or usage was returned.
- Quota `L-A0973153`: applied 0, AWS default 10,000,000, adjustable true.
- An authorized request for 100,000 tokens/minute with SupportCaseAllowed true was rejected because AWS requires a value greater than the default 10,000,000. We need a working small allocation, not capacity above the default.

Please investigate model-specific eligibility, account verification/service restrictions and the zero quota; enable access if eligible or identify the concrete required next step. Intended use is one bounded smoke test and three sequential coding experiments. No paid support upgrade or capacity commitment is requested.

## Evidence boundaries

The allowlisting category is an observed support route, not proof that allowlisting is the cause or that AWS will approve it. The post-activation plan-status API returned ResourceNotFoundException; earlier PAID / ACTIVE and credit readings are historical. No credentials, callback addresses or personal screenshots were sent or published. Only the intended project's identifier was supplied in the authenticated case's account-ID field.

[Latest sanitized record](ergo-smoke-console-key.json) · [Quota attempt](QUOTA-REQUEST.md) · [Official Ergo configuration](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0-coding-tools.html).
