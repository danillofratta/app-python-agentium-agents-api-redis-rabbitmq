import { useState } from 'react'

export default function Home() {
  const [userId, setUserId] = useState("user-1")
  const [merchant, setMerchant] = useState("")
  const [taskId, setTaskId] = useState(null)

  async function createTask(){
    const res = await fetch('http://localhost:8000/api/tasks', {
      method: 'POST',
      headers: {'Content-Type':'application/json'},
      body: JSON.stringify({ user_id: userId, type: 'categorize', payload: { merchant } })
    })
    const data = await res.json()
    setTaskId(data.task_id)
  }

  return (
    <div style={{ padding:20 }}>
      <h1>agentium - demo</h1>
      <div>
        <label>User ID: <input value={userId} onChange={e=>setUserId(e.target.value)} /></label>
      </div>
      <div>
        <label>Merchant: <input value={merchant} onChange={e=>setMerchant(e.target.value)} /></label>
      </div>
      <button onClick={createTask}>Create Task</button>
      {taskId && <div><p>Task created: {taskId}</p><a href={`/task/${taskId}?user=${userId}`}>Open task</a></div>}
    </div>
  )
}
