import os

class Settings:
    RABBIT_URL = os.environ.get("RABBIT_URL", "amqp://guest:guest@localhost/")
    DATABASE_URL = os.environ.get("DATABASE_URL","postgresql://admin:root@localhost:5432/agentium")
    REDIS_HOST = os.environ.get("REDIS_HOST", "localhost")
    REDIS_PORT = int(os.environ.get("REDIS_PORT", "6379"))

settings = Settings()