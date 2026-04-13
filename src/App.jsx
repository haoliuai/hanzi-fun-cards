import { AppProvider, useApp } from './context/AppContext'
import TopNav from './components/TopNav'
import HomeView from './views/HomeView'
import TodayView from './views/TodayView'
import CardsView from './views/CardsView'
import PrintView from './views/PrintView'
import './index.css'

function AppContent() {
  const { currentView } = useApp()

  return (
    <div className="app-shell">
      <TopNav />
      {currentView === 'home' && <HomeView />}
      {currentView === 'today' && <TodayView />}
      {currentView === 'cards' && <CardsView />}
      {currentView === 'print' && <PrintView />}
    </div>
  )
}

export default function App() {
  return (
    <AppProvider>
      <AppContent />
    </AppProvider>
  )
}
