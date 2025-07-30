import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import https from 'https';

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    // https://vitejs.dev/config/server-options.html
    proxy: {
      // string shorthand: http://localhost:5173/foo -> http://localhost:4567/foo
      '/foo': 'http://localhost:4567',
      // with options: http://localhost:5173/api/bar-> http://jsonplaceholder.typicode.com/bar
      '/api': {
        agent: new https.Agent(),
        target: 'https://rnanq-72-22-168-26.a.free.pinggy.online', // PUT YOUR SERVER HERE
        headers: {
          'X-Pinggy-No-Screen': 'ok'
        },
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/api/, ''),
      },
      // with RegEx: http://localhost:5173/fallback/ -> http://jsonplaceholder.typicode.com/
      '^/fallback/.*': {
        target: 'http://jsonplaceholder.typicode.com',
        changeOrigin: true,
        rewrite: (path) => path.replace(/^\/fallback/, ''),
      },
    },
    headers: {
      'X-Pinggy-No-Screen': 'ok'
    }
  },
})
