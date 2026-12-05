# ✈️ TripMate AI — Plan Smarter, Travel Better

### Your Personal AI Travel Planner, Powered by Multi-Agent Intelligence

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/LangGraph-Multi--Agent-orange" />
  <img src="https://img.shields.io/badge/LangChain-Framework-green" />
  <img src="https://img.shields.io/badge/Streamlit-Frontend-red?logo=streamlit" />
  <img src="https://img.shields.io/badge/PostgreSQL-Memory-blue?logo=postgresql" />
  <img src="https://img.shields.io/badge/Status-Active-success" />
</p>

<p align="center">
  <b>Stop searching. Start exploring.</b>
  <br/>
  TripMate AI transforms a simple travel request into a complete travel plan using four specialized AI agents working together.
</p>

---

## 🌍 Overview

Planning a trip involves multiple tasks — finding flights, researching hotels, organizing sightseeing activities, managing budgets, and building a practical itinerary.

**TripMate AI** simplifies this entire process through an intelligent multi-agent architecture built using LangGraph.

Instead of relying on a single LLM to handle everything, TripMate delegates responsibilities to specialized agents. Each agent performs a specific task, and the results are passed through a coordinated workflow to generate a comprehensive travel plan.

Whether you're planning a weekend getaway or an international vacation, TripMate helps turn your travel ideas into organized plans.

## ✨ Key Features

| Feature | Description |
|---|---|
| ✈️ Flight Search Agent | Retrieves relevant flight information using AviationStack API integration. |
| 🏨 Hotel Search Agent | Searches for hotel and accommodation information using Tavily. |
| 🗓️ Itinerary Agent | Generates a structured travel itinerary based on the user's requirements and search results. |
| 🤖 Final Response Agent | Combines the collected information into a unified travel plan. |
| 🧠 Persistent Memory | Uses PostgreSQL and LangGraph Checkpointing to maintain conversation state. |
| ⚡ Multi-Agent Workflow | Coordinates four specialized agents through a LangGraph StateGraph. |
| 📡 Real-Time Information | Integrates external APIs and web search for travel-related information. |
| 💻 Interactive Dashboard | Provides a Streamlit interface with live agent execution updates. |
| 📥 Download Travel Plans | Generates and saves travel plans in Markdown format. |

## 🏗️ System Architecture

TripMate AI follows a sequential multi-agent architecture orchestrated by LangGraph.

### Agent Workflow

```mermaid
flowchart TD
    A([User Travel Request]) --> B[Flight Search Agent]
    B --> C[Hotel Search Agent]
    C --> D[Itinerary Planning Agent]
    D --> E[Final Response Agent]
    E --> F([Complete Travel Plan])

    B -.-> G[(Shared State)]
    C -.-> G
    D -.-> G
    E -.-> G

    G <--> H[(PostgreSQL Checkpointer)]
```

### How It Works

**1. Flight Search Agent ✈️**

- Receives the user's travel requirements.
- Uses the AviationStack integration to retrieve flight information.
- Stores the retrieved results in the shared workflow state.

**2. Hotel Search Agent 🏨**

- Uses the Tavily Search tool to find relevant accommodation information.
- Retrieves hotel-related search results.
- Updates the shared state with hotel information.

**3. Itinerary Planning Agent 🗓️**

- Receives flight and hotel information.
- Uses the LLM to understand the travel requirements.
- Generates a structured itinerary based on the available information.

**4. Final Response Agent 🤖**

- Combines flight details, hotel information, and the generated itinerary.
- Produces the final consolidated travel response.

**5. Persistent Memory 🧠**

- Uses PostgreSQL as the LangGraph checkpoint storage.
- Maintains conversation state using thread-based identification.
- Allows the application to resume conversations using the same thread ID.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Agent Orchestration | LangGraph |
| LLM Framework | LangChain |
| Language Model | Configured through LangChain |
| Frontend | Streamlit |
| Database | PostgreSQL |
| Database Integration | Psycopg |
| Web Search | Tavily API |
| Flight Information | AviationStack API |
| Environment Management | Python-dotenv |
| API Integration | REST APIs |

## 📂 Project Structure

```text
TripMate-AI-Plan-Smarter-Travel-Better/
│
├── mcp/
│   └── MCP-related integrations
│
├── tools/
│   ├── tavily_tool.py
│   └── flight_tool.py
│
├── travel_plans/
│   └── Generated travel plans
│
├── frontend.py
│
├── main.py
│
├── requirements.txt
│
├── .env
│
├── .gitignore
│
└── README.md
```

## ⚙️ Installation & Setup

