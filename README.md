# DeepDive: Research Swarm System

> **Codename**: "Fractal Hive"

DeepDive is an automated deep reading and knowledge extraction architecture based on a **Fractal Parallelism** model. Designed as a "Swarm System," it explodes a given text into a high-resolution Knowledge Graph by coordinating specialized AI agents to analyze texts across multiple dimensions.

## System Architecture

DeepDive refuses to summarize. Instead, it utilizes specialized agents to interrogate a text:
- **Dimensions (The Prompts)**: Define *what* to look for (e.g., Contextual Hologram, Critical Scalpel, Socratic Mirror).
- **Workers (The Agents)**:
  - **Miner (The Eye)**: Extracts raw quotes and evidence.
  - **Critic (The Brain)**: Attacks the evidence looking for logical fallacies and structural blindness.
  - **Connector (The Hand)**: Weaves the extracted insights into an Obsidian-ready graph.
- **Assembler**: A Python script (`swarm_assembler.py`) that organizes the generated fragments into a structured folder with an interconnected index.

## Directory Structure

```
├── .claude/
│   ├── agents/            # Worker definitions (Miner, Critic, Connector, Orchestrator)
│   ├── scripts/           # Python assembler script (swarm_assembler.py)
│   └── Swarm_System_Handbook.md # Internal documentation
├── prompts/               # Dimension definitions (The Inquiry Matrix)
├── SuperBetter_...txt     # Example input text
└── README.md              # Project documentation
```

## How to Use

1. **Trigger the Swarm**:
   Use your AI orchestrator (e.g., Claude Code) to trigger the swarm:
   ```bash
   /swarm-v2 "Topic or Document Name"
   ```
2. **Execution**:
   The orchestrator will run the worker agents across all defined dimensions. Allow the compute-heavy process to complete.
3. **Assembly**:
   Run the assembler script to organize the generated markdown fragments:
   ```bash
   python .claude/scripts/swarm_assembler.py "TopicName"
   ```
4. **Integration**:
   Open the generated `Swarm_[TopicName]_[Date]` directory in Obsidian and navigate through the `00_Swarm_Index.md` file.

## Design Philosophy

The core philosophy of DeepDive is **Problem Consciousness Injection**. By providing structured, high-resolution inquiries across multiple orthogonal dimensions, the system guides AI to produce profound insights rather than generic summaries. Read `prompts/PROMPT_DESIGN_PHILOSOPHY.md` for more details.
