import { createContext, useContext, useEffect, useMemo, useState } from 'react'
import { cards } from '../data/cards'

const AppContext = createContext()

export function useApp() {
  return useContext(AppContext)
}

export function AppProvider({ children }) {
  const [currentView, setCurrentView] = useState('home')
  const [favorites, setFavorites] = useState(() => {
    const saved = localStorage.getItem('hanzi-favorites')
    return saved ? JSON.parse(saved) : ['我', '你', '猫', '门']
  })
  const [levelFilter, setLevelFilter] = useState('all')
  const [categoryFilter, setCategoryFilter] = useState('全部分类')
  const [keyword, setKeyword] = useState('')

  useEffect(() => {
    localStorage.setItem('hanzi-favorites', JSON.stringify(favorites))
  }, [favorites])

  const filteredCards = useMemo(() => {
    return cards.filter((card) => {
      const matchesLevel = levelFilter === 'all' || String(card.level) === levelFilter
      const matchesCategory = categoryFilter === '全部分类' || card.category === categoryFilter
      const q = keyword.trim().toLowerCase()
      const matchesKeyword = !q || [card.char, card.pinyin, card.word].some((item) => item.toLowerCase().includes(q))
      return matchesLevel && matchesCategory && matchesKeyword
    })
  }, [levelFilter, categoryFilter, keyword])

  const toggleFavorite = (char) => {
    setFavorites((prev) => (prev.includes(char) ? prev.filter((item) => item !== char) : [...prev, char]))
  }

  const value = {
    currentView, setCurrentView,
    favorites, toggleFavorite,
    levelFilter, setLevelFilter,
    categoryFilter, setCategoryFilter,
    keyword, setKeyword,
    filteredCards,
  }

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>
}
