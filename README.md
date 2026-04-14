# Backend API Projects (C# e Python)

Conjunto de APIs REST desenvolvidas para gerenciamento de produtos, utilizando diferentes stacks backend para demonstrar domínio em múltiplas tecnologias.

## Tecnologias

### C# API

* C#
* ASP.NET Core Web API
* Entity Framework Core
* Swagger

### Python API

* Python 3
* FastAPI
* SQLAlchemy
* SQLite
* Uvicorn

## Arquitetura

Ambos os projetos seguem uma estrutura organizada em camadas, separando responsabilidades entre:

* Controllers / Routes
* Services (regras de negócio)
* Camada de acesso a dados

## Funcionalidades

* Cadastro de produtos
* Listagem de produtos
* Consulta por ID
* Atualização de dados
* Remoção de produtos

## Documentação

As APIs possuem documentação interativa via Swagger/OpenAPI.

## Como executar

### C# API

```bash
dotnet restore
dotnet run
```

### Python API

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

## Objetivo técnico

Demonstrar habilidades no desenvolvimento de APIs REST, organização de código backend, integração com banco de dados e utilização de diferentes stacks de desenvolvimento.
