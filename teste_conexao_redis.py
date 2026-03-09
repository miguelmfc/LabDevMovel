from redis_config import get_redis

r = get_redis()

try:
    r.ping()
    print("Conectado ao Redis!")

    r.set("lab5", "funcionando")
    print("Valor:", r.get("lab5"))

except Exception as e:
    print("Erro:", e)