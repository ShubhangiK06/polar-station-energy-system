'use client'

import { useState } from 'react'
import {
  AlertTriangle,
  ArrowDownRight,
  ArrowUpRight,
  BatteryCharging,
  Check,
  ChevronDown,
  CircleAlert,
  CircleCheck,
  CloudSnow,
  Fuel,
  Gauge,
  Info,
  Leaf,
  MoreHorizontal,
  Power,
  Settings2,
  Snowflake,
  Sun,
  Wind,
  Zap,
} from 'lucide-react'

const alerts = [
  { severity: 'critical', equipment: 'HVAC-02 · Heating loop', message: 'Temperature variance detected', time: '12 min ago' },
  { severity: 'warning', equipment: 'Turbine B · Wind array', message: 'Output below forecast by 18%', time: '28 min ago' },
  { severity: 'info', equipment: 'Fuel sensor · Tank 01', message: 'Calibration due in 6 days', time: '1 hr ago' },
  { severity: 'success', equipment: 'Solar array · Roof deck', message: 'Daily target reached', time: '2 hrs ago' },
]

const tiers = [
  { name: 'Critical', detail: 'Life support & safety', enabled: true, color: 'text-rose-300' },
  { name: 'Important', detail: 'Labs & communications', enabled: true, color: 'text-amber-300' },
  { name: 'Low', detail: 'Comfort & non-essential', enabled: false, color: 'text-slate-400' },
]

function Card({ children, className = '' }: { children: React.ReactNode; className?: string }) {
  return <section className={`dashboard-card ${className}`}>{children}</section>
}

function CardHeading({ eyebrow, title, icon }: { eyebrow: string; title: string; icon: React.ReactNode }) {
  return (
    <div className="card-heading">
      <div className="card-icon">{icon}</div>
      <div><p className="eyebrow">{eyebrow}</p><h2>{title}</h2></div>
      <button className="icon-button" aria-label={`More ${title} options`}><MoreHorizontal size={18} /></button>
    </div>
  )
}

function TrendLine() {
  return (
    <div className="trend-wrap" aria-label="Fuel runway trend rising slightly over the last seven days">
      <div className="trend-labels"><span>Last 7 days</span><span className="trend-positive"><ArrowUpRight size={13} /> +4.2 days</span></div>
      <svg viewBox="0 0 360 74" role="img" aria-hidden="true" preserveAspectRatio="none" className="trend-chart">
        <defs><linearGradient id="runwayFill" x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="var(--cyan)" stopOpacity=".22" /><stop offset="100%" stopColor="var(--cyan)" stopOpacity="0" /></linearGradient></defs>
        <path d="M0 61 C18 58 26 44 45 51 S76 45 91 48 S119 30 138 37 S163 31 181 35 S208 15 229 26 S252 20 270 25 S299 15 315 17 S342 9 360 12 L360 74 L0 74 Z" fill="url(#runwayFill)" />
        <path d="M0 61 C18 58 26 44 45 51 S76 45 91 48 S119 30 138 37 S163 31 181 35 S208 15 229 26 S252 20 270 25 S299 15 315 17 S342 9 360 12" fill="none" stroke="var(--cyan)" strokeWidth="2.5" vectorEffect="non-scaling-stroke" />
      </svg>
    </div>
  )
}

function DonutChart() {
  return <div className="donut" role="img" aria-label="Energy mix: 52 percent solar, 31 percent wind, 17 percent diesel"><div><strong>83%</strong><span>renewable</span></div></div>
}

