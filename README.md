# cloud-devops-project

Projeto completo simulando ambiente corporativo usando:

- Docker
- Flask
- PostgreSQL
- NGINX
- Portainer
- Adminer
- GitHub Actions

## Arquitetura

NGINX → Flask API → PostgreSQL

## Serviços

| Serviço | Porta |
|---|---|
| API | 81 |
| Adminer | 8181 |
| Portainer | 9000 |

## Como executar

```bash
docker compose up -d --build

# Testar automação
