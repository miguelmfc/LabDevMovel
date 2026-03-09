import multiprocessing
import time
import redis
from contextlib import contextmanager

def get_redis():
    return redis.Redis(
        host="redis-19726.crce278.sa-east-1-2.ec2.cloud.redislabs.com",
        port=19726,
        password="OGCb49rRLhBb2hZ2wP6KqWHVHbcBsGP3",
        ssl=False,
        decode_responses=True
    )

@contextmanager
def distributed_lock(r, resource: str, ttl: int = 5):

    key = f"lock:{resource}"

    acquired = r.set(key, "1", nx=True, ex=ttl)

    if not acquired:
        raise RuntimeError("Recurso em uso")

    try:
        yield
    finally:
        r.delete(key)

def inicializar_saldo(valor: int = 1000):

    r = get_redis()

    r.set("conta:saldo", valor)

    print(f"Saldo inicial: R${valor}")

def transferir_com_lock(valor: int, nome: str):

    r = get_redis()

    with distributed_lock(r, "conta:saldo"):

        saldo_atual = int(r.get("conta:saldo"))

        time.sleep(0.05)

        novo_saldo = saldo_atual - valor

        r.set("conta:saldo", novo_saldo)

        print(f"[{nome}] transferiu R${valor}. Saldo atual: R${novo_saldo}")

if __name__ == "__main__":

    inicializar_saldo(1000)

    p1 = multiprocessing.Process(
        target=transferir_com_lock,
        args=(200, "Processo-A")
    )

    p2 = multiprocessing.Process(
        target=transferir_com_lock,
        args=(300, "Processo-B")
    )

    p1.start()
    p2.start()

    p1.join()
    p2.join()

    r = get_redis()

    saldo_final = int(r.get("conta:saldo"))

    print(f"\nSaldo final no Redis: R${saldo_final}")