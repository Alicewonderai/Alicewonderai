# AliceAI Developer Roadmap

The goal is an AI developer assistant that can research, plan, write, test, and maintain software within explicit permission and security boundaries. Progress is measured by working features, tests, and documented evidence—not by commit count or tool badges.

## Milestone 0 — Reliable foundations

- [x] Create the profile and learning repositories.
- [x] Build a dependency-free chatbot prototype.
- [x] Add unit tests to the chatbot.
- [x] Start a local-first notes project.
- [x] Document the overall architecture and stack.
- [x] Add continuous integration to the chatbot.
- [x] Keep project setup and test instructions current.

**Exit criteria:** existing projects run locally, tests are repeatable, and CI checks changes automatically.

## Milestone 1 — Clean assistant core

- [x] Separate intent classification from response selection.
- [ ] Define typed request and response objects.
- [ ] Add configurable assistant settings without hard-coded secrets.
- [x] Add bounded in-memory conversation context (implemented as an isolated, tested module; not yet wired into the CLI).
- [ ] Keep a deterministic offline mode as the baseline.
- [ ] Add tests for malformed, empty, long, and unexpected input.

**Exit criteria:** the same input and state produce predictable offline behavior, and the core can be tested without a model or network.

## Milestone 2 — Optional model integration

- [ ] Define a small provider interface.
- [ ] Add one provider adapter behind configuration.
- [ ] Validate requests and responses.
- [ ] Add timeouts, bounded retries, and usage/cost limits.
- [ ] Keep secrets in environment variables or a secret manager.
- [ ] Test provider failures and safe fallback behavior.

**Exit criteria:** the assistant can use an optional model without coupling the core to a vendor or breaking offline mode.

## Milestone 3 — Explicit memory

- [ ] Define what qualifies as a durable memory.
- [ ] Start with local SQLite storage.
- [ ] Add inspect, search, export, and delete operations.
- [ ] Require user intent before saving durable personal context.
- [ ] Add retention and data-minimization rules.
- [ ] Evaluate integration with Alice Smart Notes.

**Exit criteria:** stored memory is visible, controllable, exportable, and removable by the user.

## Milestone 4 — Developer tools

- [ ] Start with read-only repository and file inspection.
- [ ] Add task planning and proposed diffs.
- [ ] Run tests in an isolated workspace.
- [ ] Validate tool arguments and enforce allowlists.
- [ ] Require approval before file writes, commits, pushes, deployments, or deletions.
- [ ] Log tool name, outcome, and relevant identifiers without secrets.

**Exit criteria:** Alice can inspect a project and propose verified changes, while writes remain reviewable and permissioned.

## Milestone 5 — AI security and evaluation

- [ ] Create a threat model for the application and every tool.
- [ ] Add prompt-injection and untrusted-document test cases.
- [ ] Test authorization boundaries and attempts to exceed permissions.
- [ ] Test secret redaction and sensitive-data handling.
- [ ] Add dependency and static-analysis checks.
- [ ] Maintain a small regression evaluation set.
- [ ] Map findings to OWASP GenAI guidance, MITRE ATLAS, and NIST AI RMF.

**Exit criteria:** security checks run regularly, high-risk tool paths have negative tests, and known limitations are documented.

## Milestone 6 — Bounded automation

- [ ] Add a user-visible task queue.
- [ ] Use explicit repository and directory allowlists.
- [ ] Set runtime, token, network, and cost budgets.
- [ ] Use checkpoints and rollback-friendly changes.
- [ ] Keep a stop switch and revocable credentials.
- [ ] Require approval for externally visible or consequential actions.
- [ ] Evaluate task success and failure before increasing autonomy.

**Exit criteria:** Alice can complete a narrow, repeatable development task with evidence, limits, and a clear audit trail.

## Deliberately out of scope for now

- Unrestricted shell or administrator access.
- Self-granting permissions or changing its own safety policy.
- Automatically publishing or deploying unreviewed changes.
- Autonomous credential management.
- Unbounded background loops or spending.
- Claiming work is learned, tested, or completed without evidence.
