# Workforce Impact Intelligence

## Process × Role × Skill × AI Impact

A workforce intelligence application that models the relationships between **business processes, activities, roles and skills**, then evaluates how AI automation of an activity can cascade through the workforce.

The application combines a persistent PostgreSQL knowledge layer, FastAPI backend, deterministic workforce impact rules, and a locally running Gemma 2B LLM to produce explainable workforce impact analysis.

---

## 1. Problem Statement

AI automation does not affect an isolated task.

When an activity becomes automated, it can affect:

* The roles performing that activity
* The skills required by those roles
* The demand for existing skills
* Emerging skills required to work alongside AI
* Future workforce requirements

This application provides a connected model for exploring those relationships.

For example:

```text
Activity
   ↓
AI Automation
   ↓
Affected Roles
   ↓
Role Skills
   ↓
Skill Changes
   ↓
Future Workforce Change
```

---

## 2. What the Application Does

The evaluator can navigate the intelligence graph in multiple directions.

### Process → Roles

Select a process and identify the roles involved in its activities.

### Role → Processes + Skills

Select a role and view:

* Processes performed
* Activities involved
* Required skills

### Skill → Roles

Select a skill and identify every role requiring that skill.

### Activity → AI Impact

Select an activity and analyze:

* AI opportunity
* Automation score
* Affected roles
* Skill impact
* Future workforce change

### AI Workforce Explanation

The structured impact analysis can then be passed to a locally running **Gemma 2B** model to generate an enterprise-readable explanation.

---

# 3. Architecture

```text
┌─────────────────────────────────────────────┐
│              STREAMLIT FRONTEND             │
│                                             │
│ Activity selection                          │
│ Impact visualization                        │
│ Role / skill information                    │
│ AI workforce explanation                    │
└──────────────────────┬──────────────────────┘
                       │ HTTP
                       ▼
┌─────────────────────────────────────────────┐
│               FASTAPI BACKEND               │
│                                             │
│ Process APIs                                │
│ Role APIs                                   │
│ Skill APIs                                  │
│ Activity APIs                               │
│ Cascading impact API                        │
│ AI explanation API                          │
└──────────────────────┬──────────────────────┘
                       │
             ┌─────────┴──────────┐
             ▼                    ▼
┌──────────────────────┐   ┌──────────────────┐
│   INTELLIGENCE       │   │   LOCAL LLM      │
│       LAYER          │   │                  │
│                      │   │    Gemma 2B      │
│ Impact rules         │   │    via Ollama    │
│ Cascade analysis     │   │                  │
│ Skill classification │   │ Explanation      │
│ Future change rules  │   │ generation       │
└──────────┬───────────┘   └──────────────────┘
           │
           ▼
┌─────────────────────────────────────────────┐
│             POSTGRESQL DATABASE             │
│                                             │
│ Industry                                    │
│ Value Chain                                 │
│ Process                                     │
│ Activity                                    │
│ Role                                        │
│ Skill                                       │
│ AI Opportunity                              │
│ Future Change                               │
│ Source                                      │
│                                             │
│ Many-to-many relationships:                 │
│ Activity ↔ Role                             │
│ Role ↔ Skill                                │
└─────────────────────────────────────────────┘
```

---

# 4. Technology Stack

| Layer               | Technology        |
| ------------------- | ----------------- |
| Frontend            | Streamlit         |
| Backend             | FastAPI           |
| API server          | Uvicorn           |
| Database            | PostgreSQL        |
| ORM                 | SQLAlchemy        |
| LLM                 | Gemma 2B          |
| Local model runtime | Ollama            |
| HTTP communication  | REST / JSON       |
| Language            | Python            |
| API documentation   | OpenAPI / Swagger |

All major components can run locally without requiring a paid AI service.

---

# 5. Data Model

The core knowledge graph is represented using a relational model.

```text
Industry
   │
   ▼
Value Chain
   │
   ▼
Process
   │
   ▼
Activity
   │
   ├──────────────► Role
   │                 │
   │                 ▼
   │               Skill
   │
   ├──────────────► AI Opportunity
   │
   └──────────────► Future Change
```

