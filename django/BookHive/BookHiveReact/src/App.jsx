import { useState } from 'react'
import Book from './components/pages/AllBooks'
import './App.css'
import AllBooks from './components/pages/AllBooks'

function App() {
  const [count, setCount] = useState(0)

  return (
    <>
      <AllBooks />
    </>
  )
}

export default App
