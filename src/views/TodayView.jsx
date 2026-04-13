import { useState } from 'react'
import { useApp } from '../context/AppContext'
import { cards } from '../data/cards'
import Card from '../components/Card'

function seededShuffle(array, seed) {
  const rng = () => { seed = (seed * 9301 + 49297) % 233280; return seed / 233280 }
  const shuffled = [...array]
  for (let i = shuffled.length - 1; i > 0; i--) {
    const j = Math.floor(rng() * (i + 1));
    [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]]
  }
  return shuffled
}

function getTodaySeed() {
  const d = new Date()
  return d.getFullYear() * 10000 + (d.getMonth() + 1) * 100 + d.getDate()
}

export default function TodayView() {
  const { favorites } = useApp()
  const [cardCount, setCardCount] = useState(() => {
    const saved = localStorage.getItem('hanzi-today-count')
    return saved === '4' ? 4 : 8
  })
  const [seed, setSeed] = useState(getTodaySeed)
  const [levelFilter, setLevelFilter] = useState('all')

  const handleCountChange = (count) => {
    setCardCount(count)
    localStorage.setItem('hanzi-today-count', String(count))
  }

  const shuffle = () => setSeed((s) => s + 1)

  const pool = levelFilter === 'all' ? cards : cards.filter((c) => String(c.level) === levelFilter)
  const favCards = pool.filter((c) => favorites.includes(c.char))
  const nonFavCards = pool.filter((c) => !favorites.includes(c.char))
  const shuffledNonFav = seededShuffle(nonFavCards, seed)
  const todayCards = [...favCards, ...shuffledNonFav].slice(0, cardCount)

  return (
    <main className="page">
      <section className="section-heading compact">
        <h2>今日学习</h2>
        <p>已收藏 {favorites.length} 张，今天先学 {todayCards.length} 张。</p>
      </section>

      <div className="status-row">
        <div className="today-controls">
          <div className="segment-group">
            <button className={`segment-btn ${cardCount === 4 ? 'active' : ''}`} onClick={() => handleCountChange(4)}>4 张</button>
            <button className={`segment-btn ${cardCount === 8 ? 'active' : ''}`} onClick={() => handleCountChange(8)}>8 张</button>
          </div>
          <div className="segment-group">
            <button className={`segment-btn ${levelFilter === 'all' ? 'active' : ''}`} onClick={() => setLevelFilter('all')}>全部</button>
            <button className={`segment-btn ${levelFilter === '1' ? 'active' : ''}`} onClick={() => setLevelFilter('1')}>L1</button>
            <button className={`segment-btn ${levelFilter === '2' ? 'active' : ''}`} onClick={() => setLevelFilter('2')}>L2</button>
            <button className={`segment-btn ${levelFilter === '3' ? 'active' : ''}`} onClick={() => setLevelFilter('3')}>L3</button>
            <button className={`segment-btn ${levelFilter === '4' ? 'active' : ''}`} onClick={() => setLevelFilter('4')}>L4</button>
          </div>
          <button className="shuffle-btn" onClick={shuffle}>🔀 换一组</button>
        </div>
      </div>

      <div className="status-row">
        <div className="status-card">⭐ 今日点亮 {todayCards.length} 张卡</div>
        <div className="status-card">📚 全字库 {cards.length} 张</div>
        <div className="status-card">🔊 点喇叭听发音</div>
        <div className="status-card">🔄 点卡片看背面</div>
      </div>

      <div className="card-grid">
        {todayCards.map((card, i) => (
          <Card key={card.char} card={card} index={i} />
        ))}
      </div>
    </main>
  )
}
