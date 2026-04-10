// frontend/src/App.jsx
import { useState, useRef, useEffect } from "react"
import axios from "axios"
import "./App.css"

const API_URL = "http://127.0.0.1:8000"

const SUGGESTED_QUESTIONS = [
  "Which agency spent the most on contracts?",
  "Who are the top 5 contractors by award value?",
  "How many high risk contracts are there?",
  "Compare NASA and EPA spending",
  "What is the total obligated value of all contracts?",
  "Which contractors work with the Department of Defense?",
]

function App() {
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      content: `👋 Welcome to the **Federal Contract Intelligence Chatbot**\n\nI have access to **1,099,231 real federal contracts** worth **$110+ billion** from USASpending.gov.\n\nAsk me anything about agency spending, contractor performance, or contract risk.`,
    },
  ])
  const [input, setInput] = useState("")
  const [loading, setLoading] = useState(false)
  const [conversationId, setConversationId] = useState(null)
  const [stats, setStats] = useState(null)
  const messagesEndRef = useRef(null)

  // Load stats on mount
  useEffect(() => {
    axios.get(`${API_URL}/stats`).then((res) => setStats(res.data))
  }, [])

  // Auto scroll to bottom
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: "smooth" })
  }, [messages])

  const sendMessage = async (text) => {
    const userMessage = text || input.trim()
    if (!userMessage) return

    setInput("")
    setMessages((prev) => [...prev, { role: "user", content: userMessage }])
    setLoading(true)

    try {
      const res = await axios.post(`${API_URL}/chat`, {
        message: userMessage,
        conversation_id: conversationId,
      })
      setConversationId(res.data.conversation_id)
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: res.data.response },
      ])
    } catch (err) {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: "Sorry, something went wrong. Please try again.",
          error: true,
        },
      ])
    } finally {
      setLoading(false)
    }
  }

  const clearChat = () => {
    if (conversationId) {
      axios.delete(`${API_URL}/conversation/${conversationId}`)
    }
    setConversationId(null)
    setMessages([
      {
        role: "assistant",
        content: `👋 Welcome to the **Federal Contract Intelligence Chatbot**\n\nI have access to **1,099,231 real federal contracts** worth **$110+ billion** from USASpending.gov.\n\nAsk me anything about agency spending, contractor performance, or contract risk.`,
      },
    ])
  }

  return (
    <div className="app">
      {/* Header */}
      <header className="header">
        <div className="header-left">
          <h1>🏛️ Federal Contract Intelligence</h1>
          <span className="subtitle">Powered by Claude AI + USASpending.gov</span>
        </div>
        {stats && (
          <div className="stats-bar">
            <div className="stat">
              <span className="stat-value">{stats.total_contracts.toLocaleString()}</span>
              <span className="stat-label">Contracts</span>
            </div>
            <div className="stat">
              <span className="stat-value">${(stats.total_obligated / 1e9).toFixed(1)}B</span>
              <span className="stat-label">Obligated</span>
            </div>
            <div className="stat">
              <span className="stat-value">{stats.unique_agencies}</span>
              <span className="stat-label">Agencies</span>
            </div>
            <div className="stat">
              <span className="stat-value">{stats.high_risk_count.toLocaleString()}</span>
              <span className="stat-label">High Risk</span>
            </div>
          </div>
        )}
        <button className="clear-btn" onClick={clearChat}>
          New Chat
        </button>
      </header>

      <div className="main">
        {/* Chat window */}
        <div className="chat-window">
          {messages.map((msg, i) => (
            <div key={i} className={`message ${msg.role} ${msg.error ? "error" : ""}`}>
              <div className="message-avatar">
                {msg.role === "assistant" ? "🏛️" : "👤"}
              </div>
              <div className="message-content">
                {msg.content.split("\n").map((line, j) => (
                  <p key={j}>{line}</p>
                ))}
              </div>
            </div>
          ))}
          {loading && (
            <div className="message assistant">
              <div className="message-avatar">🏛️</div>
              <div className="message-content loading">
                <span></span><span></span><span></span>
              </div>
            </div>
          )}
          <div ref={messagesEndRef} />
        </div>

        {/* Suggested questions */}
        {messages.length <= 1 && (
          <div className="suggestions">
            <p className="suggestions-label">Try asking:</p>
            <div className="suggestions-grid">
              {SUGGESTED_QUESTIONS.map((q, i) => (
                <button key={i} className="suggestion-btn" onClick={() => sendMessage(q)}>
                  {q}
                </button>
              ))}
            </div>
          </div>
        )}

        {/* Input */}
        <div className="input-area">
          <input
            type="text"
            value={input}
            onChange={(e) => setInput(e.target.value)}
            onKeyDown={(e) => e.key === "Enter" && sendMessage()}
            placeholder="Ask about federal contracts, agencies, or contractors..."
            disabled={loading}
          />
          <button
            onClick={() => sendMessage()}
            disabled={loading || !input.trim()}
            className="send-btn"
          >
            {loading ? "..." : "Send"}
          </button>
        </div>
      </div>
    </div>
  )
}

export default App