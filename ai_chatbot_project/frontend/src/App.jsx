import { useState, useEffect, useRef } from "react";

const API_BASE = "http://127.0.0.1:8000";

const styles = `
  @import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=DM+Sans:wght@300;400;500;600&display=swap');

  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

  body {
    font-family: 'DM Sans', sans-serif;
    background: #0f1117;
    color: #e4e6f0;
    height: 100dvh;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 16px;
  }

  #root {
    width: 100%;
    height: 100%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
  }

  .chat-window::-webkit-scrollbar { width: 4px; }
  .chat-window::-webkit-scrollbar-track { background: transparent; }
  .chat-window::-webkit-scrollbar-thumb { background: #2e3350; border-radius: 4px; }

  @keyframes fadeUp {
    from { opacity: 0; transform: translateY(8px); }
    to   { opacity: 1; transform: translateY(0); }
  }

  @keyframes bounce {
    0%, 60%, 100% { transform: translateY(0); }
    30%           { transform: translateY(-5px); }
  }

  .message-enter { animation: fadeUp 0.2s ease; }

  .dot {
    width: 6px; height: 6px;
    background: #6b7094;
    border-radius: 50%;
    animation: bounce 1.2s infinite;
  }
  .dot:nth-child(2) { animation-delay: 0.2s; }
  .dot:nth-child(3) { animation-delay: 0.4s; }
`;

const Avatar = ({ role }) => {
  const base = {
    width: 28, height: 28,
    borderRadius: 7,
    display: "flex", alignItems: "center", justifyContent: "center",
    flexShrink: 0,
    marginTop: 2,
    fontSize: 11,
    fontFamily: "'DM Mono', monospace",
    fontWeight: 500,
    letterSpacing: "0.04em",
    color: "#e4e6f0",
  };
  if (role === "user")  return <div style={{ ...base, background: "#3d3580" }}>YOU</div>;
  if (role === "bot")   return <div style={{ ...base, background: "#22263a" }}>AI</div>;
  return                       <div style={{ ...base, background: "#3a1a1a", color: "#ff6b6b" }}>!</div>;
};

const Message = ({ role, text }) => {
  const isUser = role === "user";
  const isError = role === "error";

  const wrapStyle = {
    display: "flex",
    gap: 10,
    maxWidth: "88%",
    alignSelf: isUser ? "flex-end" : "flex-start",
    flexDirection: isUser ? "row-reverse" : "row",
  };

  const bubbleStyle = {
    padding: "10px 14px",
    borderRadius: 12,
    fontSize: 14,
    lineHeight: 1.65,
    wordBreak: "break-word",
    whiteSpace: "pre-wrap",
    ...(isUser && {
      background: "#1e2a4a",
      border: "1px solid #2a3a6a",
      borderBottomRightRadius: 4,
    }),
    ...(role === "bot" && {
      background: "#1a1d27",
      border: "1px solid #2e3350",
      borderBottomLeftRadius: 4,
    }),
    ...(isError && {
      background: "#1f0f0f",
      border: "1px solid #5a2020",
      color: "#ff6b6b",
      borderBottomLeftRadius: 4,
    }),
  };

  return (
    <div className="message-enter" style={wrapStyle}>
      <Avatar role={role} />
      <div style={bubbleStyle}>{text}</div>
    </div>
  );
};

const TypingIndicator = () => (
  <div style={{ display: "flex", gap: 10, alignSelf: "flex-start" }}>
    <Avatar role="bot" />
    <div style={{
      background: "#1a1d27",
      border: "1px solid #2e3350",
      padding: "10px 16px",
      borderRadius: 12,
      borderBottomLeftRadius: 4,
      display: "flex",
      gap: 5,
      alignItems: "center",
    }}>
      <div className="dot" />
      <div className="dot" />
      <div className="dot" />
    </div>
  </div>
);

const Welcome = () => (
  <div style={{
    flex: 1, display: "flex", flexDirection: "column",
    alignItems: "center", justifyContent: "center",
    gap: 12, color: "#6b7094", textAlign: "center", padding: 24,
  }}>
    <div style={{
      width: 48, height: 48, background: "#22263a", borderRadius: 12,
      display: "flex", alignItems: "center", justifyContent: "center",
      fontSize: 11, fontFamily: "'DM Mono', monospace", fontWeight: 500,
      letterSpacing: "0.06em", color: "#7c6aff",
    }}>AI</div>
    <h2 style={{ fontSize: 17, fontWeight: 500, color: "#e4e6f0" }}>How can I help you?</h2>
    <p style={{ fontSize: 13, lineHeight: 1.6, maxWidth: 300 }}>
      Type a message below and press Enter to begin.
    </p>
  </div>
);

