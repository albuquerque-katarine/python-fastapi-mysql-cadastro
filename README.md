# API de Cadastro – FastAPI e MySQL

![API de Cadastro – FastAPI e MySQL](./assets/banner.png)

API REST desenvolvida em Python utilizando FastAPI e MySQL para gerenciamento de pessoas, permitindo cadastrar, consultar, editar e excluir registros.

O projeto utiliza apenas duas colunas no banco de dados: **nome** e **email**.

## Tecnologias utilizadas

- Python
- FastAPI
- MySQL
- MySQL Connector
- Pydantic
- Python Dotenv
- Uvicorn

## Funcionalidades

- **Criação automática do banco de dados:** verifica e cria o banco `cadastro` caso não exista.
- **Criação automática da tabela:** cria a tabela `pessoas` durante a inicialização da API.
- **Cadastrar pessoas:** registra nome e e-mail.
- **Listar pessoas:** consulta todos os cadastros armazenados.
- **Buscar pessoa por e-mail:** localiza um cadastro específico utilizando o e-mail.
- **Editar pessoas:** atualiza o nome e o e-mail de um cadastro existente.
- **Excluir pessoas:** remove um cadastro utilizando o e-mail.
- **Validação de dados:** utiliza Pydantic para validar as informações recebidas.
- **Tratamento de erros:** retorna respostas adequadas para situações como cadastro inexistente e e-mail duplicado.

## Estrutura do banco de dados

**Banco de dados:** `cadastro`

**Tabela:** `pessoas`

| Campo | Tipo | Descrição |
|---|---|---|
| nome | VARCHAR(100) | Nome da pessoa |
| email | VARCHAR(150) | E-mail da pessoa (chave primária) |

## Estrutura do projeto

```text
api_cadastro/
│
├── assets/
│   └── banner.png
│
├── main.py
├── database.py
├── .env
└── requirements.txt
```

## Configuração do ambiente

### 1. Criar ambiente virtual

```bash
python -m venv .venv
```

### 2. Ativar ambiente virtual

Windows:

```bash
.venv\Scripts\activate
```

### 3. Instalar dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar o arquivo .env

Configure os dados de conexão com o MySQL:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=sua_senha
DB_NAME=cadastro
```

Substitua `sua_senha` pela senha configurada no MySQL.

### 5. Executar a API

```bash
uvicorn main:app --reload
```

O banco de dados e a tabela serão criados automaticamente durante a inicialização da API, desde que o usuário MySQL tenha as permissões necessárias.

## Endpoints da API

| Método | Endpoint | Funcionalidade |
|---|---|---|
| GET | `/` | Verificar funcionamento da API |
| POST | `/pessoas` | Cadastrar pessoa |
| GET | `/pessoas` | Listar todas as pessoas |
| GET | `/pessoas/{email}` | Buscar pessoa por e-mail |
| PUT | `/pessoas/{email}` | Editar pessoa pelo e-mail |
| DELETE | `/pessoas/{email}` | Excluir pessoa pelo e-mail |

## Exemplos de utilização

### GET – Verificar funcionamento da API

**Endpoint:**

```text
GET /
```

**Resposta:**

```json
{
  "mensagem": "API Funcionando!"
}
```

### POST – Cadastrar pessoa

Permite cadastrar uma nova pessoa informando nome e e-mail.

**Endpoint:**

```text
POST /pessoas
```

**Body:**

```json
{
  "nome": "Maria Silva",
  "email": "maria@email.com"
}
```

**Resposta:**

```json
{
  "mensagem": "Cadastro realizado com sucesso!"
}
```

### GET – Listar todas as pessoas

Permite consultar todos os cadastros armazenados no banco de dados.

**Endpoint:**

```text
GET /pessoas
```

**Resposta:**

```json
[
  {
    "nome": "Maria Silva",
    "email": "maria@email.com"
  },
  {
    "nome": "João Souza",
    "email": "joao@email.com"
  }
]
```

### GET – Buscar pessoa por e-mail

Permite consultar uma pessoa específica utilizando seu e-mail como identificador.

**Endpoint:**

```text
GET /pessoas/{email}
```

**Exemplo:**

```text
GET /pessoas/maria@email.com
```

**Resposta:**

```json
{
  "nome": "Maria Silva",
  "email": "maria@email.com"
}
```

Caso o cadastro não seja encontrado, a API retorna HTTP 404 (Pessoa não encontrada).

### PUT – Editar pessoa

Permite atualizar o nome e o e-mail de uma pessoa cadastrada.

**Endpoint:**

```text
PUT /pessoas/{email}
```

O e-mail informado na URL identifica o cadastro original.

**Exemplo:**

```text
PUT /pessoas/maria@email.com
```

**Body:**

```json
{
  "nome": "Maria Souza",
  "email": "maria.souza@email.com"
}
```

**Resposta:**

```json
{
  "mensagem": "Edição realizada com sucesso!"
}
```

### DELETE – Excluir pessoa

Permite excluir um cadastro utilizando o e-mail como identificador.

**Endpoint:**

```text
DELETE /pessoas/{email}
```

**Exemplo:**

```text
DELETE /pessoas/maria@email.com
```

**Resposta:**

```json
{
  "mensagem": "Exclusão realizada com sucesso!"
}
```

## Documentação Swagger

O FastAPI disponibiliza documentação interativa para visualizar e testar todos os endpoints.

Com a API em execução, acesse:

**Swagger UI:**

```text
http://127.0.0.1:8000/docs
```

**ReDoc:**

```text
http://127.0.0.1:8000/redoc
```

Pelo Swagger é possível executar as operações de cadastro, consulta, edição e exclusão diretamente pelo navegador.

## Tratamento de erros

A API utiliza respostas HTTP para indicar o resultado das operações.

| Código HTTP | Descrição |
|---|---|
| 200 | Requisição realizada com sucesso |
| 201 | Cadastro realizado com sucesso, quando configurado |
| 404 | Pessoa não encontrada |
| 409 | E-mail já cadastrado, quando tratado pela API |
| 422 | Dados enviados inválidos |
| 500 | Erro interno ou de conexão com o banco |

## Segurança

- As credenciais de conexão com o MySQL ficam armazenadas no arquivo `.env`.
- O arquivo `.env` não deve ser publicado no GitHub.
- As consultas ao banco utilizam parâmetros para evitar a concatenação direta de valores SQL.

Adicione o seguinte conteúdo ao `.gitignore`:

```text
.venv/
__pycache__/
.env
```

## Objetivo do projeto

Desenvolver uma API REST utilizando Python, FastAPI e MySQL, aplicando conceitos de desenvolvimento backend, operações CRUD, conexão com banco de dados, validação de informações e documentação interativa.

## Autor

Desenvolvido para fins de estudo e prática em desenvolvimento de APIs com Python.

## Contatos

E-mail: [kba.2879@gmail.com](mailto:kba.2879@gmail.com)

Linkedin: [/katarine-albuquerque](https://www.linkedin.com/in/katarine-albuquerque/)