Follow these steps to run TripMate AI locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Pratik1017/TripMate-AI-Plan-Smarter-Travel-Better.git

cd TripMate-AI-Plan-Smarter-Travel-Better
```

### 2. Create a Virtual Environment

```bash
python -m venv langgraph_env
```

Activate the environment:

**Windows**

```bash
langgraph_env\Scripts\activate
```

**macOS / Linux**

```bash
source langgraph_env/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure PostgreSQL

Make sure PostgreSQL is installed and running.

Create a database:

```sql
CREATE DATABASE langgraph_memory_demo;
```

Remember your PostgreSQL username, password, and port.

### 5. Configure Environment Variables

Create a `.env` file in the root directory.

Add your API credentials:

```env
GROQ_API_KEY=your_groq_api_key

TAVILY_API_KEY=your_tavily_api_key

AVIATIONSTACK_API_KEY=your_aviationstack_api_key

DATABASE_URL=postgresql://postgres:your_password@localhost:5433/langgraph_memory_demo
```

Make sure the LLM API key matches the provider configured in your `main.py`.

**Important:** Never upload your `.env` file or expose API credentials on GitHub.

### 6. Get Your API Keys

| Service | Purpose | Get API Key |
|---|---|---|
| Groq | LLM inference (if configured) | https://console.groq.com |
| Tavily | Web search | https://tavily.com |
| AviationStack | Flight information | https://aviationstack.com |

### 7. Run the Application

**Option A: Run the Multi-Agent System in Terminal**

```bash
python main.py
```

Enter your travel requirements when prompted.

**Option B: Launch the Streamlit Application**

```bash
streamlit run frontend.py
```

Open the local Streamlit URL displayed in your terminal.

## 💡 Example Use Case

Try giving TripMate AI this travel request:

```text
Plan a complete 7-day trip to Japan.

Requirements:
- Departure from Mumbai, India
- Destination: Tokyo and nearby attractions
- Duration: 7 days
- Total budget: ₹2,00,000
- Include flight information
- Suggest suitable hotels
- Create a day-wise sightseeing itinerary
- Provide a complete travel plan
```

### Expected Workflow

```text
User Request
     |
     ▼
Flight Information
     |
     ▼
Hotel Recommendations
     |
     ▼
Day-wise Itinerary
     |
     ▼
Final Consolidated Travel Plan
```

The Streamlit interface displays the agent execution process and allows users to download their generated travel plan.

## 🧠 Core Concepts Implemented

This project demonstrates practical implementation of several important concepts in modern AI engineering:

- **Agentic AI:** Dividing complex tasks among specialized AI agents.
- **LangGraph:** Building and orchestrating stateful multi-agent workflows.
- **State Management:** Passing structured information between agents.
- **Tool Integration:** Connecting external APIs and web search tools.
- **LLM Orchestration:** Using language models for itinerary generation and response synthesis.
- **Persistent Checkpointing:** Maintaining conversation state through PostgreSQL.
- **Streaming:** Displaying agent execution updates in the Streamlit interface.
- **Prompt Engineering:** Structuring LLM instructions for travel planning.

## 🚀 Future Enhancements

Some exciting features that can make TripMate AI even more powerful:

- [ ] Add a dedicated budget optimization agent.
- [ ] Integrate Google Maps for location-based recommendations.
- [ ] Add weather forecasting for travel destinations.
- [ ] Implement restaurant and local attraction recommendations.
- [ ] Add currency conversion and expense estimation.
- [ ] Introduce parallel agent execution for faster responses.
- [ ] Implement human-in-the-loop travel plan approval.
- [ ] Add PDF export for generated itineraries.
- [ ] Integrate hotel and flight booking providers.
- [ ] Add RAG-based destination knowledge retrieval.

## 🎥 Project Demo

Check out the project demonstration:

[▶️ Watch TripMate AI Demo](https://github.com/Pratik1017/TripMate-AI-Plan-Smarter-Travel-Better/blob/main/Demo%20of%20TripMate%20AI%20Agent.mp4)

## 👨‍💻 Author

**Pratik Deshmukh**

Aspiring Data Scientist | Machine Learning Engineer | Agentic AI Developer

- GitHub: https://github.com/Pratik1017
- LinkedIn: https://www.linkedin.com/in/pratikrdeshmukh/
- Email: pratikrdeshmukh9@gmail.com

---

<p align="center">
  <b>✈️ TripMate AI — Plan Smarter, Travel Better.</b>
  <br/>
  Built with Python, LangGraph, LangChain and AI.
  <br/><br/>
  ⭐ If you find this project interesting, consider giving it a star!
</p>
