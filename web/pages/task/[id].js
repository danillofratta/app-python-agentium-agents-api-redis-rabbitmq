import { useEffect, useState } from 'react'
import { useRouter } from 'next/router'

export default function TaskPage() {
  const router = useRouter()
  const { id } = router.query
  const [logs, setLogs] = useState([])

  useEffect(() => {
    if (!router.isReady) return
    const user = router.query.user || 'user-1'
    const ws = new WebSocket(`ws://localhost:8000/ws/updates/${user}`)
    ws.onmessage = (e) => {
      const data = JSON.parse(e.data)
      if (data.task_id === id) {
        setLogs(prev => [...prev, data])
      }
    }
    ws.onopen = () => {
      console.log('ws open')
    }
    return () => ws.close()
  }, [router.isReady])

  return (
    <div style={{ padding:20 }}>
      <h1>Task {id}</h1>
      <ul>
        {logs.map((l,i)=> <li key={i}><pre>{JSON.stringify(l)}</pre></li>)}
      </ul>
    </div>
  )
}
