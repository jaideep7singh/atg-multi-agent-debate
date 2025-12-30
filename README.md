# ATG Technical Assignment — Multi-Agent Debate System

## Overview
This project implements a structured multi-agent debate system inspired by
LangGraph-style Directed Acyclic Graph (DAG) workflows.

Two AI agents (AgentA and AgentB) debate a user-provided topic for exactly
8 rounds with strict turn control, memory tracking, validation, logging,
and a final judge decision.

The application runs entirely through a Command Line Interface (CLI).

---

## Debate Workflow (LangGraph Mapping)

Although implemented in a simplified form, the system maps directly to
LangGraph concepts as follows:

- **UserInputNode**  
  Accepts the debate topic via CLI and validates input.

- **CoordinatorNode (Round Controller)**  
  Enforces strict alternation between agents and ensures exactly 8 rounds.

- **AgentA & AgentB**  
  Two agents with different personas (Scientist vs Philosopher) that
  generate arguments only on their assigned turns.

- **MemoryNode**  
  Stores structured debate history and prevents repeated arguments.

- **JudgeNode**  
  Reviews the full debate, produces a summary, and declares a winner
  with justification.

- **LoggerNode**  
  Logs every round, state transition, and final judgment to a persistent file.

---

## Features Implemented

- Exactly **8 rounds** (4 turns per agent)
- Strict turn enforcement (no out-of-order execution)
- Duplicate argument detection
- Debate memory tracking
- Final judge summary and winner declaration
- JSONL logging with timestamps
- Clean CLI-based execution

---

## How to Run

```bash
python run_debate.py
