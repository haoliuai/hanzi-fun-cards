import { useApp } from '../context/AppContext'
import { cards } from '../data/cards'
import Card from '../components/Card'

export default function HomeView() {
  const { setCurrentView } = useApp()

  return (
    <main className="page home-page">
      <section className="hero-panel">
        <div className="hero-copy">
          <span className="pill">亲子共学 · 游戏识字</span>
          <h1>让识字像玩卡片游戏一样自然</h1>
          <p>
            从生活里的常见字开始，配上发音、翻转和小互动，让 4 岁小宝边玩边认识汉字。现在已经接入完整 100 字分级字库。
          </p>
          <div className="hero-actions">
            <button onClick={() => setCurrentView('today')}>开始今天学习</button>
            <button className="secondary" onClick={() => setCurrentView('cards')}>浏览全部字卡</button>
            <button className="ghost" onClick={() => setCurrentView('print')}>打印字卡</button>
          </div>
        </div>
        <div className="hero-art">
          <div className="cloud">☁️</div>
          <div className="rainbow">🌈</div>
          <div className="floating-card">字</div>
          <div className="floating-card small">猫</div>
        </div>
      </section>

      <section className="section-block">
        <div className="section-heading">
          <h2>今日推荐</h2>
          <p>先玩 4 张刚刚好的字卡，不累，也不无聊。整个字库共 {cards.length} 张。</p>
        </div>
        <div className="card-grid featured-grid">
          {cards.slice(0, 4).map((card, i) => (
            <Card key={card.char} card={card} index={i} />
          ))}
        </div>
      </section>
    </main>
  )
}
