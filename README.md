# Agentic AI with AutoGen – Day 4 Labs

Hands-on exercises demonstrating Multi-Agent AI using Microsoft's AutoGen framework.

---

## Prerequisites

- Python 3.10+
- VS Code
- OpenAI API Key (or Azure OpenAI)

---

## Clone Repository

```bash
git clone https://github.com/digibhatia/Agentic-AI-AutoGen-Day4.git
```

---

## Create Virtual Environment

Windows

```bash
python -m venv venv
venv\Scripts\activate
```

Mac/Linux

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Create .env

```
OPENAI_API_KEY=your_openai_api_key
```

---

## Labs

### Lab 1 – Two Agent Conversation

Run

```bash
python lab1_two_agent.py
```

Concepts

- AssistantAgent
- UserProxyAgent
- Agent-to-Agent Conversation
- System Prompt
- Conversation Termination

---

### Lab 2 – Tool Calling

Run

```bash
python lab2_tool_calling.py
```

Concepts

- Function Calling
- Tool Registration
- Deterministic Business Logic
- LLM + Python Integration

---

### Lab 3 – Supervisor Pattern

Run

```bash
python lab3_supervisor_pattern.py
```

Concepts

- Coordinator Agent
- Specialist Agents
- Routing
- Multi-Agent Architecture

---

## Folder Structure

```
Agentic-AI-AutoGen-Day4
│
├── config.py
├── lab1_two_agent.py
├── lab2_tool_calling.py
├── lab3_supervisor_pattern.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

## Learning Outcomes

By the end of these labs, learners will understand:

- Multi-Agent Systems
- AutoGen Framework
- AssistantAgent
- UserProxyAgent
- Tool Calling
- Agent Routing
- Supervisor Pattern
- Enterprise Agent Orchestration

---

Created for Agentic AI Corporate Training.
