import os, json, asyncio
import aio_pika
import asyncpg

RABBIT_URL = os.environ.get("RABBIT_URL","amqp://guest:guest@localhost/")
DATABASE_URL = os.environ.get("DATABASE_URL","postgresql://admin:root@localhost:5432/agentium")

async def publish_update(channel, data):
    exch = await channel.declare_exchange("updates", aio_pika.ExchangeType.FANOUT)
    await exch.publish(aio_pika.Message(body=json.dumps(data).encode()), routing_key="")

async def handle_message(message: aio_pika.IncomingMessage):
    async with message.process():
        payload = json.loads(message.body)
        task_id = payload['task_id']
        user_id = payload.get('user_id')

        # publish started
        await publish_update(channel, {
            "task_id": task_id,
            "user_id": user_id,
            "status": "processing",
            "progress": 10,
            "log": "started"
        })

        await asyncio.sleep(1.0)

        # fake categorization
        merchant = payload['payload'].get('merchant','')
        category = "Transporte" if "uber" in merchant.lower() or "taxi" in merchant.lower() else "Outros"
        result = {"category": category, "confidence": 0.85}

        # update database
        await update_task_in_db(task_id, "done", result)

        # publish done
        await publish_update(channel, {
            "task_id": task_id,
            "user_id": user_id,
            "status": "done",
            "result": result
        })

async def update_task_in_db(task_id: str, status: str, result: dict):
    conn = await asyncpg.connect(DATABASE_URL)
    await conn.execute("""
        UPDATE tasks
        SET status=$1, result=$2, updated_at=NOW()
        WHERE task_id=$3
    """, status, json.dumps(result), task_id)
    await conn.close()  

async def main():
    global channel
    connection = await aio_pika.connect_robust(RABBIT_URL)
    channel = await connection.channel()
    # declare tasks exchange and queue
    tasks_ex = await channel.declare_exchange("tasks", aio_pika.ExchangeType.DIRECT)
    q = await channel.declare_queue("agent.categorizer", durable=True)
    await q.bind(tasks_ex, routing_key="task.create")
    await q.consume(handle_message)
    print("Worker started, waiting for messages...")
    await asyncio.Future()

if __name__ == "__main__":
    asyncio.run(main())