export default function App() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const [initialized, setInitialized] = useState(false);
  const chatRef = useRef(null);
  const textareaRef = useRef(null);

  useEffect(() => {
    const styleEl = document.createElement("style");
    styleEl.textContent = styles;
    document.head.appendChild(styleEl);
    return () => document.head.removeChild(styleEl);
  }, []);

  useEffect(() => {
    fetch(`${API_BASE}/history`)
      .then(r => r.json())
      .then(data => {
        if (Array.isArray(data.history) && data.history.length > 0) {
          setMessages(
            data.history.map(msg => ({
            role: msg.role === "assistant" ? "bot" : msg.role,
            text: msg.content
          }))
      );
    }
  })
      .catch(() => {})
      .finally(() => setInitialized(true));
  }, []);

  useEffect(() => {
    if (chatRef.current) {
      chatRef.current.scrollTop = chatRef.current.scrollHeight;
    }
  }, [messages, loading]);

  const sendMessage = async () => {
    const text = input.trim();
    if (!text || loading) return;

    setMessages(prev => [...prev, { role: "user", text }]);
    setInput("");
    setLoading(true);

    if (textareaRef.current) {
      textareaRef.current.style.height = "auto";
    }

    try {
      const res = await fetch(`${API_BASE}/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message: text }),
      });
      const data = await res.json();
      if (res.ok) {
        setMessages(prev => [...prev, { role: "bot", text: data.response }]);
      } else {
        setMessages(prev => [...prev, { role: "error", text: data.detail || "Server error." }]);
      }
    } catch {
      setMessages(prev => [...prev, {
        role: "error",
        text: "Could not reach the server. Make sure FastAPI is running.",
      }]);
    } finally {
      setLoading(false);
      setTimeout(() => textareaRef.current?.focus(), 0);
    }
  };

  const clearChat = async () => {
    try { await fetch(`${API_BASE}/clear`, { method: "POST" }); } 
    catch (e) {
    console.error("Clear failed:", e);
  }
    setMessages([]);
  };

  const handleKey = (e) => {
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  const handleInput = (e) => {
    setInput(e.target.value);
    e.target.style.height = "auto";
    e.target.style.height = Math.min(e.target.scrollHeight, 120) + "px";
  };

  return (
    <div style={{
      width: "100%", maxWidth: 720,
      height: "min(680px, 90dvh)",
      background: "#1a1d27",
      border: "1px solid #2e3350",
      borderRadius: 18,
      display: "flex", flexDirection: "column",
      overflow: "hidden",
      boxShadow: "0 24px 80px rgba(0,0,0,0.5)",
    }}>

      {/* Header */}
      <div style={{
        display: "flex", alignItems: "center", justifyContent: "space-between",
        padding: "16px 20px",
        borderBottom: "1px solid #2e3350",
        flexShrink: 0,
      }}>
        <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
          <div style={{
            width: 32, height: 32, background: "#7c6aff",
            borderRadius: 8, display: "flex", alignItems: "center", justifyContent: "center",
            fontSize: 10, fontFamily: "'DM Mono', monospace", fontWeight: 500,
            letterSpacing: "0.06em", color: "#fff",
          }}>AI</div>
          <span style={{ fontSize: 15, fontWeight: 600, letterSpacing: "0.01em" }}>
            Assistant
          </span>
        </div>
        <button
          onClick={clearChat}
          style={{
            background: "transparent",
            border: "1px solid #2e3350",
            color: "#6b7094",
            fontFamily: "'DM Sans', sans-serif",
            fontSize: 12,
            padding: "5px 12px",
            borderRadius: 6,
            cursor: "pointer",
            transition: "all 0.15s",
          }}
          onMouseEnter={e => { e.target.style.borderColor = "#7c6aff"; e.target.style.color = "#7c6aff"; }}
          onMouseLeave={e => { e.target.style.borderColor = "#2e3350"; e.target.style.color = "#6b7094"; }}
        >
          ↺ Clear
        </button>
      </div>

      {/* Chat window */}
      <div
        ref={chatRef}
        className="chat-window"
        style={{
          flex: 1, overflowY: "auto",
          padding: 20,
          display: "flex", flexDirection: "column",
          gap: 14,
          scrollBehavior: "smooth",
        }}
      >
        {initialized && messages.length === 0 && <Welcome />}
        {messages.map((msg, i) => (
          <Message key={i} role={msg.role} text={msg.text} />
        ))}
        {loading && <TypingIndicator />}
      </div>

      {/* Input area */}
      <div style={{
        padding: "14px 16px",
        borderTop: "1px solid #2e3350",
        display: "flex", gap: 10, alignItems: "flex-end",
        flexShrink: 0,
        background: "#1a1d27",
      }}>
        <textarea
          ref={textareaRef}
          value={input}
          onChange={handleInput}
          onKeyDown={handleKey}
          disabled={loading}
          placeholder="Type a message…"
          rows={1}
          style={{
            flex: 1,
            background: "#22263a",
            border: "1px solid #2e3350",
            borderRadius: 12,
            color: "#e4e6f0",
            fontFamily: "'DM Sans', sans-serif",
            fontSize: 14,
            padding: "10px 14px",
            resize: "none",
            outline: "none",
            minHeight: 42,
            maxHeight: 120,
            lineHeight: 1.5,
            transition: "border-color 0.15s",
            opacity: loading ? 0.5 : 1,
          }}
          onFocus={e => { e.target.style.borderColor = "#7c6aff"; }}
          onBlur={e => { e.target.style.borderColor = "#2e3350"; }}
          autoFocus
        />
        <button
          onClick={sendMessage}
          disabled={loading || !input.trim()}
          style={{
            background: loading || !input.trim() ? "#22263a" : "#7c6aff",
            border: "none",
            borderRadius: 12,
            color: loading || !input.trim() ? "#6b7094" : "#fff",
            fontFamily: "'DM Sans', sans-serif",
            fontWeight: 500,
            fontSize: 13,
            padding: "10px 18px",
            cursor: loading || !input.trim() ? "default" : "pointer",
            transition: "all 0.15s",
            height: 42,
            flexShrink: 0,
            letterSpacing: "0.02em",
          }}
        >
          {loading ? "Waiting" : "Send"}
        </button>
      </div>
    </div>
  );
}