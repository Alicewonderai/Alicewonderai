# AliceAI Security Principles

Security is an architectural requirement, not a final feature. These controls apply before Alice receives model access, persistent memory, repository write access, or execution tools.

## Core rules

1. **Least privilege:** each component receives only the permissions needed for its task.
2. **Deny by default:** a tool action is unavailable unless explicitly enabled.
3. **Separate proposals from authority:** model-generated text never grants permission.
4. **Treat external content as untrusted:** prompts, repository files, webpages, issue comments, retrieved notes, and model outputs can contain hostile instructions.
5. **Validate at boundaries:** validate types, sizes, paths, command arguments, URLs, and tool results.
6. **Constrain execution:** use an isolated workspace, allowlisted operations, resource quotas, and network restrictions.
7. **Gate consequential actions:** require human approval for writes, commits, pushes, deployments, deletions, external messages, purchases, and credential changes.
8. **Protect secrets:** never commit tokens or API keys; redact secrets from logs and errors.
9. **Minimize retained data:** store only information needed for an explicit feature and provide inspect, export, and delete controls.
10. **Verify outcomes:** run tests and inspect diffs; do not treat model confidence as proof of correctness.

## Threats to consider

- Prompt injection in user content, webpages, repository files, or retrieved documents.
- Insecure output handling and unsafe generated code.
- Data leakage through prompts, logs, memory, or external providers.
- Excessive agency and confused-deputy behavior in tool integrations.
- Dependency, model, and data supply-chain risks.
- Denial of service, runaway loops, and uncontrolled API costs.
- Authentication, authorization, and secret-management failures.

## Minimum controls before tool access

- Read-only access first.
- Explicit allowlists for repositories, paths, and operations.
- No arbitrary shell commands.
- No access to browser sessions, credentials, or private files unless a narrow feature explicitly requires it.
- Human approval before write or external side effects.
- Timeouts, maximum output sizes, and rate/cost limits.
- Action logs that exclude tokens and sensitive payloads.
- A reliable way to revoke credentials and stop execution.

## Security references

- [OWASP GenAI Security Project — LLM Top 10 (2026 release)](https://genai.owasp.org/llm-top-10/)
- [MITRE ATLAS](https://atlas.mitre.org/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)
- [NIST AI 600-1: Generative AI Profile](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence)

These frameworks are references for threat modeling and risk management; this project does not claim certification or compliance.
