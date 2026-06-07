import { useState, useRef, useEffect } from 'react'
import { Send, Bot, User, Sparkles, Trash2, MessageSquare } from 'lucide-react'

const QUICK_QUESTIONS = [
  'How many accounts should we protect?',
  'What is the IVD market size?',
  'Which accounts are at risk of churn?',
  'Show me the HIGH revenue tier breakdown',
  'What are the data sources used?',
  'Compare this market with others',
]

function Md({ text }) {
  // Simple markdown renderer
  const html = text
    .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
    .replace(/\*(.*?)\*/g, '<em>$1</em>')
    .replace(/`(.*?)`/g, '<code class="bg-slate-100 px-1 rounded text-xs">$1</code>')
    .replace(/^#{1,3}\s+(.+)$/gm, '<strong class="block mt-2 text-slate-800">$1</strong>')
    .replace(/^[ ]*[•\-]\s+(.+)$/gm, '<span class="flex gap-1.5 mt-0.5"><span class="mt-1 w-1 h-1 rounded-full bg-current flex-shrink-0" style="min-width:4px;min-height:4px;margin-top:7px"></span><span>$1</span></span>')
    .replace(/\n\n/g, '<br/><br/>')
    .replace(/\n/g, '<br/>')
  return <div className="text-sm leading-relaxed" dangerouslySetInnerHTML={{ __html: html }} />
}

function MessageBubble({ msg }) {
  const isUser = msg.role === 'user'
  return (
    <div className={`flex gap-3 slide-in ${isUser ? 'flex-row-reverse' : ''}`}>
      <div className={`w-8 h-8 rounded-full flex items-center justify-center flex-shrink-0 mt-1 ${
        isUser ? 'chat-bubble-user shadow-md' : 'bg-white border border-slate-200 shadow-sm'
      }`}>
        {isUser ? <User size={14} className="text-white" /> : <Bot size={14} className="text-navy" />}
      </div>
      <div className={`max-w-[75%] rounded-2xl px-4 py-3 shadow-sm ${
        isUser ? 'chat-bubble-user text-white rounded-tr-sm' : 'chat-bubble-bot text-slate-700 rounded-tl-sm'
      }`}>
        {isUser
          ? <p className="text-sm text-white">{msg.content}</p>
          : <Md text={msg.content} />
        }
        {msg.timestamp && (
          <p className={`text-[10px] mt-1 ${isUser ? 'text-white/50' : 'text-slate-400'}`}>
            {new Date(msg.timestamp).toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
          </p>
        )}
      </div>
    </div>
  )
}

function TypingIndicator() {
  return (
    <div className="flex gap-3">
      <div className="w-8 h-8 rounded-full bg-white border border-slate-200 shadow-sm flex items-center justify-center">
        <Bot size={14} className="text-navy" />
      </div>
      <div className="chat-bubble-bot rounded-2xl rounded-tl-sm px-4 py-3 shadow-sm">
        <div className="flex gap-1 items-center h-4">
          {[0,1,2].map(i => (
            <div key={i} className="typing-dot w-2 h-2 rounded-full bg-slate-400" />
          ))}
        </div>
      </div>
    </div>
  )
}

export default function ChatView({ market, segment }) {
  const [messages, setMessages] = useState([])
  const [input, setInput]       = useState('')
  const [loading, setLoading]   = useState(false)
  const [aiMode, setAiMode]     = useState(null)
  const bottomRef = useRef(null)

  useEffect(() => {
    fetch('/api/chat/history')
      .then(r => r.json())
      .then(data => {
        // Filter to only user+assistant pairs
        setMessages(data.filter(m => ['user','assistant'].includes(m.role)))
      })
      .catch(() => {})
  }, [])

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: 'smooth' })
  }, [messages, loading])

  async function sendMessage(text) {
    const msg = text || input.trim()
    if (!msg) return
    setInput('')
    const userMsg = { role: 'user', content: msg, timestamp: new Date().toISOString() }
    setMessages(prev => [...prev, userMsg])
    setLoading(true)

    try {
      const res = await fetch('/api/chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          message: msg,
          market: market?.code || '',
          segment: segment?.key || '',
          session_id: 'default',
        }),
      })
      const data = await res.json()
      setAiMode(data.openai_used ? 'OpenAI' : 'Offline')
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: data.message,
        timestamp: new Date().toISOString(),
      }])
    } catch {
      setMessages(prev => [...prev, {
        role: 'assistant',
        content: 'Sorry, I could not connect to the backend. Please ensure the FastAPI server is running.',
        timestamp: new Date().toISOString(),
      }])
    } finally {
      setLoading(false)
    }
  }

  async function clearChat() {
    await fetch('/api/chat/history', { method: 'DELETE' })
    setMessages([])
  }

  const hasContext = market && segment

  return (
    <div className="flex flex-col h-screen">
      {/* Header */}
      <div className="flex-shrink-0 px-8 pt-8 pb-4 border-b border-slate-100 bg-white">
        <div className="flex items-start justify-between">
          <div>
            <h1 className="text-2xl font-bold text-slate-800 mb-1 flex items-center gap-2">
              AI Chat <Sparkles size={18} className="text-teal" />
            </h1>
            <p className="text-slate-500 text-sm">
              Ask questions about your segmentation data in plain English.
            </p>
          </div>
          <div className="flex items-center gap-3">
            {aiMode && (
              <span className={`text-xs font-medium px-2.5 py-1 rounded-full ${
                aiMode === 'OpenAI'
                  ? 'bg-teal/10 text-teal border border-teal/20'
                  : 'bg-slate-100 text-slate-500 border border-slate-200'
              }`}>
                {aiMode === 'OpenAI' ? '🤖 OpenAI GPT-4.5' : '🔌 Offline mode'}
              </span>
            )}
            {messages.length > 0 && (
              <button onClick={clearChat} className="p-2 rounded-lg hover:bg-red-50 text-slate-400 hover:text-red-400 transition-colors">
                <Trash2 size={15} />
              </button>
            )}
          </div>
        </div>

        {/* Context badge */}
        {hasContext ? (
          <div className="mt-3 inline-flex items-center gap-2 bg-navy/5 border border-navy/10 rounded-lg px-3 py-1.5">
            <span className="text-base">{market.flag}</span>
            <span className="text-navy text-xs font-medium">{market.name}</span>
            <span className="text-navy/30 text-xs">·</span>
            <span className="text-teal text-xs font-medium">{segment.label}</span>
          </div>
        ) : (
          <div className="mt-3 inline-flex items-center gap-1.5 bg-amber/8 border border-amber/20 rounded-lg px-3 py-1.5">
            <span className="text-amber text-xs">⚠️ Select a market & segment in Research for best results</span>
          </div>
        )}
      </div>

      {/* Messages */}
      <div className="flex-1 overflow-y-auto px-8 py-6 space-y-4">
        {messages.length === 0 && (
          <div className="flex flex-col items-center justify-center h-full text-center pb-16">
            <div className="w-16 h-16 rounded-2xl bg-navy/5 flex items-center justify-center mb-4">
              <MessageSquare size={28} className="text-navy/30" />
            </div>
            <p className="text-slate-400 text-sm mb-6">Start a conversation about your market data.</p>
            {/* Quick question chips */}
            <div className="flex flex-wrap gap-2 justify-center max-w-xl">
              {QUICK_QUESTIONS.map(q => (
                <button
                  key={q}
                  onClick={() => sendMessage(q)}
                  className="px-3 py-1.5 bg-white border border-slate-200 rounded-xl text-xs text-slate-600 hover:border-navy/30 hover:bg-slate-50 hover:text-navy transition-all"
                >
                  {q}
                </button>
              ))}
            </div>
          </div>
        )}
        {messages.map((msg, i) => <MessageBubble key={i} msg={msg} />)}
        {loading && <TypingIndicator />}
        <div ref={bottomRef} />
      </div>

      {/* Input */}
      <div className="flex-shrink-0 px-8 py-4 border-t border-slate-100 bg-white">
        {/* Quick chips when there are messages */}
        {messages.length > 0 && (
          <div className="flex gap-2 mb-3 overflow-x-auto pb-1">
            {QUICK_QUESTIONS.slice(0,4).map(q => (
              <button
                key={q}
                onClick={() => sendMessage(q)}
                className="flex-shrink-0 px-2.5 py-1 bg-slate-50 border border-slate-200 rounded-lg text-[11px] text-slate-500 hover:border-navy/30 hover:bg-white hover:text-navy transition-all"
              >
                {q}
              </button>
            ))}
          </div>
        )}
        <div className="flex gap-3">
          <input
            type="text"
            value={input}
            onChange={e => setInput(e.target.value)}
            onKeyDown={e => e.key === 'Enter' && !e.shiftKey && sendMessage()}
            placeholder="Ask about the segmentation data…"
            disabled={loading}
            className="flex-1 border border-slate-200 rounded-xl px-4 py-3 text-sm text-slate-700 placeholder:text-slate-400 focus:outline-none focus:border-navy/40 focus:ring-2 focus:ring-navy/8 transition-all disabled:opacity-60"
          />
          <button
            onClick={() => sendMessage()}
            disabled={!input.trim() || loading}
            className="w-11 h-11 rounded-xl bg-navy text-white flex items-center justify-center hover:bg-navy-light transition-colors disabled:opacity-40 shadow-md shadow-navy/20"
          >
            <Send size={16} />
          </button>
        </div>
      </div>
    </div>
  )
}
