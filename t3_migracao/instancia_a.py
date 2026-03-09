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

print("[Instancia A] Conectada ao Redis Cloud.")

def save_session(user_id: str, data: dict):
    r.setex(
        name=f"session:{user_id}",
        time=3600,
        value=json.dumps(data)
    )
    print(f"[Instancia A] Sessao de '{user_id}' salva no Redis.")

# salvando sessão do usuário
save_session(
    "user_42",
    {
        "cart": ["item_1", "item_2"],
        "promo": "DESCONTO10"
    }
)

print("[Instancia A] Encerrando processo (simulando migração).")