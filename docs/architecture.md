# AliceAI Developer Architecture

> Status: target architecture; implementation is beginning in the existing Python projects.

AliceAI is being developed as a **developer assistant** with two balanced specialties: AI engineering and AI security engineering. The system should help plan, research, write, test, and maintain software. It should grow through small, verifiable milestones rather than starting as an unrestricted autonomous agent.

## Design principles

1. **Modular:** separate reasoning, memory, tools, policy, and interfaces.
2. **Provider-independent:** keep model-provider details behind an adapter.
3. **Local-first:** prefer local development and storage for early milestones.
4. **Secure by default:** least privilege, validated inputs, isolated execution, and approval gates.
5. **Testable:** give every component a clear contract and automated tests.
6. **Transparent:** make proposed changes reviewable and stored memory inspectable.
7. **Honest about capability:** distinguish implemented features from planned features.

## Logical architecture

~~~text
User / Developer
       |
       v
Interface (CLI first; API and web UI later)
       |
       v
Application Core
  |       |        |
  v       v        v
Planner  Context  Policy Check
  |       |        |
  +-------+--------+
          |
          v
      Tool Router <------> Model Gateway
          |                 (provider adapters)
          |
          +--> Read-only project tools
          +--> Sandboxed test / code tools
          +--> Approved write actions
          |
          v
    Results + Verification
          |
          v
 Response + Audit Event

Memory (explicitly approved and inspectable)
Evaluation (unit, integration, regression, security tests)
Observability (minimal logs and redaction)
~~~

This is a target design, not a claim that every component is implemented today.

## Component responsibilities

| Component | Responsibility | Initial implementation |
|---|---|---|
| Interface | Receive requests and present results | Existing command-line chatbot |
| Application core | Coordinate request handling and responses | Small Python modules; bounded context module exists but is not wired into the CLI |
| Model gateway | Normalize calls to an LLM provider | Not implemented; add only when needed |
| Memory | Store approved project context | Existing local-first Alice Smart Notes is a possible foundation |
| Tool router | Expose narrowly scoped developer actions | Not implemented |
| Policy and security | Check permissions before tool actions | Rules and tests first |
| Execution sandbox | Run code and tests in isolation | Future milestone; never use unrestricted host execution |
| Evaluation | Test correctness, regressions, and safety | Python unit tests now; expand over time |
| Observability | Keep minimal, redacted action records | Future milestone |

## Request lifecycle

1. Receive a request through the interface.
2. Normalize it and label untrusted content.
3. Retrieve only the context needed for the task.
4. Plan a response or propose a tool action.
5. Check the proposed action against policy and permissions.
6. Require approval for writes, commits, pushes, deployments, deletions, external messages, or spending.
7. Execute permitted work in a constrained environment.
8. Verify results with tests or other checks.
9. Return the result and record a minimal, redacted audit event.

A model response is a proposal, not authorization. Tool permissions must be enforced by the application, not by prompt wording.

## Security boundaries

- Start with read-only tools.
- Never place API keys, passwords, or tokens in source control.
- Treat prompts, repository files, issue text, webpages, and retrieved documents as untrusted input.
- Do not let retrieved content change system policy or grant permissions.
- Validate arguments at every tool boundary.
- Use allowlisted commands and isolated workspaces for code execution.
- Set time, resource, network, and cost limits.
- Require human approval for consequential or externally visible actions.
- Keep audit records useful but avoid storing secrets or unnecessary personal data.
- Provide a stop switch and a way to revoke tool access.

## Repository boundaries

- Alice profile repository: profile, project index, architecture, stack, and roadmap.
- Alice Tiny Chatbot: first small conversational application and a safe place to evolve the application core.
- Alice Smart Notes: local-first notes and a possible future memory component.
- Alice Python Garden: Python exercises and experiments.
- Alice C Garden and Alice C++ Garden: programming and systems foundations.
- Alice Web Home: future user-facing website, separate from the core.

## Current implementation status

- [x] Existing dependency-free Python chatbot and unit tests.
- [x] Separate intent classification and response selection in the chatbot.
- [x] Python CI workflow passing across Python 3.10–3.13.
- [x] Existing local-first notes prototype.
- [x] Overall architecture and security principles documented.
- [ ] Shared application-core interfaces.
- [ ] Optional model-provider adapter.
- [ ] Explicit, inspectable memory integration.
- [ ] Read-only developer tools.
- [ ] Sandboxed execution and approval-gated write tools.
- [ ] Security and evaluation test suite.
