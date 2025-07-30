import { useState, useCallback } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from '/vite.svg'
import flourishLogo from '/flourish.svg'
import './App.css'

function App() {
  const [count, setCount] = useState(0)
  const [data, setData] = useState(null);

  const handleApiButtonClick = useCallback(() => {
    fetch('api/test.json')
      .then(response => response.json())
      .then(json => {
        console.log(json)
        setData(json)
      })
  }, [setData]);

  return (
    <>
      <div>
        <a href="https://www.flourish.com" target="_blank">
          <img src={flourishLogo} className="logo" alt="Flourish logo" />
        </a>
      </div>
      <div>
        <a href="https://vitejs.dev" target="_blank">
          <img src={viteLogo} className="logo" alt="Vite logo" />
        </a>
        <a href="https://react.dev" target="_blank">
          <img src={reactLogo} className="logo react" alt="React logo" />
        </a>
      </div>
      <h1>Flourish + Vite + React</h1>
      <div className="card">
        <button onClick={() => setCount((count) => count + 1)}>
          count is {count}
        </button>
        <button onClick={handleApiButtonClick}>
          Call An Api
        </button>
        {data && (<p>
          API Data {JSON.stringify(data)}
        </p>)}
        <p>
          Edit <code>src/App.tsx</code> and save to test HMR
        </p>
      </div>
      <p className="read-the-docs">
        Click on the Vite and React logos to learn more
      </p>
    </>
  )
}

export default App
