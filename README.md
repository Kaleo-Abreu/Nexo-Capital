# Nexo Capital

Sistema web de gestão patrimonial privada. Permite cadastrar investidores, autenticar com sessão, registrar operações de compra e venda e consultar o histórico com totais calculados automaticamente.

## Funcionalidades

- Cadastro de investidor com validação de username, e-mail e senha.
- Login e logout com sessão protegida.
- Senhas armazenadas com hash (Werkzeug).
- Cadastro de operações com ativo, tipo, data, quantidade e valor unitário.
- Cálculo automático de valor bruto, taxas (0,03%) e valor líquido.
- Listagem, detalhes, edição e exclusão de operações.
- Resumo com quantidade, volume bruto, taxas e resultado líquido.
- Pesquisa por ID, por código de ativo ou por intervalo de datas.
- Resultados sempre em tabela, com mensagens específicas quando nada é encontrado.
- Interface responsiva com sidebar off-canvas e tabelas adaptadas para celular.

## Tecnologias

- **Python** 3.10+
- **Flask** 3.1
- **SQLite**
- **Jinja2**
- **HTML, CSS e JavaScript** puro
- **python-dotenv** para variáveis de ambiente

## Estrutura do projeto

```
Nexo Capital/
├── main.py                 # criação do app e registro das rotas
├── requirements.txt        # dependências
├── .env.example            # modelo das variáveis de ambiente
├── .gitignore
├── controller/             # regras de fluxo (login, operações, home)
├── dao/                    # acesso ao banco (SQL)
├── database/
│   ├── sqlitedb.py         # conexão e execução de SQL
│   └── scripts/
│       └── criar_tabela.sql
├── models/                 # validação e regras de negócio
├── routes/                 # registro das rotas Flask
├── static/
│   ├── css/
│   └── js/
├── templates/
│   ├── operacoes/          # telas do painel de operações
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   └── cadastro.html
└── utils/                  # validações auxiliares
```

## Como rodar

### Pré-requisitos

- Python 3.10 ou superior
- pip

### 1. Clonar o repositório

```bash
git clone <url-do-repositorio>
cd "Nexo Capital"
```

### 2. Criar e ativar o ambiente virtual

**Windows (PowerShell):**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Se o PowerShell bloquear a ativação, execute antes:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

**Windows (Prompt de Comando):**

```cmd
python -m venv venv
venv\Scripts\activate
```

**Linux / macOS:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Instalar as dependências

```bash
pip install -r requirements.txt
```

### 4. Configurar o `.env`

Copie o modelo e ajuste os valores:

```bash
# Windows
copy .env.example .env

# Linux / macOS
cp .env.example .env
```

Gere uma chave segura para o `SECRET_KEY`:

```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

Conteúdo esperado do `.env`:

```env
SECRET_KEY=sua-chave-gerada-aqui
FLASK_DEBUG=True
```

O arquivo `.env` é ignorado pelo Git e não deve ser enviado ao repositório.

### 5. Executar

```bash
python main.py
```

Acesse: **http://127.0.0.1:5000**

Na primeira execução, o banco `forum.db` é criado automaticamente na raiz do projeto com as tabelas necessárias.

## Variáveis de ambiente

| Variável | Obrigatória | Descrição |
|---|---|---|
| `SECRET_KEY` | Sim (em produção) | Chave usada para assinar a sessão e os flashes do Flask. |
| `FLASK_DEBUG` | Não | `True` ativa o modo de desenvolvimento. Use `False` em produção. |

## Rotas

| Método | Rota | Descrição |
|---|---|---|
| GET | `/` | Página inicial pública. |
| GET/POST | `/cadastro` | Cadastro de investidor. |
| GET/POST | `/login` | Login do investidor. |
| GET | `/logout` | Encerra a sessão. |
| GET | `/home_operacao` | Central de operações. |
| GET | `/operacoes` | Lista todas as operações do investidor. |
| GET/POST | `/operacoes/cadastrar` | Cadastro de operação. |
| GET | `/operacoes/detalhes/<id>` | Detalhes de uma operação. |
| GET/POST | `/operacoes/editar/<id>` | Edição de uma operação. |
| POST | `/operacoes/excluir/<id>` | Exclusão de uma operação. |
| GET | `/operacoes/pesquisar` | Formulário de pesquisa. |
| GET | `/operacoes/resultado` | Resultado da pesquisa. |

### Exemplos de pesquisa

```
/operacoes/resultado?tipo_pesquisa=id&id_operacao=1
/operacoes/resultado?tipo_pesquisa=ativo&ativo=PETR4
/operacoes/resultado?tipo_pesquisa=periodo&data_inicio=2026-01-01&data_fim=2026-12-31
```

## Banco de dados

- Banco: SQLite, arquivo `forum.db` na raiz.
- O schema fica em `database/scripts/criar_tabela.sql` e é executado na inicialização.
- Tabelas:
  - `investidor` — id, username, email, senha.
  - `operacao` — id, investidor_id, data, ativo, quantidade, valor_unitario, tipo_operacao, valor_bruto, taxas, valor_liquido.
- Toda consulta de operações filtra por `investidor_id`, garantindo que cada investidor veja apenas os próprios registros.

## Regras de validação

- **Username:** 3 a 30 caracteres, sem espaços, único.
- **E-mail:** formato válido e único.
- **Senha:** mínimo de 8 caracteres; armazenada como hash.
- **Ativo:** quatro letras maiúsculas seguidas de um ou dois números (ex.: `PETR4`, `HGLG11`).
- **Data:** formato ISO e não pode estar no futuro.
- **Quantidade:** inteiro positivo.
- **Valor unitário:** número positivo com até duas casas decimais.
- **Tipo de operação:** compra ou venda.

## Segurança

- Nunca envie `.env`, `forum.db` ou `venv/` para o GitHub — todos já estão no `.gitignore`.
- Troque o `SECRET_KEY` antes de publicar.
- Em produção, use `FLASK_DEBUG=False`.
- O modo debug do Flask não deve ser usado em ambiente público.

## Observações

- O projeto está em desenvolvimento; o banco é local e não há migrações automáticas de schema.
- Para recriar o banco do zero, pare o servidor e apague `forum.db`; ele será criado novamente na próxima execução.
