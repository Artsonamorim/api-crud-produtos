# 🛒 API CRUD de Produtos

REST API para gerenciamento de produtos, construída com Python, Flask e MySQL.

## 🚀 Como rodar

1. Clone o repositório
https://github.com/Artsonamorim/api-crud-produtos.git

2. Instale as dependências
pip install -r requirements.txt

3. Configure o ambiente
cp .env.example .env

Edite o `.env` com suas credenciais do banco.

4. Rode a aplicação

## 📌 Endpoints

| Método | Rota | Descrição |
|--------|------|-----------|
| GET | /health | Health check |
| GET | /produtos | Lista todos os produtos |
| GET | /produtos/:id | Busca produto por ID |
| POST | /produtos | Cria novo produto |
| PUT | /produtos/:id | Atualiza produto |
| DELETE | /produtos/:id | Remove produto |

## 🛠 Tecnologias

- Python 3.14
- Flask 3.0
- MySQL 8
- mysql-connector-python
- python-dotenv

## 👤 Autor

Arteson Amorim — [github.com/Artsonamorim](https://github.com/Artsonamorim)

