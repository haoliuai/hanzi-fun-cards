import { useEffect } from 'react'
import { useApp } from '../context/AppContext'
import { speak } from '../utils/speech'

export default function CardModal({ card, onClose }) {
  const { favorites, toggleFavorite } = useApp()
  const favorite = favorites.includes(card.char)

  useEffect(() => {
    const handleKey = (e) => { if (e.key === 'Escape') onClose() }
    document.addEventListener('keydown', handleKey)
    document.body.style.overflow = 'hidden'
    return () => {
      document.removeEventListener('keydown', handleKey)
      document.body.style.overflow = ''
    }
  }, [onClose])

  const imgSrc = `/images/${card.char}.webp`

  return (
    <div className="modal-overlay" onClick={onClose}>
      <div className={`modal-card ${card.themeColor}`} onClick={(e) => e.stopPropagation()}>
        <button className="modal-close" onClick={onClose}>✕</button>

        <div className="modal-header">
          <span className="modal-level">Level {card.level}</span>
          <span className="modal-category">{card.category}</span>
        </div>

        <div className="modal-illustration">
          <img
            src={imgSrc}
            alt={card.char}
            className="modal-image"
            onError={(e) => { e.target.style.display = 'none'; e.target.nextSibling.style.display = 'flex' }}
          />
          <div className="modal-emoji-fallback" style={{ display: 'none' }}>
            {card.emoji}
          </div>
        </div>

        <div className="modal-hanzi">{card.char}</div>
        <div className="modal-pinyin">{card.pinyin}</div>

        <div className="modal-details">
          <div className="modal-word">{card.word}</div>
          <p className="modal-phrase">{card.phrase}</p>
        </div>

        <div className="modal-prompt-box">
          <div className="modal-prompt-label">一起玩</div>
          <p className="modal-prompt-text">{card.prompt}</p>
        </div>

        <div className="modal-actions">
          <button
            className={`modal-btn modal-fav-btn ${favorite ? 'active' : ''}`}
            onClick={() => toggleFavorite(card.char)}
          >
            {favorite ? '⭐ 已收藏' : '☆ 收藏'}
          </button>
          <button
            className="modal-btn modal-speak-btn"
            onClick={() => speak(card.audioText, card.char)}
          >
            🔊 听发音
          </button>
        </div>
      </div>
    </div>
  )
}
