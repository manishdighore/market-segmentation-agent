import { useState, useEffect } from 'react'
import { Globe, Stethoscope, Building2, Microscope, Heart, ChevronRight, ExternalLink, TrendingUp, Users, BarChart3, Loader2 } from 'lucide-react'

const SEGMENT_ICONS = {
  doctors: Stethoscope,
  hospitals: Building2,
  medical_centres: Microscope,
  nurses: Heart,
}

export default function ResearchPanel({ market, setMarket, segment, setSegment, research, loading, onTabChange }) {
  const [markets, setMarkets]   = useState([])
  const [segments, setSegments] = useState([])
  const [running, setRunning]   = useState(false)

  useEffect(() => {
    fetch('/api/markets').then(r => r.json()).then(setMarkets)
    fetch('/api/segments').then(r => r.json()).then(setSegments)
  }, [])

  async function runResearch() {
    if (!market || !segment) return
    setRunning(true)
    await fetch('/api/research', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ market: market.code, segment: segment.key }),
    })
    await new Promise(r => setTimeout(r, 2200)) // Show progress UX
    setRunning(false)
  }

  return (
    <div className="min-h-screen p-8">
      {/* Header */}
      <div className="mb-8">
        <h1 className="text-2xl font-bold text-slate-800 mb-1">Market Research</h1>
        <p className="text-slate-500 text-sm">Select a market and provider segment to generate a segmentation matrix.</p>
      </div>

      <div className="grid grid-cols-2 gap-6 max-w-5xl">
        {/* Market selector */}
        <div className="bg-white rounded-2xl border border-slate-100 shadow-sm p-5">
          <div className="flex items-center gap-2 mb-4">
            <div className="w-7 h-7 rounded-lg bg-navy/8 flex items-center justify-center">
              <Globe size={14} className="text-navy" />
            </div>
            <h2 className="font-semibold text-slate-700 text-sm">Select Market</h2>
          </div>
          <div className="grid grid-cols-2 gap-2">
            {markets.map(m => (
              <button
                key={m.code}
                onClick={() => setMarket(m)}
                className={`flex items-center gap-2.5 px-3 py-2.5 rounded-xl border text-left transition-all duration-150 ${
                  market?.code === m.code
                    ? 'border-navy bg-navy text-white shadow-md shadow-navy/20'
                    : 'border-slate-100 hover:border-navy/30 hover:bg-slate-50 text-slate-700'
                }`}
              >
                <span className="text-xl leading-none">{m.flag}</span>
                <div>
                  <p className={`text-xs font-semibold leading-tight ${market?.code === m.code ? 'text-white' : 'text-slate-700'}`}>{m.name}</p>
                  <p className={`text-[10px] leading-tight ${market?.code === m.code ? 'text-white/60' : 'text-slate-400'}`}>{m.code}</p>
                </div>
              </button>
            ))}
          </div>
        </div>

        {/* Segment selector */}
        <div className="bg-white rounded-2xl border border-slate-100 shadow-sm p-5">
          <div className="flex items-center gap-2 mb-4">
            <div className="w-7 h-7 rounded-lg bg-navy/8 flex items-center justify-center">
              <Users size={14} className="text-navy" />
            </div>
            <h2 className="font-semibold text-slate-700 text-sm">Select Segment</h2>
          </div>
          <div className="space-y-2">
            {segments.map(s => {
              const Icon = SEGMENT_ICONS[s.key] || Stethoscope
              const active = segment?.key === s.key
              return (
                <button
                  key={s.key}
                  onClick={() => setSegment(s)}
                  className={`w-full flex items-center gap-3 px-3 py-2.5 rounded-xl border text-left transition-all duration-150 ${
                    active
                      ? 'border-teal bg-teal text-white shadow-md shadow-teal/20'
                      : 'border-slate-100 hover:border-teal/30 hover:bg-slate-50 text-slate-700'
                  }`}
                >
                  <div className={`w-7 h-7 rounded-lg flex items-center justify-center flex-shrink-0 ${active ? 'bg-white/20' : 'bg-slate-100'}`}>
                    <Icon size={14} className={active ? 'text-white' : 'text-slate-500'} />
                  </div>
                  <div className="flex-1 min-w-0">
                    <p className={`text-xs font-semibold leading-tight ${active ? 'text-white' : 'text-slate-700'}`}>{s.label}</p>
                    <p className={`text-[10px] leading-tight truncate ${active ? 'text-white/60' : 'text-slate-400'}`}>{s.description}</p>
                  </div>
                  <ChevronRight size={12} className={active ? 'text-white/60' : 'text-slate-300'} />
                </button>
              )
            })}
          </div>
        </div>
      </div>

      {/* Run Research CTA */}
      {market && segment && (
        <div className="mt-6 max-w-5xl">
          <button
            onClick={runResearch}
            disabled={running || loading}
            className="flex items-center gap-3 px-6 py-3 bg-navy text-white rounded-xl font-semibold text-sm shadow-lg shadow-navy/25 hover:bg-navy-light transition-colors disabled:opacity-60"
          >
            {(running || loading) ? (
              <>
                <Loader2 size={16} className="animate-spin" />
                Fetching data from registries…
              </>
            ) : (
              <>
                <TrendingUp size={16} />
                Run Research — {market.flag} {market.name} · {segment.label}
              </>
            )}
          </button>

          {/* Progress bar */}
          {running && (
            <div className="mt-3 max-w-sm">
              <div className="h-1.5 bg-slate-200 rounded-full overflow-hidden">
                <div className="h-full bg-teal rounded-full progress-fill" />
              </div>
              <p className="text-slate-400 text-xs mt-1.5">Querying BIG Register, NZa, NIVEL, NVZ…</p>
            </div>
          )}
        </div>
      )}

      {/* Results */}
      {research && !loading && !running && (
        <div className="mt-8 max-w-5xl slide-in">
          {/* Stats row */}
          <div className="grid grid-cols-4 gap-4 mb-6">
            {[
              { label: 'Universe', value: research.universe?.toLocaleString(), icon: Users, color: 'text-navy' },
              { label: 'IVD Market', value: `USD ${research.ivd_market_usd_m}M`, icon: BarChart3, color: 'text-teal' },
              { label: 'Market', value: research.market_info?.name, icon: Globe, color: 'text-indigo-600' },
              { label: 'Segment', value: research.segment_info?.label, icon: Stethoscope, color: 'text-purple-600' },
            ].map(({ label, value, icon: Icon, color }) => (
              <div key={label} className="bg-white rounded-2xl border border-slate-100 shadow-sm px-4 py-4">
                <div className="flex items-center gap-2 mb-2">
                  <Icon size={14} className={color} />
                  <p className="text-slate-400 text-xs font-medium">{label}</p>
                </div>
                <p className="text-slate-800 font-bold text-lg leading-tight">{value}</p>
              </div>
            ))}
          </div>

          {/* Key stats + sources */}
          <div className="grid grid-cols-2 gap-6">
            {/* Key stats */}
            <div className="bg-white rounded-2xl border border-slate-100 shadow-sm p-5">
              <h3 className="font-semibold text-slate-700 text-sm mb-4 flex items-center gap-2">
                <BarChart3 size={14} className="text-teal" /> Key Statistics
              </h3>
              <div className="space-y-2">
                {research.key_stats?.map(stat => (
                  <div key={stat.label} className="flex items-start justify-between gap-3 py-1.5 border-b border-slate-50 last:border-0">
                    <span className="text-slate-500 text-xs">{stat.label}</span>
                    <span className="text-slate-800 font-semibold text-xs text-right">{stat.value}</span>
                  </div>
                ))}
              </div>
            </div>

            {/* Sources */}
            <div className="bg-white rounded-2xl border border-slate-100 shadow-sm p-5">
              <h3 className="font-semibold text-slate-700 text-sm mb-4 flex items-center gap-2">
                <ExternalLink size={14} className="text-navy" /> Data Sources
              </h3>
              <div className="space-y-3">
                {research.sources?.map((src, i) => (
                  <a
                    key={i} href={src.url} target="_blank" rel="noopener noreferrer"
                    className="flex items-start gap-2.5 group"
                  >
                    <div className="w-5 h-5 rounded-md bg-navy/8 flex items-center justify-center flex-shrink-0 mt-0.5 group-hover:bg-navy/15 transition-colors">
                      <ExternalLink size={10} className="text-navy" />
                    </div>
                    <p className="text-xs text-slate-600 group-hover:text-navy transition-colors leading-tight">{src.name}</p>
                  </a>
                ))}
              </div>
            </div>
          </div>

          {/* CTA to matrix */}
          <button
            onClick={() => onTabChange('matrix')}
            className="mt-5 flex items-center gap-2 text-teal text-sm font-medium hover:text-teal-dark transition-colors"
          >
            View Segmentation Matrix <ChevronRight size={16} />
          </button>
        </div>
      )}

      {/* Empty state */}
      {!market && (
        <div className="mt-12 text-center max-w-sm mx-auto">
          <div className="w-16 h-16 rounded-2xl bg-slate-100 flex items-center justify-center mx-auto mb-4">
            <Globe size={28} className="text-slate-300" />
          </div>
          <p className="text-slate-400 text-sm">Select a market and segment above to begin research.</p>
        </div>
      )}
    </div>
  )
}
