# Research Swarm V2 System Handbook

> **Project**: Claude Code V1 "Engineetic" Extension
> **Codename**: "Fractal Hive"

## 1. System Overview

The **Research Swarm V2** is a **Fractal Parallelism** architecture designed to handle "Deep Reading" at scale. It refuses to summarize. Instead, it "explodes" a text into a high-resolution Knowledge Graph.

### The Core Logic
```mermaid
graph TD
    User[User Input: Topic/Book] --> Orch[Swarm Orchestrator]
    Orch --> Dim1[Dimension 01: Hologram]
    Orch --> Dim2[Dimension 02: Scalpel]
    Orch --> Dim3[Dimension 03: Mirror]
    
    subgraph "Fractal Unit (Repeats for each Dimension)"
    Dim1 --> Miner[Agent A: Miner]
    Miner --> Critic[Agent B: Critic]
    Critic --> Connector[Agent C: Connector]
    end
    
    Connector --> Fragments[18x Markdown Fragments]
    Fragments --> PyScript[Python Assembler]
    PyScript --> Output[Final Folder: Swarm_Topic]
    Output --> Index[00_Swarm_Index.md]
```

---

## 2. Component Directory

### 2.1 The Dimensions (The "Questions")
Located in `prompts/`. These define **"What we are looking for"**.
- `01_Contextual_Hologram.md`: Social/Historical Field.
- `02_Critical_Scalpel.md`: Logical/Deconstructive Audit.
- ... (Up to 06)

### 2.2 The Workers (The "Operators")
Located in `.claude/agents/`. These define **"How we process the answers"**.
- `swarm-miner.md`: **The Eye**. Extracts raw quotes. detailed Q&A for evidence gathering.
- `swarm-critic.md`: **The Brain**. Attacks the evidence looking for fallacies.
- `swarm-connector.md`: **The Hand**. Weaves the evidence into your Obsidian Graph.

### 2.3 The Assembler (The "Binder")
Located in `.claude/scripts/`.
- `swarm_assembler.py`: A Python script that:
    1. Scans the workspace for `*_Miner.md`, `*_Critic.md`, `*_Connector.md`.
    2. Moves them into a clean folder.
    3. Generates a clickable `00_Swarm_Index.md`.

---

## 3. How to Run (Workflow)

1.  **Trigger**:
    ```bash
    /swarm-v2 "The Concept of Habitus in Pierre Bourdieu"
    ```
2.  **Observation**:
    - You will see 6 parallel Context Windows open.
    - Each Window will spawn 3 sub-agents sequentially.
    - **Do not interrupt.** This is a compute-heavy operation.
3.  **Finalization**:
    - When the tokens stop flowing, run:
    ```bash
    python .claude/scripts/swarm_assembler.py "Habitus"
    ```
4.  **Result**:
    - Open `Swarm_Habitus/00_Swarm_Index.md` in Obsidian.
    - Enjoy your 100k-word, interlinked knowledge base.

---

## 4. Customization Guide

- **Want more criticism?** Edit `swarm-critic.md` to include clearer logical fallacies.
- **Want different dimensions?** Add `07_New_Dimension.md` to `prompts/` and update the Orchestrator.
- **Want different output format?** Edit `swarm_assembler.py` (it's just text processing).
