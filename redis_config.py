import redis

def get_redis():
    return redis.Redis(
        host="redis-19726.crce278.sa-east-1-2.ec2.cloud.redislabs.com",
        port=19726,
        password="OGCb49rRLhBb2hZ2wP6KqWHVHbcBsGP3",
        ssl=False,
        decode_responses=True
    )