import { useState, useEffect } from 'react'
import Sidebar from './components/Sidebar'
import ResearchPanel from './components/ResearchPanel'
import MatrixView from './components/MatrixView'
import ChatView from './components/ChatView'
import ExportPanel from './components/ExportPanel'

export default function App() {
  const [tab, setTab]         = useState('research')
  const [market, setMarket]   = useState(null)   // { code, name, flag, ... }
  const [segment, setSegment] = useState(null)   // { key, label, ... }
  const [research, setResearch] = useState(null)
  const [matrix, setMatrix]   = useState(null)
  const [health, setHealth]   = useState(null)
  const [loading, setLoading] = useState(false)

  useEffect(() => {
    fetch('/api/health').then(r => r.json()).then(setHealth).catch(() => {})
  }, [])

  // When market+segment change, auto-load data
  useEffect(() => {
    if (!market || !segment) return
    setLoading(true)
    Promise.all([
      fetch(`/api/research/${market.code}/${segment.key}`).then(r => r.json()),
      fetch(`/api/matrix/${market.code}/${segment.key}`).then(r => r.json()),
    ]).then(([r, m]) => {
      setResearch(r)
      setMatrix(m)
    }).catch(console.error)
    .finally(() => setLoading(false))
  }, [market, segment])

  return (
    <div className="flex h-screen overflow-hidden bg-slate-50">
      <Sidebar
        tab={tab} setTab={setTab}
        market={market} segment={segment}
        health={health}
      />
      <main className="flex-1 overflow-auto">
        {tab === 'research' && (
          <ResearchPanel
            market={market} setMarket={setMarket}
            segment={segment} setSegment={setSegment}
            research={research} loading={loading}
            onTabChange={setTab}
          />
        )}
        {tab === 'matrix' && (
          <MatrixView
            matrix={matrix} research={research}
            market={market} segment={segment}
          />
        )}
        {tab === 'chat' && (
          <ChatView market={market} segment={segment} />
        )}
        {tab === 'export' && (
          <ExportPanel
            market={market} segment={segment}
            research={research} matrix={matrix}
          />
        )}
      </main>
    </div>
  )
}
