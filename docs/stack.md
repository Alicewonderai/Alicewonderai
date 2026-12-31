# AliceAI Technology Stack

This is a staged target stack, not a list of technologies already mastered or deployed. Add dependencies only when a project milestone needs them. Check the official documentation for the installed version before implementation.

## 1. Core engineering

| Area | Preferred tools | Why |
|---|---|---|
| Primary language | Python | AI ecosystem, automation, APIs, and fast iteration |
| Systems foundations | C and C++ | Memory, operating systems, performance, and computer science fundamentals |
| Web and integrations | TypeScript and JavaScript | Future dashboard and browser-facing integrations |
| Data | SQL, SQLite, PostgreSQL | Start with local persistence; move to a server database only when needed |
| Shell | Bash and Linux | Development, automation, and deployment fundamentals |
| Version control | Git and GitHub | Reproducible changes and collaboration |

## 2. AI and machine learning

Learn in this order:

1. NumPy and Pandas for numerical work and data handling.
2. Scikit-learn for classical ML, baselines, and evaluation.
3. PyTorch for neural networks and deep learning.
4. Hugging Face Transformers for working with pretrained models.
5. Sentence Transformers and vector search when semantic retrieval is genuinely needed.

Do not start with model fine-tuning or a large GPU workload. First learn data quality, baselines, evaluation, inference, and resource limits.

## 3. AI application engineering

| Area | Preferred tools | Adoption stage |
|---|---|---|
| API | FastAPI | When a stable HTTP interface is needed |
| Validation and settings | Pydantic | Alongside the API and configuration layer |
| Testing | Python unittest initially; pytest as the suite grows | Now / gradual |
| Linting and formatting | Ruff | Add to project CI |
| Type checking | Type hints and mypy | As modules stabilize |
| Local persistence | SQLite | First memory milestone |
| Production database | PostgreSQL | Only when service needs justify it |
| Retrieval | pgvector or another vector store | Only after testing a retrieval use case |
| Containers | Docker | When deployment or reproducible environments require it |

Keep model providers behind a small interface. Avoid coupling the application core to one vendor's SDK or message format.

## 4. AI security and defensive engineering

| Area | Tools and references | Use |
|---|---|---|
| AI threat modeling | OWASP GenAI Security Project / LLM Top 10 | Identify prompt injection, data disclosure, insecure tool use, and excessive agency |
| AI attack knowledge | MITRE ATLAS | Understand adversary tactics and techniques affecting AI systems |
| Risk management | NIST AI RMF and Generative AI Profile | Identify, measure, and manage system risks |
| Static analysis | Semgrep, CodeQL | Detect code-level weaknesses |
| Python security | Bandit | Find common Python security issues |
| Secret detection | Gitleaks | Prevent accidental credential commits |
| Dependency review | pip-audit | Check Python dependency advisories |
| Application security | OWASP guidance | Authentication, authorization, input validation, and secure APIs |

Security work should remain defensive and authorized: code review, secure configuration, controlled testing, threat modeling, and remediation.

## 5. Engineering workflow

- Git branches and small, reviewable commits.
- GitHub Actions for tests and quality checks.
- Automated tests for every behavior change.
- Dependency pinning and routine dependency review when dependencies are introduced.
- Pull requests or explicit review before consequential changes.
- Documentation for setup, architecture, decisions, and known limitations.

## 6. Learning versus production stack

**Use now:** Python standard library, unittest, Git, GitHub, and the existing small repositories.

**Add next:** Ruff, fuller test coverage, type hints, configuration validation, and a minimal application-core interface.

**Add later:** model APIs or local inference, PyTorch, Transformers, FastAPI, SQLite-backed memory, Docker, and narrowly scoped developer tools.

**Do not add yet:** a complex agent framework, multi-agent orchestration, always-on autonomous shell access, a vector database without a retrieval need, or model fine-tuning without a measurable objective.

## Official references

- [Python documentation](https://docs.python.org/3/)
- [NumPy documentation](https://numpy.org/doc/)
- [Pandas documentation](https://pandas.pydata.org/docs/)
- [Scikit-learn user guide](https://scikit-learn.org/stable/user_guide.html)
- [PyTorch documentation](https://docs.pytorch.org/docs/stable/index.html)
- [Hugging Face Transformers documentation](https://huggingface.co/docs/transformers/)
- [FastAPI documentation](https://fastapi.tiangolo.com/)
- [Pydantic documentation](https://docs.pydantic.dev/)
- [GitHub Actions documentation](https://docs.github.com/en/actions)
