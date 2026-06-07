import { useState } from 'react'
import { Download, FileSpreadsheet, Globe, Users, CheckCircle2, ArrowRight } from 'lucide-react'

export default function ExportPanel({ market, segment, research, matrix }) {
  const [downloading, setDownloading] = useState(false)
  const [done, setDone] = useState(false)

  async function downloadExcel() {
    if (!market || !segment) return
    setDownloading(true)
    setDone(false)
    try {
      const res = await fetch(`/api/export/${market.code}/${segment.key}`)
      const blob = await res.blob()
      const url = URL.createObjectURL(blob)
      const a = document.createElement('a')
      a.href = url
      a.download = `Unilabs_Segmentation_${market.code}_${segment.key}_${new Date().toISOString().split('T')[0]}.xlsx`
      a.click()
      URL.revokeObjectURL(url)
      setDone(true)
      setTimeout(() => setDone(false), 3000)
    } catch (e) {
      alert('Export failed — ensure the backend is running and openpyxl is installed.')
    } finally {
      setDownloading(false)
    }
  }

  const ready = market && segment && research && matrix

  return (
    <div className="min-h-screen p-8">
      <div className="mb-8">
        <h1 className="text-2xl font-bold text-slate-800 mb-1">Export Reports</h1>
        <p className="text-slate-500 text-sm">Download formatted segmentation matrices for use in presentations and planning.</p>
      </div>

      <div className="max-w-2xl space-y-4">
        {/* Excel export card */}
        <div className={`bg-white rounded-2xl border shadow-sm p-6 transition-all ${
          ready ? 'border-slate-100' : 'border-slate-100 opacity-60'
        }`}>
          <div className="flex items-start gap-4">
            <div className="w-12 h-12 rounded-xl bg-emerald-50 border border-emerald-100 flex items-center justify-center flex-shrink-0">
              <FileSpreadsheet size={22} className="text-emerald-600" />
            </div>
            <div className="flex-1">
              <h3 className="font-semibold text-slate-800 mb-1">Segmentation Matrix — Excel</h3>
              <p className="text-slate-500 text-sm mb-1">
                Formatted .xlsx with colour-coded 5×4 matrix, data sources sheet, and key statistics.
              </p>
              {ready && (
                <div className="flex gap-3 mt-2">
                  <span className="inline-flex items-center gap-1.5 text-xs text-slate-500">
                    <Globe size={11} /> {market?.flag} {market?.name}
                  </span>
                  <span className="inline-flex items-center gap-1.5 text-xs text-slate-500">
                    <Users size={11} /> {segment?.label}
                  </span>
                  <span className="inline-flex items-center gap-1.5 text-xs text-slate-500">
                    {matrix?.universe?.toLocaleString()} accounts
                  </span>
                </div>
              )}
            </div>
            <button
              onClick={downloadExcel}
              disabled={!ready || downloading}
              className={`flex items-center gap-2 px-4 py-2.5 rounded-xl text-sm font-semibold transition-all shadow-sm ${
                done
                  ? 'bg-teal text-white shadow-teal/25'
                  : ready
                    ? 'bg-navy text-white hover:bg-navy-light shadow-navy/20'
                    : 'bg-slate-100 text-slate-400 cursor-not-allowed'
              }`}
            >
              {downloading ? (
                <span className="animate-pulse">Generating…</span>
              ) : done ? (
                <><CheckCircle2 size={15} /> Downloaded!</>
              ) : (
                <><Download size={15} /> Download</>
              )}
            </button>
          </div>
        </div>

        {/* What's included */}
        {ready && (
          <div className="bg-slate-50 rounded-2xl border border-slate-100 p-5 slide-in">
            <h4 className="font-semibold text-slate-600 text-xs uppercase tracking-wider mb-3">What's included in the export</h4>
            <div className="space-y-2">
              {[
                'Sheet 1: Colour-coded 5×4 segmentation matrix (protect = teal, at-risk = amber)',
                'Sheet 2: Data sources with URLs and fetch dates',
                `Universe of ${matrix?.universe?.toLocaleString()} accounts across all revenue tiers`,
                `Protect zone: ${matrix?.protect_count?.toLocaleString()} accounts highlighted`,
                `At-risk zone: ${matrix?.at_risk_count?.toLocaleString()} accounts highlighted`,
                'Revenue threshold annotations per row',
              ].map((item, i) => (
                <div key={i} className="flex items-start gap-2">
                  <ArrowRight size={12} className="text-teal mt-0.5 flex-shrink-0" />
                  <p className="text-slate-600 text-xs">{item}</p>
                </div>
              ))}
            </div>
          </div>
        )}

        {!ready && (
          <div className="text-center py-8">
            <p className="text-slate-400 text-sm">
              Select a market and segment in the <span className="font-medium text-navy">Research</span> tab first.
            </p>
          </div>
        )}
      </div>
    </div>
  )
}
