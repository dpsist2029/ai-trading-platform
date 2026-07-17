import React from 'react';
import ReactDOM from 'react-dom/client';
import { createChart, ColorType } from 'lightweight-charts';
import { Activity, Bell, Bot, Gauge, LineChart, Shield, WalletCards } from 'lucide-react';
import './styles.css';

const candles = [
  { time: '2026-07-10', open: 184, high: 188, low: 181, close: 187 },
  { time: '2026-07-11', open: 187, high: 191, low: 185, close: 190 },
  { time: '2026-07-12', open: 190, high: 193, low: 187, close: 189 },
  { time: '2026-07-13', open: 189, high: 195, low: 188, close: 194 },
  { time: '2026-07-14', open: 194, high: 198, low: 192, close: 197 },
  { time: '2026-07-15', open: 197, high: 199, low: 193, close: 195 },
  { time: '2026-07-16', open: 195, high: 201, low: 194, close: 200 }
];

function ChartPanel() {
  const ref = React.useRef<HTMLDivElement | null>(null);

  React.useEffect(() => {
    if (!ref.current) return;
    const chart = createChart(ref.current, {
      layout: { background: { type: ColorType.Solid, color: '#101418' }, textColor: '#d6dde5' },
      grid: { vertLines: { color: '#202832' }, horzLines: { color: '#202832' } },
      width: ref.current.clientWidth,
      height: 360
    });
    const series = chart.addCandlestickSeries({
      upColor: '#2dd4bf',
      downColor: '#fb7185',
      borderVisible: false,
      wickUpColor: '#2dd4bf',
      wickDownColor: '#fb7185'
    });
    series.setData(candles);
    const resize = () => ref.current && chart.applyOptions({ width: ref.current.clientWidth });
    window.addEventListener('resize', resize);
    return () => {
      window.removeEventListener('resize', resize);
      chart.remove();
    };
  }, []);

  return <div className="chart" ref={ref} />;
}

function Metric({ label, value, icon }: { label: string; value: string; icon: React.ReactNode }) {
  return <section className="metric"><div>{icon}</div><span>{label}</span><strong>{value}</strong></section>;
}

function App() {
  return (
    <main className="shell">
      <aside className="sidebar">
        <h1>AI Trading</h1>
        <nav>
          <a className="active"><LineChart size={18}/> Dashboard</a>
          <a><Bot size={18}/> Models</a>
          <a><Shield size={18}/> Risk</a>
          <a><WalletCards size={18}/> Portfolio</a>
          <a><Bell size={18}/> Alerts</a>
        </nav>
      </aside>
      <section className="workspace">
        <header className="topbar">
          <div><p>Live workspace</p><h2>Paper trading control room</h2></div>
          <button><Activity size={18}/> WebSocket connected</button>
        </header>
        <div className="metrics">
          <Metric label="Equity" value="$100,000" icon={<WalletCards size={20}/>} />
          <Metric label="Sharpe" value="1.42" icon={<Gauge size={20}/>} />
          <Metric label="Confidence" value="68%" icon={<Bot size={20}/>} />
          <Metric label="Drawdown" value="6.1%" icon={<Shield size={20}/>} />
        </div>
        <section className="panel"><ChartPanel /></section>
        <section className="lower">
          <div className="tablePane"><h3>Signals</h3><table><tbody><tr><td>AAPL</td><td>Buy</td><td>0.62</td></tr><tr><td>MSFT</td><td>Hold</td><td>0.51</td></tr><tr><td>BTC-USD</td><td>Buy</td><td>0.71</td></tr></tbody></table></div>
          <div className="tablePane"><h3>Risk Rules</h3><table><tbody><tr><td>Max daily loss</td><td>3%</td></tr><tr><td>Exposure</td><td>100%</td></tr><tr><td>ATR stop</td><td>2x</td></tr></tbody></table></div>
        </section>
      </section>
    </main>
  );
}

ReactDOM.createRoot(document.getElementById('root')!).render(<App />);
