# EnterpriseFlow AI
### Agentic Enterprise Workflow Automation System

EnterpriseFlow AI is an AI-powered enterprise workflow automation system that processes employee requests using **LangGraph, Google Gemini, Model Context Protocol (MCP), Retrieval-Augmented Generation (RAG), ChromaDB, and FastAPI**.

The system classifies employee requests, retrieves relevant company policies, invokes external tools when required, and introduces a human approval checkpoint before completing sensitive workflows.

## Key Features

- **Agentic Workflow Orchestration:** Uses LangGraph to coordinate multiple workflow nodes and conditional execution paths.
- **AI-Powered Responses:** Integrates Google Gemini to generate contextual natural-language responses.
- **RAG-Based Policy Retrieval:** Uses ChromaDB to retrieve relevant information from enterprise policy documents.
- **MCP Integration:** Uses the Model Context Protocol to connect the agent with external tools.
- **Human-in-the-Loop:** Supports manager approval and rejection before completing sensitive workflows.
- **REST API:** Exposes workflow functionality through FastAPI endpoints.
- **Automated Testing:** Includes pytest-based tests for agents, MCP integration, state management, and workflows.

## System Architecture

```mermaid
flowchart TD
    A[Employee Request] --> B[FastAPI]
    B --> C[LangGraph Orchestrator]

    C --> D[Request Classification]
    D --> E{Request Type}

    E -->|Policy Request| F[RAG Policy Retrieval]
    E -->|Access Request| G[MCP Tool Execution]
    E -->|Combined Request| F
    E -->|General Request| H[General Response]

    F --> G
    G --> I[Human Approval]

    I -->|Approved| J[Gemini Response]
    I -->|Rejected| J

    H --> J
    J --> K[Final API Response]
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core development |
| LangGraph | Agent workflow orchestration |
| Google Gemini | LLM response generation |
| MCP | External tool integration |
| ChromaDB | Vector database |
| RAG | Enterprise policy retrieval |
| FastAPI | REST API development |
| Pydantic | Request validation |
| Pytest | Automated testing |

## Project Structure

```text
EnterpriseFlow-AI/
│
├── agents/
│   └── request_agent.py
│
├── api/
│   └── main.py
│
├── graph/
│   ├── nodes.py
│   ├── state.py
│   └── workflow.py
│
├── llm/
│   └── gemini_client.py
│
├── mcp_client/
│   └── client.py
│
├── mcp_server/
│   └── server.py
│
├── policies/
│   ├── account_security_policy.txt
│   ├── employee_general_policy.txt
│   └── software_access_policy.txt
│
├── rag/
│   └── policy_retriever.py
│
├── tests/
│   ├── test_mcp_client.py
│   ├── test_request_agent.py
│   ├── test_state.py
│   └── test_workflow.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Workflow Explanation

1. **Request Submission:** An employee submits a request through the FastAPI endpoint.
2. **Request Classification:** The request agent identifies the category and determines whether policy retrieval or tool execution is required.
3. **Policy Retrieval:** The RAG component searches enterprise policy documents stored in ChromaDB.
4. **Tool Execution:** For software access requests, the LangGraph workflow invokes an MCP tool to submit an access request.
5. **Human Approval:** The workflow pauses and waits for a manager's approval or rejection.
6. **AI Response Generation:** Google Gemini generates a contextual response using the available workflow information.
7. **API Response:** FastAPI returns the final result to the client.

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/vijaywaidande/EnterpriseFlow-AI.git
cd EnterpriseFlow-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root.

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-3.5-flash-lite
```

Never commit your actual API key to GitHub.

### 5. Run the application

```bash
python -m uvicorn api.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

Interactive Swagger documentation:

`http://127.0.0.1:8000/docs`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Check API health |
| POST | `/requests` | Submit an employee request |
| POST | `/requests/{thread_id}/approval` | Process manager approval or rejection |

### Example Request

**POST `/requests`**

```json
{
  "user_request": "I need MATLAB software access for my engineering work according to company policy."
}
```

An access request returns a thread ID and approval details when manager approval is required.

### Example Approval

**POST `/requests/{thread_id}/approval`**

```json
{
  "decision": "approved",
  "comment": "Approved for engineering work."
}
```

The workflow resumes and generates the final response.

## Running Tests

Execute the complete test suite:

```bash
python -m pytest tests/ -v
```

The test suite covers:

- Request classification
- Agent state management
- MCP client-server communication
- LangGraph workflow execution
- Approval and rejection scenarios

## Current Project Scope and Limitations

- Request classification currently uses rule-based keyword matching.
- MCP access requests are simulated and do not grant actual software permissions.
- Manager approval is implemented through LangGraph interrupts; a dedicated manager UI is not yet available.
- Workflow checkpointing currently uses in-memory storage.
- The included enterprise policies are sample documents for demonstration purposes.
- Authentication, authorization, persistent request storage, and production deployment are future improvements.

## Future Enhancements

- LLM-based intelligent request classification.
- Integration with real enterprise identity and access management systems.
- Persistent workflow state and database integration.
- Dedicated manager approval dashboard.
- Authentication and role-based access control.
- Improved RAG retrieval and document processing.
- Deployment using Docker and cloud infrastructure.

## Author

**Vijay Waidande**

GitHub: [@vijaywaidande](https://github.com/vijaywaidande)

Project Repository: [EnterpriseFlow-AI](https://github.com/vijaywaidande/EnterpriseFlow-AI)

---

*EnterpriseFlow AI demonstrates how agentic AI, workflow orchestration, enterprise knowledge retrieval, tool integration, and human oversight can work together to automate enterprise processes.*