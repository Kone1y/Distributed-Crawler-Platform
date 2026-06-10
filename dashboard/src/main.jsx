import React from 'react'
import ReactDOM from 'react-dom/client'
import App from './App'
import './App.css'

console.log('main.jsx loaded, React version:', React.version)

const root = ReactDOM.createRoot(document.getElementById('root'))
root.render(React.createElement(App))
console.log('App rendered')
