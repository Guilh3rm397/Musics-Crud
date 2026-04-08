🎵 API de Músicas (CRUD) com FastAPI + MongoDB

Este projeto é uma API RESTful para gerenciamento de músicas, desenvolvida com FastAPI, utilizando MongoDB como banco de dados e Docker para containerização.

🚀 Funcionalidades

A API permite realizar as seguintes operações:

✅ Criar uma nova música
📄 Listar todas as músicas
🔍 Buscar música por ID
✏️ Atualizar uma música
❌ Deletar uma música
```bash
🧱 Estrutura do Projeto
Crud Musicas/
│
├── main.py                  # Inicialização da aplicação
├── database.py              # Conexão com o MongoDB
├── Dockerfile               # Configuração do container da API
├── docker-compose.yaml      # Orquestração com MongoDB
├── requirements.txt         # Dependências do projeto
│
├── routers/
│   └── music_router.py      # Rotas da API
│
├── schemas/
│   └── music_schema.py      # Modelos (schemas)
│
├── services/
│   └── music_service.py     # Regras de negócio
│
└── repositories/
    └── music_repository.py # Acesso ao banco de dados
```
⚙️ Tecnologias Utilizadas
Python 🐍
FastAPI ⚡
MongoDB 🍃
Docker 🐳
Uvicorn
📦 Instalação e Execução
🔧 Pré-requisitos
Docker instalado
Docker Compose instalado
▶️ Rodando com Docker
docker-compose up --build

A API estará disponível em:

http://localhost:8000
▶️ Rodando manualmente (sem Docker)
Criar ambiente virtual:
python -m venv venv
Ativar o ambiente:

Windows:

venv\Scripts\activate
Instalar dependências:
pip install -r requirements.txt
Rodar a aplicação:
uvicorn main:app --reload
📌 Endpoints da API
🔹 Listar músicas
GET /musics
🔹 Criar música
POST /musics

Exemplo de JSON:

{
  "titulo": "Só os loucos sabem",
  "artista": "Chorão",
  "album": "Camisa 10",
  "ano": 2009
}
🔹 Buscar música por ID
GET /musics/{music_id}
🔹 Atualizar música
PUT /musics/{music_id}
🔹 Deletar música
DELETE /musics/{music_id}
📚 Documentação automática

Acesse a documentação interativa do FastAPI:

Swagger UI:
http://localhost:8000/docs
Redoc:
http://localhost:8000/redoc
🧠 Arquitetura

O projeto segue uma separação em camadas:

Router → Define os endpoints
Service → Contém as regras de negócio
Repository → Acesso ao banco de dados
Schema → Estrutura dos dados
💡 Observações
O banco MongoDB é iniciado automaticamente via Docker
IDs das músicas são gerados automaticamente
Estrutura pensada para fácil manutenção e escalabilidade

👨‍💻 Autor
Guilherme Ramos Rangel
Projeto desenvolvido para fins acadêmicos 🚀
Curso: Engenharia de Software
