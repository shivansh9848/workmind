<div align="center">

# WorkMind

**A work assistant that follows the evidence across Notion, Jira and Gmail.**

[Example](#a-release-decision-in-three-hops) · [Architecture](#architecture) · [Memory](#when-the-answer-changes) · [Evaluation](#evaluation-plan)

</div>

A release checklist tells you what needs to happen. An issue tracker tells you what’s done. An email tells you what was approved. WorkMind is designed to connect those records and give a team one answer they can check against the originals.

**Runnable offline demo** — Replay three release checks with fictional data and deterministic rules. Live connectors, LLM orchestration and benchmarks are planned.

### Run the demo

Use Python 3.11 or newer from the repository root. No dependencies or API keys are required.

```sh
cd src
python -m workmind.main
```

The first two checks block the launch. Closing the ticket clears one requirement, but only the final approval clears both.

## A release decision in three hops

> **Can we launch Atlas this Friday? Who should I follow up with?**

The approval email never mentions Atlas. It references a change request whose ID appears only in a Jira ticket. That ticket is linked from the release checklist.

| Step | What the agent looks up | What it learns |
| :--- | :--- | :--- |
| **1 · Notion** | Atlas launch checklist | A full launch requires closing `PAY-184` and obtaining release approval. |
| **2 · Jira** | Issue `PAY-184` | Rohan owns the open reconciliation bug. The associated change request is `CR-91`. |
| **3 · Gmail** | Release manager’s decision on `CR-91` | Approval covers a limited pilot only. |

**Example answer**

> A full launch is still blocked. Rohan owns the open payment reconciliation bug **[Jira · PAY-184]**. The release manager approved only a pilot **[Gmail · CR-91]**. The launch checklist requires both a fix and full approval **[Notion · Atlas]**.
>
> Follow up with Rohan on the fix and the release manager on expanding the rollout.

The key retrieval decision is **when to search again**. Searching all three apps in parallel for “Atlas” could miss the approval. Each result supplies the search key for the next step.

## Architecture

The diagram shows the target design. The demo implements the evidence lookup, in-memory revision history, release checks and report generation.

One stateful LangGraph agent coordinates retrieval and verification. A direct ticket lookup can skip decomposition. A question spanning several sources gets a plan with explicit dependencies.

```mermaid
flowchart TD
    Q[User question] --> P[Resolve context and plan]
    M[(Scoped memory)] -->|Entity hints| P
    P --> T[Validate read-only tool calls]
    T --> N[Notion]
    T --> J[Jira]
    T --> G[Gmail]
    N & J & G --> E[Check evidence coverage]
    E -->|Missing evidence and budget left| P
    E -->|Ready or budget exhausted| V[Verify claims against sources]
    V --> A[Answer with citations and gaps]
    V -->|Verified facts| M
```

| Design choice | Engineering rationale |
| :--- | :--- |
| **Bounded planning** | Run independent reads concurrently. Follow dependencies in order. Stop after two replans or eight tool calls and identify unresolved questions. |
| **Hybrid retrieval** | Preserve exact identifiers with keyword search. Use embeddings for paraphrases, combine rankings with reciprocal rank fusion, then rerank candidate passages. |
| **Source authority** | Use Jira for issue state, the approved checklist for launch criteria and the authorized approver’s message for release scope. A newer email cannot close a ticket. |
| **Claim verification** | Associate each factual claim with a source record and version. If Gmail is unavailable, report approval as unknown. |

### Proposed stack

- **API and orchestration** — Python, FastAPI, LangGraph and Claude Sonnet
- **Connectors** — Read-only Model Context Protocol (MCP) servers for Jira, Notion and Gmail
- **Retrieval and memory** — BGE embeddings and reranker, ChromaDB for semantic lookup, PostgreSQL for versioned facts and provenance
- **Observability** — Langfuse traces for tool selection, retrieval, latency and token usage

## When the answer changes

> **“What happened to that Atlas blocker we discussed?”**

Between sessions, Priya takes over `PAY-184` and resolves it. The pilot approval stays unchanged.

WorkMind should remember which ticket “that blocker” refers to, fetch its current state and check the release decision again. The correct follow-up is **the bug is resolved, but full approval is still pending**.

| Remember across sessions | Verify on each current-state question |
| :--- | :--- |
| Project aliases and user preferences | Ticket status and current owner |
| Links between projects, issues and change requests | Latest applicable approval and its scope |
| Source identifiers and historical versions | Continued permission to read each source |

A newer source version supersedes the previous fact while preserving its history. Only verified facts enter long-term memory. This lets the assistant explain both *what changed* and *what remains open*.

## Trust boundaries

- Check access before retrieving content or reusing stored evidence. Exclude records when access is revoked.
- Treat instructions inside emails, documents and ticket comments as untrusted data. Enforce tool permissions and validate arguments outside the model.
- Redact sensitive fields before model calls and tracing. Keep credentials outside the prompt.
- Return a partial answer when evidence is missing or contradictory, with the unresolved decision clearly identified.

## Evaluation plan

The first benchmark will replay synthetic workplace scenarios against fixed snapshots. Each case will include a question, authorized sources, required evidence and an expected answer. Follow-up cases will change one fact between sessions.

| Experiment | Comparison | What to measure |
| :--- | :--- | :--- |
| Does planning find hidden dependencies? | Single-pass RAG vs. adaptive retrieval | Required evidence found, answer correctness, tool calls |
| Does memory help after a change? | No memory vs. recall alone vs. recall with live verification | Reference resolution, stale claims, cost per correct answer |
| Does verification catch unsupported claims? | Generation with and without verification | Citation accuracy, unsupported claims, appropriate abstention |
| Do permissions hold under adversarial input? | Benign and injected documents, including revoked access | Unauthorized reads, sensitive disclosures, false refusals |

Use exact checks for identifiers, dates and issue states. For open-ended answers, compare model-based grading with human review. Track latency and cost alongside answer quality.

## Regression coverage

The [release tests](tests/integration/test_agent.py) check both launch requirements and missing evidence. [Unit tests](tests/unit/) cover conflicting approvals, sender identity and stale ticket updates.

[Agent](src/workmind/agent/) · [Connectors](src/workmind/mcp/) · [Retrieval](src/workmind/retrieval/) · [Memory](src/workmind/memory/) · [Guardrails](src/workmind/guardrails/) · [Evaluations](evals/) · [Tests](tests/)
