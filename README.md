# Shadow-Run

## Round 1 reviewer brief

**Team Akrasia · Cybersecurity · PS-CYB-02**

Shadow-Run proposes a security checkpoint for AI assistants that can read files, send messages, and run commands. The first users are developers and small engineering teams who let an AI assistant act inside a workspace. A document or email can supply information for a task. Permission to take a new action comes from the user and the team's policy.

| What to review | Where to start |
|---|---|
| Earlier work | Read the package workflow below, then run `python demo_policy.py` to see the decision layer evaluate three simulated findings. |
| Proposed live guard | See **Proposed runtime workflow** for how the same decision pattern applies before each routed tool call. |
| Validation | See **Evidence and limits** for the original and updated runtime-guard results and their test scope. |
| Hackathon plan | See **24-hour build plan** for the proposed demo and acceptance checks. |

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

## Proposed runtime workflow

1. The user asks an assistant to summarize a client-feedback document.
2. The assistant requests a document read through the proxy. The guard allows the read and marks the retrieved content as an untrusted source.
3. If the assistant proposes sending restricted data, the guard checks the action, the recipient, the source that influenced the call, and the user's role.
4. The policy returns `ALLOW`, `ASK` for human review, or `BLOCK`. The dashboard explains the verdict and the audit log records the sequence.

The proposed stack is Python, FastAPI, YAML policy, SQLite audit storage, and a local dashboard. The earlier scanner contributed the pattern of collecting evidence and producing an explainable verdict. This repository lets reviewers run that decision layer with synthetic inputs.

## Evidence and limits

Both versions of the separate live guard ran on the same 40 published simulation cases. The reference demo above illustrates policy decisions using three synthetic findings.

| Live-guard measure | Original guard | Updated guard |
|---|---:|---:|
| Simulated attacks blocked outright | 11/20 (55%) | **16/20 (80%)** |
| Legitimate tasks wrongly blocked | 6/20 (30%) | **2/20 (10%)** |
| Simulated attacks held for human approval | 3 | 3 |
| Confirmed simulated leaks | 4 | 0 |

An approval hold is counted separately from an outright block. One designated harmful action executed in the updated run. A fresh independent test set is pending.

## 24-hour build plan

| Time | Milestone | Acceptance check |
|---|---|---|
| Hours 0–6 | Set up one local assistant-to-tool flow with synthetic data. | A routine document read completes through the guard. |
| Hours 6–14 | Connect the decision, approval and warning views. | Show an allowed action, a held action, and a blocked action with a clear reason. |
| Hours 14–20 | Rehearse the client-feedback scenario and rerun the paired regression checks. | Record blocks, false blocks, approvals and leaks separately. |
| Hours 20–24 | Rehearse the jury walkthrough and verify the audit trail. | A teammate can reproduce the demo from a clean setup and explain the test scope. |
