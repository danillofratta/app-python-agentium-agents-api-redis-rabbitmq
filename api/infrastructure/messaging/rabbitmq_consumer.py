import json, asyncio, aio_pika
from infrastructure.messaging.redis_manager import RedisManager
from infrastructure.websocket.connection_manager import ConnectionManager
from config.settings import settings

async def rmq_updates_listener():
    redis_conn = await RedisManager.get_client()
    conn = await aio_pika.connect_robust(settings.RABBIT_URL)
    ch = await conn.channel()
    exch = await ch.declare_exchange("updates", aio_pika.ExchangeType.FANOUT)
    q = await ch.declare_queue(exclusive=True)
    await q.bind(exch)

    async with q.iterator() as queue_iter:
        async for message in queue_iter:
            async with message.process():
                data = json.loads(message.body)
                user_id = data.get("user_id")

                if user_id:
                    await redis_conn.publish(f"user_updates:{user_id}", json.dumps(data))
                else:
                    await redis_conn.publish("user_updates:all", json.dumps(data))

                # espera pequena para garantir socket conectado
                await asyncio.sleep(0.2)
                await ConnectionManager.broadcast(user_id, {"type": "update", "task": data})
