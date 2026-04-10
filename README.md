# Federal Contract Intelligence Chatbot
### Built by Joseph Benson | Benson Analytics

An AI-powered full stack web application that lets users ask natural language 
questions about $110+ billion in real federal contract data and receive 
instant, data-driven answers powered by Claude AI.

---

## Demo

**User:** "Which agency spent the most on contracts?"

**AI:** "The Department of Defense obligated **$37.8 billion** ($37,829,349,335) 
in FY2026 federal contracts, making it the top-spending agency by a significant 
margin. This represents about 34% of the total $110.2 billion in federal contract 
spending across all 65 agencies. The Department of Defense spent nearly $12.4 
billion more than the second-highest spender, the Department of Veterans Affairs 
($25.4 billion)."

---

## What It Does

Users type any question about federal contracts in plain English and get 
accurate, specific answers backed by real data:

- *"Which agency spent the most on contracts?"*
- *"Who are the top 5 contractors by award value?"*
- *"How many high risk contracts are expiring soon?"*
- *"Which contractors work with the Department of Defense?"*
- *"Compare NASA and EPA spending"*
- *"What is the total obligated value of all contracts?"*

---

## Screenshots

### Chat Interface
![Chat Interface](screenshots/chat_interface.png)

### Sample Response
![Sample Response](screenshots/sample_response.png)

---

## Architecture
User types question
↓
React Frontend (Vite)
↓
FastAPI Backend (Python)
↓
Data Query Layer (pandas + parquet)
— Pulls relevant stats from 1,099,231 contracts
— Filters by agency, contractor, risk, date
↓
Claude API (claude-sonnet-4)
— Receives question + real data context
— Returns grounded, accurate answer
↓
Response streams back to user
---

## Key Stats

| Metric | Value |
|---|---|
| Total Contracts | 1,099,231 |
| Total Obligated Value | $110.2 Billion |
| Agencies Tracked | 65 |
| Unique Contractors | 30,239 |
| High Risk Contracts | 23,454 |
| Data Source | USASpending.gov FY2026 |

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React 18, Vite, Axios |
| Backend | FastAPI, Python 3.13 |
| AI | Anthropic Claude (claude-sonnet-4) |
| Data | pandas, pyarrow (parquet) |
| Styling | Custom CSS, dark theme |

---

## Project Structure
federal-contract-chatbot/
│
├── backend/
│   ├── main.py         # FastAPI app with CORS and chat endpoints
│   ├── query.py        # Pandas data queries on 1M+ contract records
│   ├── claude.py       # Claude API integration with data context
│   └── models.py       # Pydantic request/response models
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx     # Main React component with chat UI
│   │   └── App.css     # Dark theme styling
│   ├── package.json
│   └── index.html
│
├── data/               # Parquet files from automated-report-generator
├── requirements.txt
├── README.md
└── .gitignore
---

## How to Run

### Prerequisites
- Python 3.10+
- Node.js 18+
- Anthropic API key
- Contract data parquet file from Portfolio Project 1

### Backend Setup

**1. Clone the repository**
```bash
git clone https://github.com/SuperJoeTendo/federal-contract-chatbot.git
cd federal-contract-chatbot
```

**2. Create virtual environment**
```bash
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Set environment variables**
```bash
setx ANTHROPIC_API_KEY "your-api-key-here"   # Windows
export ANTHROPIC_API_KEY="your-api-key-here"  # Mac/Linux
```

**5. Update data path in `backend/query.py`**
Point `PARQUET_PATH` to your local contracts_clean.parquet file
from Portfolio Project 1 (automated-report-generator)

**6. Start the backend**
```bash
cd backend
uvicorn main:app --reload
```
Backend runs at http://127.0.0.1:8000

### Frontend Setup

**1. Install dependencies**
```bash
cd frontend
npm install
```

**2. Start the frontend**
```bash
npm run dev
```
Frontend runs at http://localhost:5173

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | Health check |
| GET | /stats | Portfolio summary stats |
| POST | /chat | Send message, get AI response |
| DELETE | /conversation/{id} | Clear conversation history |

---

## Related Projects

This is Part 4 of a data and AI engineering portfolio:

| Project | Description | Repo |
|---|---|---|
| Project 1 | Automated Contract Report Pipeline | automated-report-generator |
| Project 2 | Federal Spending Forecast ML Model | federal-spending-forecast |
| Project 3 | Contract Intelligence Dashboard | federal-contract-intelligence |
| Project 4 | AI Contract Intelligence Chatbot | federal-contract-chatbot |

Each project builds on the same USASpending.gov dataset demonstrating 
a complete data and AI workflow: **ingest → model → visualize → chat**

---

## About

Built by **Joseph Benson** as Portfolio Project 4 demonstrating full stack 
AI engineering — React frontend, FastAPI backend, Claude AI integration, 
and real-time data querying on 1M+ government contract records.

- LinkedIn: linkedin.com/in/josephbenson11
- GitHub: github.com/SuperJoeTendo
- Email: jbenso11@yahoo.com

---

*This project uses publicly available federal contract data from 
USASpending.gov. No proprietary or sensitive data is included 
in this repository.*