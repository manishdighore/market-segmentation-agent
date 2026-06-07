import { Search, Grid3X3, MessageSquare, Download, Wifi, WifiOff, Activity } from 'lucide-react'

const NAV = [
  { key: 'research', label: 'Research',  icon: Search,        desc: 'Select market & segment' },
  { key: 'matrix',   label: 'Matrix',    icon: Grid3X3,       desc: 'Segmentation grid' },
  { key: 'chat',     label: 'AI Chat',   icon: MessageSquare, desc: 'Ask questions' },
  { key: 'export',   label: 'Export',    icon: Download,      desc: 'Download reports' },
]

export default function Sidebar({ tab, setTab, market, segment, health }) {
  const online = health?.status === 'ok'
  const aiMode = health?.openai === 'connected' ? 'OpenAI' : 'Offline mode'

  return (
    <aside className="sidebar-gradient w-64 flex-shrink-0 flex flex-col h-screen overflow-hidden">
      {/* Logo */}
      <div className="px-6 pt-7 pb-5 border-b border-white/10">
        <div className="flex items-center gap-2.5">
          <div className="w-8 h-8 rounded-lg bg-teal flex items-center justify-center text-white font-bold text-sm shadow-lg">U</div>
          <div>
            <p className="text-white font-semibold text-sm leading-tight">Unilabs</p>
            <p className="text-white/50 text-[11px] leading-tight">Market Intelligence</p>
          </div>
        </div>
      </div>

      {/* Current context */}
      {(market || segment) && (
        <div className="mx-4 mt-4 rounded-xl bg-white/8 border border-white/10 px-3 py-3">
          {market && (
            <div className="flex items-center gap-2 mb-1">
              <span className="text-lg leading-none">{market.flag}</span>
              <span className="text-white text-sm font-medium">{market.name}</span>
            </div>
          )}
          {segment && (
            <span className="inline-block text-teal text-xs font-medium bg-teal/15 rounded-full px-2.5 py-0.5">
              {segment.label}
            </span>
          )}
        </div>
      )}

      {/* Navigation */}
      <nav className="flex-1 px-3 py-4 space-y-1">
        <p className="text-white/30 text-[10px] font-semibold uppercase tracking-widest px-3 mb-3">Navigation</p>
        {NAV.map(({ key, label, icon: Icon, desc }) => {
          const active = tab === key
          return (
            <button
              key={key}
              onClick={() => setTab(key)}
              className={`w-full flex items-center gap-3 px-3 py-2.5 rounded-xl text-left transition-all duration-150 ${
                active ? 'nav-active' : 'nav-inactive'
              }`}
            >
              <div className={`w-8 h-8 rounded-lg flex items-center justify-center flex-shrink-0 ${
                active ? 'bg-teal shadow-lg shadow-teal/30' : 'bg-white/8'
              }`}>
                <Icon size={16} className={active ? 'text-white' : 'text-white/60'} />
              </div>
              <div>
                <p className={`text-sm font-medium leading-tight ${active ? 'text-white' : 'text-white/70'}`}>{label}</p>
                <p className="text-white/35 text-[11px] leading-tight">{desc}</p>
              </div>
            </button>
          )
        })}
      </nav>

      {/* Status footer */}
      <div className="px-4 pb-6 space-y-2">
        <div className="rounded-xl bg-white/6 border border-white/8 px-3 py-2.5">
          <div className="flex items-center gap-2 mb-1.5">
            {online ? <Wifi size={12} className="text-teal" /> : <WifiOff size={12} className="text-red-400" />}
            <span className="text-white/50 text-[11px] font-medium uppercase tracking-wider">API Status</span>
          </div>
          <div className="flex items-center gap-1.5">
            <div className={`w-1.5 h-1.5 rounded-full ${online ? 'bg-teal' : 'bg-red-400'}`} />
            <span className="text-white/70 text-xs">{online ? 'Backend connected' : 'Backend offline'}</span>
          </div>
          <div className="flex items-center gap-1.5 mt-0.5">
            <Activity size={10} className="text-white/40" />
            <span className="text-white/40 text-[11px]">{aiMode}</span>
          </div>
        </div>
        <p className="text-white/20 text-[10px] text-center">v1.0 · Unilabs Commercial Analytics</p>
      </div>
    </aside>
  )
}
