import { useState } from 'react'
import { useApp } from '../context/AppContext'
import { cards } from '../data/cards'

export default function PrintView() {
  const { favorites, filteredCards } = useApp()
  const [printSource, setPrintSource] = useState('favorites')
  const [colorMode, setColorMode] = useState('color')

  const favCards = cards.filter((card) => favorites.includes(card.char))

  const printCards =
    printSource === 'all' ? cards
    : printSource === 'favorites' ? (favCards.length ? favCards : cards.slice(0, 12))
    : filteredCards

  return (
    <main className="page print-page">
      <section className="section-heading compact">
        <h2>打印模式</h2>
        <p>选择要打印的字卡，剪下来就能陪孩子玩。</p>
      </section>
      <div className="print-toolbar">
        <div className="segment-group">
          <button className={`segment-btn ${printSource === 'all' ? 'active' : ''}`} onClick={() => setPrintSource('all')}>
            全部字卡 ({cards.length})
          </button>
          <button className={`segment-btn ${printSource === 'favorites' ? 'active' : ''}`} onClick={() => setPrintSource('favorites')}>
            已收藏 ({favCards.length})
          </button>
          <button className={`segment-btn ${printSource === 'filtered' ? 'active' : ''}`} onClick={() => setPrintSource('filtered')}>
            筛选结果 ({filteredCards.length})
          </button>
        </div>
        <div className="segment-group">
          <button className={`segment-btn ${colorMode === 'color' ? 'active' : ''}`} onClick={() => setColorMode('color')}>彩色</button>
          <button className={`segment-btn ${colorMode === 'bw' ? 'active' : ''}`} onClick={() => setColorMode('bw')}>黑白省墨</button>
        </div>
        <div className="status-card">当前可打印 {printCards.length} 张</div>
        <button onClick={() => window.print()}>🖨️ 立即打印</button>
      </div>
      <div className={`print-grid ${colorMode === 'bw' ? 'bw-mode' : ''}`}>
        {printCards.map((card, i) => (
          <div key={card.char} className={`print-card ${colorMode === 'color' ? card.themeColor : 'bw'} ${(i + 1) % 12 === 0 ? 'page-break' : ''}`}>
            <div className="print-hanzi">{card.char}</div>
            <div className="print-pinyin">{card.pinyin}</div>
            <div className="print-emoji">{card.emoji}</div>
          </div>
        ))}
      </div>
    </main>
  )
}