### Many-to-many relationships

An activity can involve multiple roles:

```text
Activity
   ├── Payroll Analyst
   ├── Payroll Specialist
   └── HR Operations Specialist
```

A role can require multiple skills:

```text
Payroll Analyst
   ├── SQL
   ├── Excel
   ├── Data Analysis
   ├── Reporting
   └── Exception Management
```

This allows the application to navigate the graph in both directions.

---

# 6. Impact Analysis

The cascading impact engine uses structured application logic rather than asking the LLM to invent the workforce analysis.

For an activity, the system evaluates:

```text
AI Opportunity
      ↓
Automation Score
      ↓
Affected Roles
      ↓
Associated Skills
      ↓
Skill Classification
      ↓
Future Change
```

Skills can be classified as:

### Declining

Skills where manual demand is expected to decrease because the associated activity becomes automated.

### Stable

Skills that remain important despite automation.

### Emerging

Capabilities expected to become more important as AI becomes part of the workflow.

This provides a structured and traceable basis for the final AI explanation.

---

# 7. Local LLM Integration

The application uses **Gemma 2B through Ollama**.

The LLM is not responsible for retrieving the database relationships or calculating the primary impact score.

Instead:

```text
PostgreSQL
    ↓
FastAPI
    ↓
Structured Impact Analysis
    ↓
Gemma 2B
    ↓
Workforce Explanation
```

This separation makes the system more predictable and allows the structured analysis to be inspected independently from the generated explanation.

It also means the LLM can be replaced with another locally runnable model without redesigning the database or impact engine.

---

# 8. Example Analysis

Example activity:

**Employee Data Validation**

AI opportunity:

**Automated Data Validation**

Automation score:

**85%**

The application identifies affected roles such as:

* Payroll Analyst
* Payroll Specialist
* HR Operations Specialist

The resulting skill analysis can identify:

```text
Declining
    Data Validation

Stable
    SQL
    Reporting
    Data Analysis
    Excel
    Payroll Rules
    Exception Management

Emerging
    Data Quality
```

The structured analysis is then provided to Gemma 2B to generate an explanation of the workforce implications.

---

# 9. API Endpoints

## Processes

```text
GET /processes/
GET /processes/{process_id}
GET /processes/{process_id}/roles
```

## Roles

```text
GET /roles/
GET /roles/{role_id}
GET /roles/{role_id}/processes
GET /roles/{role_id}/skills
```

## Skills

```text
GET /skills/
GET /skills/{skill_id}
GET /skills/{skill_id}/roles
```

## Activities

```text
GET /activities/
GET /activities/{activity_id}/impact
GET /activities/{activity_id}/cascade
```

## AI

```text
POST /ai/explain
```

## Health

```text
GET /health
```

Interactive API documentation is automatically provided by FastAPI.

---

# 10. Project Structure

```text
workforce-impact-intelligence/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   └── ...
│
├── frontend/
│   └── app.py
│
├── scripts/
│   ├── create_tables.py
│   └── seed_data.py
│
├── .gitignore
├── requirements.txt
└── README.md
```

---

# 11. Installation

## Prerequisites

Install:

* Python 3
* PostgreSQL
* Ollama
* Git

Clone the repository:

```bash
git clone https://github.com/ShubhamG2003/workforce_intelligence.git
cd workforce_intelligence
```

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

# 12. Database Setup

Create the PostgreSQL database:

```bash
createdb workforce_intelligence
```

If PostgreSQL authentication requires a specific user:

```bash
psql -h localhost -U shubham -d workforce_intelligence
```

The project includes scripts for creating the database tables and loading the demonstration dataset.

Create tables:

```bash
python3 -m scripts.create_tables
```

Seed the data:

```bash
python3 -m scripts.seed_data
```

The seed process creates the persistent intelligence dataset used by the application.

---

# 13. Ollama Setup

