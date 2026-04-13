import { useState } from 'react'
import { useApp } from '../context/AppContext'
import { speak } from '../utils/speech'
import CardModal from './CardModal'

export default function Card({ card, index = 0 }) {
  const { favorites, toggleFavorite } = useApp()
  const [showModal, setShowModal] = useState(false)
  const favorite = favorites.includes(card.char)

  return (
    <>
      <article className={`card ${card.themeColor}`} style={{ animationDelay: `${index * 50}ms` }}>
        <button className={`favorite-button ${favorite ? 'active' : ''}`} onClick={(e) => { e.stopPropagation(); toggleFavorite(card.char) }} aria-label="收藏字卡">
          {favorite ? '⭐' : '☆'}
        </button>
        <button className="sound-button" onClick={(e) => { e.stopPropagation(); speak(card.audioText, card.char) }} aria-label="播放发音">
          🔊
        </button>
        <button className="card-face card-front" onClick={() => setShowModal(true)}>
          <span className="level-badge">Level {card.level}</span>
          <div className="emoji">{card.emoji}</div>
          <div className="hanzi">{card.char}</div>
          <div className="pinyin">{card.pinyin}</div>
          <div className="category-tag">{card.category}</div>
        </button>
      </article>
      {showModal && <CardModal card={card} onClose={() => setShowModal(false)} />}
    </>
  )
}
