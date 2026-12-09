# ✈️ AI Agent Planner — Multi-Agent Travel Planner with LangGraph & OpenRouter

An open-source AI travel assistant that transforms natural-language trip requests into actionable travel plans, complete with flight options, accommodation ideas, and a structured day-by-day itinerary. Powered by a multi-agent LangGraph workflow with OpenRouter as the LLM gateway.

## Why this project?

Trip planning often requires juggling multiple websites, tools, and spreadsheets. AI Agent Planner unifies that process into a single experience by coordinating specialized agents:

- a flight-research agent,
- a hotel-discovery agent,
- an itinerary-planning agent, and
- a response-formatter agent,

all orchestrated through a LangGraph state machine.

## Features

- ✈️ Flight suggestions via AviationStack
- 🏨 Hotel recommendations via Tavily search
- 🧠 Multi-agent orchestration with LangGraph
- 📝 Structured travel itinerary generation
- 🌐 FastAPI backend with a lightweight web UI
- 💾 Conversation state persistence using PostgreSQL
- ⚡ LLM-powered responses through OpenRouter
- 🔀 Model-agnostic routing (swap between providers with a single environment variable)

## Tech Stack

- Python 3.10+
- FastAPI
- Jinja2 + HTML/CSS/JavaScript frontend
- LangGraph
- LangChain
- OpenRouter (LLM gateway)
- PostgreSQL
- Tavily API
- AviationStack API

## Project Structure

```text
.
├── app.py                # FastAPI application entry point
├── backend.py            # LangGraph multi-agent travel workflow
├── requirements.txt      # Python dependencies
├── static/               # Frontend assets (CSS, JS)
├── templates/            # HTML templates
└── tools/                # Flight and web-search integrations