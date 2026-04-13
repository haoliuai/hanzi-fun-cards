import { useApp } from '../context/AppContext'
import FilterBar from '../components/FilterBar'
import Card from '../components/Card'

export default function CardsView() {
  const { filteredCards, levelFilter, categoryFilter, keyword, setLevelFilter, setCategoryFilter, setKeyword } = useApp()

  const hasActiveFilter = levelFilter !== 'all' || categoryFilter !== '全部分类' || keyword.trim() !== ''

  const clearFilters = () => {
    setLevelFilter('all')
    setCategoryFilter('全部分类')
    setKeyword('')
  }

  return (
    <main className="page">
      <section className="section-heading compact">
        <h2>全部字卡</h2>
        <p>按等级、分类和关键词筛一筛，给今天的小课堂配一组顺手的卡片。</p>
      </section>
      <FilterBar />
      {hasActiveFilter && (
        <div className="active-filters">
          {levelFilter !== 'all' && (
            <span className="filter-pill" onClick={() => setLevelFilter('all')}>Level {levelFilter} ✕</span>
          )}
          {categoryFilter !== '全部分类' && (
            <span className="filter-pill" onClick={() => setCategoryFilter('全部分类')}>{categoryFilter} ✕</span>
          )}
          {keyword.trim() && (
            <span className="filter-pill" onClick={() => setKeyword('')}>"{keyword}" ✕</span>
          )}
          <button className="clear-filters-btn" onClick={clearFilters}>清空筛选</button>
        </div>
      )}
      <div className="results-tip">当前找到 {filteredCards.length} 张字卡</div>
      {filteredCards.length > 0 ? (
        <div className="card-grid">
          {filteredCards.map((card, i) => (
            <Card key={card.char} card={card} index={i} />
          ))}
        </div>
      ) : (
        <div className="empty-state">
          <div className="empty-emoji">🤔</div>
          <p>没有找到匹配的字卡哦</p>
          <p className="empty-hint">试试换个关键词或清空筛选？</p>
          <button className="clear-filters-btn" onClick={clearFilters}>清空筛选</button>
        </div>
      )}
    </main>
  )
}
