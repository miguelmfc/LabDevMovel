import json
import redis

def get_redis():
    return redis.Redis(
        host="redis-19726.crce278.sa-east-1-2.ec2.cloud.redislabs.com",
        port=19726,
        password="OGCb49rRLhBb2hZ2wP6KqWHVHbcBsGP3",
        ssl=False,
        decode_responses=True
    )

r = get_redis()
r.ping()

print("[Instancia B] Nova instância conectada ao Redis.")

def get_session(user_id: str):
    raw = r.get(f"session:{user_id}")
    return json.loads(raw) if raw else {}

sessao = get_session("user_42")

if sessao:
    print(f"[Instancia B] Sessao recuperada: {sessao}")
    print("[Instancia B] O usuário não percebeu a migração.")
else:
    print("[Instancia B] Sessao nao encontrada. Execute instancia_a.py primeiro.")