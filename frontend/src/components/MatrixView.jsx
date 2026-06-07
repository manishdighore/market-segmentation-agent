import { useState } from 'react'
import { Shield, AlertTriangle, Minus, Info, TrendingUp, TrendingDown, Users } from 'lucide-react'

const ZONE_STYLES = {
  protect: {
    bg: 'bg-teal/12 hover:bg-teal/20 border-teal/30',
    text: 'text-teal-dark',
    badge: 'bg-teal text-white',
    label: 'Protect',
    icon: Shield,
  },
  at_risk: {
    bg: 'bg-amber/12 hover:bg-amber/22 border-amber/30',
    text: 'text-amber-dark',
    badge: 'bg-amber text-white',
    label: 'At-Risk',
    icon: AlertTriangle,
  },
  neutral: {
    bg: 'bg-slate-50 hover:bg-slate-100 border-slate-200',
    text: 'text-slate-700',
    badge: 'bg-slate-400 text-white',
    label: 'Low Priority',
    icon: Minus,
  },
}

function Tooltip({ cell, onClose }) {
  const zone = ZONE_STYLES[cell.zone]
  const Icon = zone.icon
  return (
    <div className="absolute z-50 bg-white rounded-2xl shadow-2xl border border-slate-100 p-4 w-56 top-full left-1/2 -translate-x-1/2 mt-2 slide-in" onClick={e => e.stopPropagation()}>
      <div className="flex items-center gap-2 mb-3">
        <div className={`px-2 py-0.5 rounded-full text-[10px] font-semibold ${zone.badge}`}>
          {zone.label}
        </div>
      </div>
      <p className="text-slate-700 font-bold text-xl mb-1">{cell.value?.toLocaleString()}</p>
      <p className="text-slate-500 text-xs leading-tight mb-3">
        {cell.threshold} × {cell.col}
      </p>
      <div className={`text-xs font-medium rounded-lg px-2.5 py-1.5 ${
        cell.zone === 'protect' ? 'bg-teal/10 text-teal-dark' :
        cell.zone === 'at_risk' ? 'bg-amber/10 text-amber-dark' :
        'bg-slate-100 text-slate-500'
      }`}>
        {cell.zone === 'protect' && '✅ Maintain & grow — high visit frequency'}
        {cell.zone === 'at_risk' && '⚠️ Targeted recovery plan required'}
        {cell.zone === 'neutral' && '◯ Monitor — low commercial priority'}
      </div>
    </div>
  )
}

