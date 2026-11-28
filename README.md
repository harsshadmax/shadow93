# Shadow-Run · Earlier project reference

Shadow-Run began as a behavioural verification gate for Python package installs requested by an AI coding agent. This reference repository contains selected decision-layer code and a small demo using synthetic findings. It shows the earlier work that informed Team Akrasia’s Clash of Commits proposal, **Live Security Guard for AI Assistants and Tools (PS-CYB-02)**.

**Project author** · Harsshad ([@harsshadmax](https://github.com/harsshadmax))  
**Original project** · [shadowrun3](https://github.com/harsshadmax/shadowrun3), developed for the Ziroh Agentic AI Hackathon  
**Source snapshot** · [`91b695c`](https://github.com/harsshadmax/shadowrun3/tree/91b695c66d7d0db74dbd55d77597b6787cb121d8)

## The problem

Coding agents can install dependencies while working on a task. Package installation can run code, so the decision to allow an install deserves a check before the developer relies on the package. The earlier Shadow-Run project observed install behaviour in a controlled environment, collected evidence and applied a deterministic policy.

## How the earlier workflow worked

1. **Propose an install.** The coding agent requests a Python package.
2. **Observe in isolation.** The original prototype ran a simulated package install inside a Docker sandbox with fake data and a local sink.
3. **Record findings.** The prototype collected evidence about what the install did within the sandbox.
4. **Apply the policy.** The decision layer returned `ALLOW`, `BLOCK`, or `ESCALATE` for review. Stricter matching rules took precedence. An incomplete trace could be escalated instead of accepted.
5. **Explain the verdict.** The original dashboard and audit trail showed the decision and its supporting evidence.

## Try the reference demo

Use Python 3.10 or later. Clone the repository, install the two Python dependencies, and run the demo.

```bash
git clone https://github.com/harsshadmax/shadow93.git
cd shadow93
python -m venv .venv
```

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe demo_policy.py
```

**macOS or Linux**

```bash
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python demo_policy.py
```

| Simulated finding | Expected verdict | Why |
|---|---|---|
| Routine install activity | `ALLOW` | The findings passed the policy used for this example. |
| Restricted data access recorded | `BLOCK` | A policy rule denied the observed behaviour. |
| Incomplete trace | `ESCALATE` | The available evidence needs human review. |

The demo passes synthetic findings directly to the policy evaluator. It uses no Docker service or package-execution step. The [original README](https://github.com/harsshadmax/shadowrun3/blob/91b695c66d7d0db74dbd55d77597b6787cb121d8/README.md) documents the wider sandbox, evidence collection, and dashboard. The [original dashboard image](https://github.com/harsshadmax/shadowrun3/blob/91b695c66d7d0db74dbd55d77597b6787cb121d8/evidence/dashboard_overview.jpg) shows how evidence was displayed.

## What’s included

| File | Purpose |
|---|---|
| `shadowrun/policy.py` | Original rule evaluator and verdict precedence. |
| `shadowrun/models.py` | Original data models for findings and trace events. |
| `policies/default.yaml` | Original rules for the package gate. |
| `shadowrun/config.py` | Minimal path configuration for this standalone excerpt. |
| `demo_policy.py` | Three synthetic examples for the jury walkthrough. |
| `requirements.txt` | Dependencies needed to run this excerpt. |

## How this informs the hackathon proposal

The earlier work established a workflow the team could build on: collect evidence, make an explicit decision, and show the reason. The proposal applies that workflow to a live AI assistant. Each routed tool call gets checked before execution using its arguments, source, and permissions. A document can provide information for a summary, while a later action such as sharing restricted data gets its own policy decision.

The proposal’s scope includes common actions such as file reads, messages, and command execution, plus explanations, human review, and a tamper-evident audit trail. This reference demonstrates the earlier decision layer. See the source snapshot for the original implementation and simulation results.
