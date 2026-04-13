import { useApp } from '../context/AppContext'

export default function TopNav() {
  const { currentView, setCurrentView } = useApp()

  return (
    <header className="topbar">
      <div>
        <div className="brand">🥚 识字乐园</div>
        <div className="brand-subtitle">100 字启蒙卡片 · 每天 5 分钟，和小宝一起快乐认字</div>
      </div>
      <nav className="nav-tabs">
        <button className={currentView === 'home' ? 'active' : ''} onClick={() => setCurrentView('home')}>首页</button>
        <button className={currentView === 'today' ? 'active' : ''} onClick={() => setCurrentView('today')}>今日学习</button>
        <button className={currentView === 'cards' ? 'active' : ''} onClick={() => setCurrentView('cards')}>全部字卡</button>
        <button className={currentView === 'print' ? 'active' : ''} onClick={() => setCurrentView('print')}>打印模式</button>
      </nav>
    </header>
  )
}
