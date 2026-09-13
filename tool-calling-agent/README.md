# LangChain Tool Calling Agent

A small AI agent project built with **LangChain** and **Gemini 2.5 Flash**.

The purpose of this project is to understand the fundamentals of **AI agents and tool calling** using LangChain.

The agent can understand a user's natural-language request, decide which tool is required, execute the tool, and return the result to the user.

## Architecture

```text
User
  ↓
LangChain Agent
  ↓
Gemini 2.5 Flash
  ↓
Tool Selection
  ↓
Python Tool(s)
  ↓
Tool Result
  ↓
Gemini
  ↓
Final Response
```

## Tools

The agent currently has two tools:

### 1. Calculate

Calculates mathematical expressions.

Example:

```text
You: What is 25 * 18?

Agent: 25 * 18 = 450.
```

### 2. Get Employee Information

Returns employee information from a small in-memory employee dataset.

Example:

```text
You: What is Pardeep's role?

Agent: Pardeep's role is Python Developer.
```

## Multiple Tool Calls

The agent can also use multiple tools for a single request.

Example:

```text
You: What is 20 + 30 and what department does Pardeep work in?

Agent: 20 + 30 = 50 and Pardeep works in the Engineering department.
```

In this case, the agent determines that it needs both:

* `calculate`
* `get_employee_info`

## Tech Stack

* Python
* LangChain
* LangChain Google GenAI
* Gemini 2.5 Flash
* python-dotenv

## Project Structure

```text
tool-calling-agent/
│
├── app.py
├── tools.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## Setup

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd tool-calling-agent
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

```bash
source .
```
