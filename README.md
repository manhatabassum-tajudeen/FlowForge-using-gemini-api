# FlowForge

FlowForge is an AI-powered workflow automation builder that converts natural language into structured automation pipelines.

Inspired by tools like Zapier, Make, and n8n, the platform allows users to describe workflows in plain English and visualize them as automation flows.

Example:

```txt
"When someone submits a support form, send a welcome email and notify Discord."
```

The system extracts:

* triggers
* actions
* workflow steps

and converts them into structured workflow JSON.

---

## Features

* AI-powered workflow generation
* Natural language → workflow conversion
* Workflow visualization
* Workflow simulation
* Live execution logs
* FastAPI backend
* React + Tailwind frontend
* Gemini API integration

---

## Tech Stack

### Frontend

* React
* Vite
* Tailwind CSS

### Backend

* FastAPI
* Python

### AI

* Gemini API

---

## Example Workflow

### Input

```txt
When a customer signs up, send a welcome email and notify Slack.
```

### Output

```json
{
  "trigger": "Customer Signup",
  "actions": [
    "Send Welcome Email",
    "Notify Slack"
  ]
}
```

---

## Project Status

This project is currently an MVP/prototype built during a hackathon-style development cycle.

Some API functionality and integrations are still being improved.

---

## Run Locally

### Backend

```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

---

Built by Manha Tabassum Tajudeen
