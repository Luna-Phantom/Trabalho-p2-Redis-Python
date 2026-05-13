import os
import time
from fastapi import FastAPI, Request, Response, HTTPException
import redis

app = FastAPI(title="Redis Python App")

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
r = redis.Redis(host=REDIS_HOST, port=6379, decode_responses=True)

@app.middleware("http")
async def rate_limit_middleware(request: Request, call_next):
    # Ignora documentação automática para não bloquear a UI do Swagger
    if request.url.path in ["/docs", "/openapi.json"]:
        return await call_next(request)

    client_ip = request.client.host
    key = f"rate_limit:{client_ip}"
    
    requests = r.incr(key)
    
    if requests == 1:
        r.expire(key, 60)
        
    if requests > 5:
        return Response(content="Rate Limit Excedido (Máx 5 requests/minuto)", status_code=429)
        
    response = await call_next(request)
    return response

@app.get("/data")
def get_data(response: Response):
    cache_key = "heavy_query_result"
    cached_data = r.get(cache_key)
    
    if cached_data:
        response.headers["X-Cache"] = "HIT"
        return {"data": cached_data, "source": "cache"}
    
    time.sleep(2)
    data = "Dados processados com sucesso!"
    
    r.setex(cache_key, 30, data)
    
    response.headers["X-Cache"] = "MISS"
    return {"data": data, "source": "processamento"}

@app.post("/jobs")
def create_job(job_name: str):
    # Empurra o job para o início da fila
    r.lpush("job_queue", job_name)
    return {"message": f"Job '{job_name}' enfileirado com sucesso!"}