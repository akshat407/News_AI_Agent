# 📰 News AI Agent

An intelligent AI-powered agent that fetches and summarizes the latest news based on user queries using LLMs, tools, and real-time search.

---

## 🚀 Features

- 🔍 Fetches **real-time news** using custom tools
- 🤖 Uses **LLM + ReAct Agent** for reasoning and decision making
- 🧠 Supports **tool-based querying (RAG-style flow)**
- ⚡ Modular architecture (Agents, Tools, Services)
- 📡 Easily extendable with more APIs/tools

---

## 🏗️ Tech Stack

- **Python 3.11**
- **LangChain**
- **LLM APIs** (OpenAI / Groq / Anthropic)
- **Custom Tools**
- **Virtual Environment (venv)**

---

## 📂 Project Structure
News-AI-Agent/
│
├── app/
│ ├── agents/
│ │ └── agent.py # ReAct agent setup
│ │
│ ├── services/
│ │ └── llm_service.py # LLM configuration
│ │
│ ├── tools/
│ │ └── news_search.py # News fetching tool
│ │
│ └── main.py # Entry point
│
├── .env # API keys (ignored)
├── .gitignore
├── requirements.txt
└── README.md



---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone https://github.com/your-username/news-ai-agent.git
cd news-ai-agent 


python3.11 -m venv venv
source venv/bin/activate   # Mac/Linux

pip install -r requirements.txt

OPENAI_API_KEY=your_key_here
GROQ_API_KEY=your_key_here

python -m app.main