Install Ollama and obtain the Gemma model.

Verify that the model is available:

```bash
ollama list
```

The application expects:

```text
gemma:2b
```

If required:

```bash
ollama pull gemma:2b
```

Start Ollama if it is not already running.

---

# 14. Running the Application

## Start the FastAPI backend

From the project root:

```bash
uvicorn backend.main:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

FastAPI documentation:

```text
http://127.0.0.1:8000/docs
```

---

## Start the Streamlit frontend

In a second terminal:

```bash
source .venv/bin/activate
streamlit run frontend/app.py
```

The Streamlit application will normally be available at:

```text
http://localhost:8501
```

---

# 15. Demonstration Flow

A recommended demonstration is:

### Step 1

Open the Streamlit application.

### Step 2

Select:

**Employee Data Validation**

### Step 3

Click:

**Analyze Cascading Impact**

### Step 4

Show:

**AI Opportunity**

```text
Automated Data Validation
Automation Score: 85%
```

### Step 5

Show the affected roles.

### Step 6

Show the skill impact:

```text
Declining → Data Validation
Stable    → Existing operational/analytical skills
Emerging  → Data Quality
```

### Step 7

Show future workforce change.

### Step 8

Click:

**Generate AI Explanation**

### Step 9

Explain that Gemma 2B converts the structured analysis into an enterprise-readable workforce explanation.

---

# 16. Design Decisions

### Why PostgreSQL?

The problem contains strongly structured relationships between business entities. PostgreSQL provides persistence, relational integrity and efficient relationship queries without requiring a dedicated graph database.

### Why a relational model instead of a graph database?

The current problem is highly relational and contains clear many-to-many relationships. PostgreSQL is sufficient for the demonstrated graph navigation while keeping deployment simple.

### Why deterministic impact rules?

Workforce impact should be traceable to the underlying activity, role and skill data. Deterministic rules provide a reproducible baseline instead of relying entirely on probabilistic LLM output.

### Why a local LLM?

The assignment requires a reproducible solution without depending on a paid API. Ollama + Gemma 2B provides local inference and keeps the AI component portable.

### Why separate structured analysis from LLM explanation?

This prevents the LLM from becoming the source of truth for the underlying workforce graph.

The application first determines the structured impact and then uses the LLM as an explanation layer.

---

# 17. Reproducibility

The application is designed so that the core intelligence persists in PostgreSQL rather than being stored only in application memory.

Restarting the frontend or backend does not destroy the underlying dataset.

The database can be reconstructed using:

```bash
python3 -m scripts.create_tables
python3 -m scripts.seed_data
```

The local LLM can also be reproduced using Ollama and the specified Gemma model.

---

# 18. Limitations

This is a demonstration intelligence system rather than a production workforce planning platform.

The impact rules are based on the structured demonstration dataset and defined reasoning rules. In a production implementation, these could be expanded using:

* Historical workforce data
* Job descriptions
* Skills taxonomies
* Process mining data
* External labour-market data
* Human validation
* More sophisticated AI evaluation
* Confidence scoring
* Versioned research sources

The architecture is designed so these additional data sources can be incorporated without changing the fundamental Process → Activity → Role → Skill model.

---

# 19. Future Enhancements

Potential extensions include:

* Interactive graph visualization
* Role-level workforce risk scoring
* Skill gap detection
* Reskilling recommendations
* Confidence scoring
* Research-source retrieval using RAG
* Process-level automation forecasting
* Scenario comparison between different AI adoption levels
* Historical tracking of workforce changes
* Human approval and feedback loops

---

## 20. Summary

Workforce Impact Intelligence demonstrates how enterprise AI can be used beyond a simple chatbot.

The application combines:

```text
Enterprise Process Modeling
          +
Relational Intelligence Graph
          +
Deterministic Impact Analysis
          +
Local LLM Reasoning
          +
Interactive Web Application
```

to answer a practical enterprise question:

> **If AI automates this activity, what happens to the roles, skills and future workforce?**
