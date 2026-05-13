# Trabalho P2 - Redis + Python

Trabalho para demonstrar a integração do Redis com Python, atuando como sistema de cache, fila de tarefas (produtor/consumidor) e limitador de requisições.

**Aluno:** Rafael Luna Rodrigues

## 🚀 Tecnologias Utilizadas
* Python (FastAPI)
* Redis
* Docker & Docker Compose

## ⚙️ Como executar

1. Certifique-se de ter o Docker e o Docker Compose instalados na sua máquina.
2. Abra o terminal na raiz do projeto e execute o comando abaixo:
   ```bash
   docker-compose up --build
   ```
## 🧪 Como testar

* **Cache e Rate Limit:** Acesse `http://localhost:8000/data` no navegador. A primeira requisição será mais lenta (MISS), as seguintes serão instantâneas (HIT). Se atualizar mais de 5 vezes em um minuto, o Rate Limit bloqueará o acesso.
* **Fila de Background (Worker):** Acesse o Swagger em `http://localhost:8000/docs`, utilize o endpoint POST /jobs para enviar uma tarefa e observe o terminal para ver o Worker processando o pedido.