export default function MatrixView({ matrix, research, market, segment }) {
  const [activeCell, setActiveCell] = useState(null)

  if (!matrix) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-center">
          <div className="w-16 h-16 rounded-2xl bg-slate-100 flex items-center justify-center mx-auto mb-4">
            <Users size={28} className="text-slate-300" />
          </div>
          <p className="text-slate-400 text-sm">Select a market and segment in Research to view the matrix.</p>
        </div>
      </div>
    )
  }

  const colLabels = matrix.col_labels || []
  const rows = matrix.matrix || []

  // Summary stats
  const protectPct = matrix.universe ? Math.round(matrix.protect_count / matrix.universe * 100) : 0
  const atRiskPct  = matrix.universe ? Math.round(matrix.at_risk_count  / matrix.universe * 100) : 0

  return (
    <div className="min-h-screen p-8" onClick={() => setActiveCell(null)}>
      {/* Header */}
      <div className="mb-6 flex items-start justify-between max-w-5xl">
        <div>
          <h1 className="text-2xl font-bold text-slate-800 mb-1">Segmentation Matrix</h1>
          <p className="text-slate-500 text-sm">
            {market?.flag} {market?.name} · {segment?.label} · Universe: <strong>{matrix.universe?.toLocaleString()}</strong> accounts
          </p>
        </div>
        {/* Summary chips */}
        <div className="flex gap-3">
          <div className="flex items-center gap-2 bg-teal/10 border border-teal/25 rounded-xl px-3 py-2">
            <Shield size={14} className="text-teal" />
            <div>
              <p className="text-teal font-bold text-sm leading-tight">{matrix.protect_count?.toLocaleString()}</p>
              <p className="text-teal/70 text-[10px] leading-tight">Protect ({protectPct}%)</p>
            </div>
          </div>
          <div className="flex items-center gap-2 bg-amber/10 border border-amber/25 rounded-xl px-3 py-2">
            <AlertTriangle size={14} className="text-amber" />
            <div>
              <p className="text-amber font-bold text-sm leading-tight">{matrix.at_risk_count?.toLocaleString()}</p>
              <p className="text-amber/70 text-[10px] leading-tight">At-Risk ({atRiskPct}%)</p>
            </div>
          </div>
        </div>
      </div>

      {/* Matrix Table */}
      <div className="max-w-5xl">
        <div className="bg-white rounded-2xl border border-slate-100 shadow-sm overflow-hidden">
          {/* Column headers */}
          <div className="grid" style={{ gridTemplateColumns: '220px repeat(4, 1fr) 100px' }}>
            <div className="bg-navy px-4 py-3 flex items-end">
              <p className="text-white/60 text-[11px] font-medium leading-tight">
                Historical Revenue<br />↓ &nbsp; Potential →
              </p>
            </div>
            {colLabels.map((col, i) => (
              <div key={i} className="bg-navy px-3 py-3 text-center border-l border-white/10">
                <p className="text-white font-semibold text-xs leading-tight">{col}</p>
              </div>
            ))}
            <div className="bg-navy px-3 py-3 text-center border-l border-white/10">
              <p className="text-white font-semibold text-xs">Total</p>
            </div>
          </div>

          {/* Data rows */}
          {rows.map((row, ri) => (
            <div key={ri} className="grid border-t border-slate-100" style={{ gridTemplateColumns: '220px repeat(4, 1fr) 100px' }}>
              {/* Row label */}
              <div className="px-4 py-4 bg-slate-50/50 flex flex-col justify-center border-r border-slate-100">
                <p className="font-bold text-navy text-sm leading-tight">{row.row_key.replace('_', ' ')}</p>
                <p className="text-slate-400 text-[10px] mt-0.5 leading-tight">{row.threshold}</p>
              </div>

              {/* Cells */}
              {row.cells.map((cell, ci) => {
                const zone = ZONE_STYLES[cell.zone]
                const cellId = `${ri}-${ci}`
                return (
                  <div
                    key={ci}
                    className={`relative border-l border-slate-100 p-2 flex flex-col items-center justify-center cursor-pointer matrix-cell border ${zone.bg}`}
                    style={{ minHeight: '72px' }}
                    onClick={e => { e.stopPropagation(); setActiveCell(activeCell === cellId ? null : cellId) }}
                  >
                    <p className={`font-bold text-lg leading-tight ${zone.text}`}>
                      {cell.value?.toLocaleString() ?? '—'}
                    </p>
                    <div className={`mt-1 px-1.5 py-0.5 rounded-full text-[9px] font-semibold ${zone.badge}`}>
                      {zone.label}
                    </div>

                    {activeCell === cellId && (
                      <Tooltip cell={cell} onClose={() => setActiveCell(null)} />
                    )}
                  </div>
                )
              })}

              {/* Row total */}
              <div className="border-l border-slate-100 px-3 py-4 flex items-center justify-center bg-slate-50/80">
                <p className="font-bold text-slate-600 text-sm">{row.row_total?.toLocaleString()}</p>
              </div>
            </div>
          ))}

          {/* Column totals */}
          <div className="grid border-t-2 border-navy/20" style={{ gridTemplateColumns: '220px repeat(4, 1fr) 100px' }}>
            <div className="bg-navy px-4 py-3 flex items-center">
              <p className="text-white font-bold text-xs">COLUMN TOTAL</p>
            </div>
            {(matrix.col_totals || []).map((ct, i) => (
              <div key={i} className="bg-navy border-l border-white/10 px-3 py-3 flex items-center justify-center">
                <p className="text-white font-bold text-sm">{ct?.toLocaleString()}</p>
              </div>
            ))}
            <div className="bg-navy border-l border-white/10 px-3 py-3 flex items-center justify-center">
              <p className="text-white font-bold text-sm">{matrix.grand_total?.toLocaleString()}</p>
            </div>
          </div>
        </div>

        {/* Legend */}
        <div className="mt-4 flex items-center gap-6">
          <p className="text-slate-400 text-xs font-medium">Legend:</p>
          {Object.entries(ZONE_STYLES).map(([key, s]) => {
            const Icon = s.icon
            return (
              <div key={key} className={`flex items-center gap-1.5 px-2.5 py-1 rounded-lg border ${s.bg}`}>
                <Icon size={11} className={s.text} />
                <span className={`text-xs font-medium ${s.text}`}>{s.label}</span>
              </div>
            )
          })}
          <div className="ml-auto flex items-center gap-1.5 text-slate-400 text-xs">
            <Info size={11} />
            Click any cell for details
          </div>
        </div>

        {/* Insight cards */}
        <div className="grid grid-cols-3 gap-4 mt-6">
          <div className="bg-teal/8 border border-teal/20 rounded-2xl p-4">
            <div className="flex items-center gap-2 mb-2">
              <TrendingUp size={14} className="text-teal" />
              <p className="text-teal font-semibold text-xs">Protect Strategy</p>
            </div>
            <p className="text-slate-600 text-xs leading-relaxed">
              {matrix.protect_count?.toLocaleString()} accounts in HIGH + top MEDIUM tiers.
              Target 3–6 field visits/year per account. These drive the majority of current revenue.
            </p>
          </div>
          <div className="bg-amber/8 border border-amber/20 rounded-2xl p-4">
            <div className="flex items-center gap-2 mb-2">
              <AlertTriangle size={14} className="text-amber" />
              <p className="text-amber font-semibold text-xs">At-Risk Recovery</p>
            </div>
            <p className="text-slate-600 text-xs leading-relaxed">
              {matrix.at_risk_count?.toLocaleString()} accounts at risk of churn. LOW tier with medium/low potential.
              Deploy recovery campaign with 2–3 targeted visits.
            </p>
          </div>
          <div className="bg-slate-50 border border-slate-200 rounded-2xl p-4">
            <div className="flex items-center gap-2 mb-2">
              <TrendingDown size={14} className="text-slate-400" />
              <p className="text-slate-500 font-semibold text-xs">Prospect Pool</p>
            </div>
            <p className="text-slate-600 text-xs leading-relaxed">
              {((matrix.grand_total || 0) - (matrix.protect_count || 0) - (matrix.at_risk_count || 0)).toLocaleString()} accounts in NO REVENUE / VERY LOW tiers.
              Focus outreach on High + Medium potential columns.
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}