export default function Page() {
  const [station, setStation] = useState('Bharati')
  const [status, setStatus] = useState('Normal')
  const [approved, setApproved] = useState(false)
  const [enabled, setEnabled] = useState(tiers.map((tier) => tier.enabled))

  return (
    <main className="dashboard-shell">
      <header className="topbar">
        <div className="brand-lockup"><div className="brand-mark"><Snowflake size={22} /></div><div><p className="brand-kicker">NATIONAL CENTRE FOR POLAR RESEARCH</p><h1>Polar Station <span>Energy</span></h1></div></div>
        <div className="header-controls">
          <label className="station-select"><span>Station</span><select value={station} onChange={(event) => setStation(event.target.value)} aria-label="Select station"><option>Bharati</option><option>Maitri</option></select><ChevronDown size={15} /></label>
          <button className={`status-badge ${status.toLowerCase()}`} onClick={() => setStatus(status === 'Normal' ? 'Warning' : status === 'Warning' ? 'Critical' : 'Normal')}><span className="status-dot" /> {status}</button>
          <button className="avatar" aria-label="Open profile">AR</button>
        </div>
      </header>

      <div className="dashboard-intro"><div><p className="eyebrow">LIVE OPERATIONS · 29 AUG 2026 / 14:42 UTC</p><h2>Station overview</h2></div><div className="live-pill"><span /> Data streaming normally</div></div>

      <div className="dashboard-grid">
        <Card className="runway-card"><CardHeading eyebrow="Fuel runway" title="Days remaining" icon={<Fuel size={18} />} /><div className="metric-row"><div className="big-number">63<span> days</span></div><div className="confidence"><span>Confidence range</span><strong>55–70 days</strong><small>Based on current load</small></div></div><TrendLine /></Card>

        <Card className="renewable-card"><CardHeading eyebrow="Renewable energy" title="Today&apos;s energy mix" icon={<Leaf size={18} />} /><div className="donut-layout"><DonutChart /><div className="legend"><div><i className="solar" /><span>Solar</span><strong>52%</strong></div><div><i className="wind" /><span>Wind</span><strong>31%</strong></div><div><i className="diesel" /><span>Diesel</span><strong>17%</strong></div></div></div><p className="card-footnote"><ArrowUpRight size={14} /> 8% more renewable than yesterday</p></Card>

        <Card className="zones-card"><CardHeading eyebrow="Zone power usage" title="Current power draw" icon={<Gauge size={18} />} /><div className="zone-total"><strong>184</strong><span>kW total</span><span className="trend-positive"><ArrowDownRight size={13} /> 6.4%</span></div><div className="bars" aria-label="Power draw by zone"><div className="bar-group"><span className="bar-value">72</span><div className="bar-track"><div className="bar-fill heating" style={{ height: '88%' }} /></div><span>Heating</span></div><div className="bar-group"><span className="bar-value">48</span><div className="bar-track"><div className="bar-fill labs" style={{ height: '60%' }} /></div><span>Labs</span></div><div className="bar-group"><span className="bar-value">36</span><div className="bar-track"><div className="bar-fill kitchen" style={{ height: '45%' }} /></div><span>Kitchen</span></div><div className="bar-group"><span className="bar-value">28</span><div className="bar-track"><div className="bar-fill dorms" style={{ height: '35%' }} /></div><span>Dorms</span></div></div></Card>

        <Card className="alerts-card"><CardHeading eyebrow="Attention required" title="Alerts" icon={<CircleAlert size={18} />} /><div className="alert-list">{alerts.map((alert) => <div className="alert-item" key={alert.equipment}><div className={`severity-icon ${alert.severity}`}>{alert.severity === 'critical' ? <AlertTriangle size={15} /> : alert.severity === 'warning' ? <AlertTriangle size={15} /> : alert.severity === 'success' ? <CircleCheck size={15} /> : <Info size={15} />}</div><div className="alert-copy"><strong>{alert.equipment}</strong><span>{alert.message}</span></div><time>{alert.time}</time></div>)}</div><button className="view-all">View alert history <ArrowUpRight size={14} /></button></Card>

        <Card className="shedding-card"><CardHeading eyebrow="Demand response" title="Load shedding status" icon={<Power size={18} />} /><div className="tier-list">{tiers.map((tier, index) => <div className="tier-row" key={tier.name}><div className="tier-marker" /><div><strong className={tier.color}>{tier.name}</strong><span>{tier.detail}</span></div><button className={`toggle ${enabled[index] ? 'on' : ''}`} onClick={() => setEnabled((current) => current.map((value, item) => item === index ? !value : value))} aria-label={`${tier.name} load shedding ${enabled[index] ? 'on' : 'off'}`}><span /></button><small>{enabled[index] ? 'ON' : 'OFF'}</small></div>)}</div><button className={`approve-button ${approved ? 'approved' : ''}`} onClick={() => setApproved(true)}>{approved ? <><Check size={16} /> Shedding approved</> : <><Zap size={16} /> Approve shedding</>}</button></Card>

        <Card className="savings-card"><CardHeading eyebrow="Impact this month" title="CO₂ / fuel savings" icon={<BatteryCharging size={18} />} /><div className="savings-grid"><div><span>Diesel saved</span><strong>2,840 <small>L</small></strong><em><ArrowUpRight size={13} /> 12.6% vs baseline</em></div><div><span>CO₂ avoided</span><strong>7,524 <small>kg</small></strong><em><ArrowUpRight size={13} /> 9.8% vs baseline</em></div></div><div className="savings-progress"><div><span>Monthly target</span><strong>78%</strong></div><div className="progress-track"><div /></div></div></Card>
      </div>
      <footer className="dashboard-footer"><span><CloudSnow size={14} /> Harsh environment monitoring enabled</span><span>Last sync 14:42:08 UTC <Settings2 size={14} /></span></footer>
    </main>
  )
}
