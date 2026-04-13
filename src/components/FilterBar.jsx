import { useApp } from '../context/AppContext'
import { levelLabels, categories } from '../data/cards'

export default function FilterBar() {
  const { levelFilter, setLevelFilter, categoryFilter, setCategoryFilter, keyword, setKeyword } = useApp()

  return (
    <section className="filters">
      <select value={levelFilter} onChange={(e) => setLevelFilter(e.target.value)}>
        {levelLabels.map((item) => (
          <option key={item.value} value={item.value}>{item.label}</option>
        ))}
      </select>
      <select value={categoryFilter} onChange={(e) => setCategoryFilter(e.target.value)}>
        {categories.map((item) => (
          <option key={item} value={item}>{item}</option>
        ))}
      </select>
      <input
        value={keyword}
        onChange={(e) => setKeyword(e.target.value)}
        placeholder="搜索汉字 / 拼音 / 组词"
      />
    </section>
  )
}
