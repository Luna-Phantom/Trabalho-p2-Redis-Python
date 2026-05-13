import os
import time
import redis

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
r = redis.Redis(host=REDIS_HOST, port=6379, decode_responses=True)

print("🚀 Worker iniciado! Aguardando jobs na fila 'job_queue'...")

while True:
    try:
        # BRPOP bloqueia a execução até que um item seja adicionado à fila.
        # Retorna uma tupla: (nome_da_fila, valor)
        # timeout=0 significa que ele vai esperar infinitamente
        result = r.brpop("job_queue", timeout=0)
        
        if result:
            queue_name, job_data = result
            print(f"⚙️ Processando job recebido: {job_data}")
            
            # Simula o tempo de processamento em background
            time.sleep(3)
            
            print(f"✅ Job '{job_data}' concluído com sucesso!")
            
    except Exception as e:
        print(f"❌ Erro no worker: {e}")
        time.sleep(5) # Aguarda antes de tentar reconectar