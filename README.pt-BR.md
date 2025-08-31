[English Version](README.md)

# API de Próximos Jogos

Uma API em FastAPI que realiza web scraping para buscar informações sobre os próximos jogos de um time e as expõe através de endpoints, utilizando um cache interno.

## Pré-requisitos

Antes de começar, garanta que você tenha os seguintes softwares instalados em sua máquina:

- [Docker](https://docs.docker.com/get-docker/)
- [Docker Compose](https://docs.docker.com/compose/install/) (geralmente incluído com o Docker Desktop)

## Como Executar a Aplicação

Este projeto é totalmente containerizado, e o `docker-compose` gerencia todo o ambiente de execução.

1.  **Clone o repositório:**
    ```sh
    git clone https://github.com/Filipelion/api-cade-meu-time.git
    cd api-cade-meu-time
    ```

2.  **Inicie a Aplicação:**
    Execute o seguinte comando na raiz do projeto. Ele irá construir a imagem Docker (se for a primeira vez ou se houver alterações no `Dockerfile`) e iniciar o container em background.

    ```sh
    sudo docker compose up --build -d
    ```

    Após a execução, a API estará disponível em `http://localhost:8008`.

## Utilizando a API

A API possui os seguintes endpoints principais:

### Documentação Interativa

- **URL:** `http://localhost:8008/docs`
- **Descrição:** A melhor forma de explorar e testar a API é através da documentação interativa (Swagger UI) gerada automaticamente pelo FastAPI.

### Endpoints Principais

- **`GET /upcoming-games/update`**
  - **Descrição:** Força a execução do script de web scraping, atualiza o cache interno com os dados mais recentes e retorna os dados coletados. É recomendado chamar este endpoint primeiro.

- **`GET /upcoming-games`**
  - **Descrição:** Retorna os dados dos próximos jogos que estão atualmente armazenados no cache. Se o cache estiver vazio, retornará um erro solicitando a chamada ao endpoint de atualização.

## Desenvolvimento

O ambiente está configurado com **live reload**. Qualquer alteração nos arquivos Python dentro do diretório `app/` fará com que o servidor `uvicorn` reinicie automaticamente, aplicando suas mudanças sem a necessidade de reconstruir a imagem ou reiniciar o container.

## Parando a Aplicação

Para parar todos os containers e remover as redes criadas pelo compose, execute:

```sh
sudo docker compose down
```
