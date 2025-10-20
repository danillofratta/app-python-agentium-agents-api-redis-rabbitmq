import { useEffect, useState, useRef } from 'react'

export default function TasksPage() {
  const [userId, setUserId] = useState('user-1') 
  const [tasks, setTasks] = useState([])
  const wsRef = useRef(null)

  useEffect(() => {
    if (!userId) return

    if (wsRef.current) wsRef.current.close()

    const ws = new WebSocket(`ws://localhost:8000/ws/tasks-redis/${userId}`)
    wsRef.current = ws

    ws.onopen = () => console.log('WS conectado', userId)
    ws.onmessage = (e) => {
      const msg = JSON.parse(e.data)
      if (msg.type === 'initial_list') {
        setTasks(msg.tasks)
      } else if (msg.type === 'update') {
        setTasks(prev => {
          const exists = prev.find(t => t.task_id === msg.task.task_id)
          if (exists) {
            // atualiza
            return prev.map(t => t.task_id === msg.task.task_id ? msg.task : t)
          } else {
            // adiciona nova
            return [msg.task, ...prev]
          }
        })
      }
    }

    ws.onclose = () => console.log('WS closed', userId)
    ws.onerror = (err) => console.error(err)

    return () => ws.close()
  }, [userId])

  return (
    <div style={{ padding: 20 }}>
      <h1>Tasks do usuário {userId}</h1>
      <input
        value={userId}
        onChange={e => setUserId(e.target.value)}
        placeholder="UserId"
      />
      <ul>
        {tasks.map(t => (
          <li key={t.task_id}>
            {t.task_id} - {t.status} - {JSON.stringify(t.result || t.payload)}
          </li>
        ))}
      </ul>
    </div>
  )
}
