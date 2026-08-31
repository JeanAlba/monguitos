# 🛒 Monguitos API - FastAPI & MongoDB (PyMongo)

API RESTful completa desenvolvida com **FastAPI** e **MongoDB** (via **PyMongo**), contendo operações de CRUD tradicional e rotas de busca especializada utilizando operadores nativos do MongoDB (`$gt`, `$gte`, `$lt`, `$lte`, `$and`, `$or`).

---

## 📋 1. Estrutura dos Dados (JSON)

A coleção manipulada no banco de dados é a `produtos`.

### 📄 Exemplo de Payload JSON
```json
{
  "codigo": 101,
  "nome": "Teclado Mecânico RGB",
  "categoria": "Periféricos",
  "preco": 299.90,
  "quantidade": 15,
  "disponivel": true
}
```

### 🏷️ Tipagem e Descrição dos Campos

| Campo | Tipo | Obrigatório | Descrição |
| :--- | :--- | :---: | :--- |
| `codigo` | `integer` | Sim | Identificador numérico único do produto |
| `nome` | `string` | Sim | Nome / descrição do produto |
| `categoria` | `string` | Sim | Categoria à qual o produto pertence |
| `preco` | `float` | Sim | Preço unitário do produto (deve ser > 0) |
| `quantidade`| `integer` | Sim | Quantidade em estoque (deve ser >= 0) |
| `disponivel`| `boolean` | Sim | Indica se o produto está ativo para venda (default: `true`) |

---

## 🚀 2. O CRUD Tradicional

| Operação | Método | Rota | Status Sucesso | Status Erro | Descrição |
| :--- | :---: | :--- | :---: | :---: | :--- |
| **Criar** | `POST` | `/produtos` | `201 Created` | `400 Bad Request` | Insere um novo produto no banco de dados. Valida se o código já existe. |
| **Listar Todos** | `GET` | `/produtos` | `200 OK` | - | Retorna todos os produtos cadastrados. |
| **Consultar por Código** | `GET` | `/produtos/{codigo}` | `200 OK` | `404 Not Found` | Retorna os detalhes de um produto específico. |
| **Atualizar** | `PUT` | `/produtos/{codigo}` | `200 OK` | `404 Not Found` | Atualiza os campos fornecidos de um produto existente. |
| **Deletar** | `DELETE` | `/produtos/{codigo}` | `204 No Content` | `404 Not Found` | Remove o produto especificado do banco. |

---

## 🔍 3. As Buscas Avançadas (Operadores MongoDB)

Foram implementadas 5 rotas de consultas especializadas demonstrando o uso dos operadores nativos do MongoDB:

### 🔹 3.1. Comparação 1: Operador de Magnitude `$gte` (Maior ou Igual)
* **Rota:** `GET /produtos/busca/comparacao/preco-minimo?min_preco=150.00`
* **Operador Utilizado:** `$gte`
* **Consulta MongoDB:**
  ```python
  {"preco": {"$gte": min_preco}}
  ```
* **Descrição:** Filtra todos os produtos cujo preço seja maior ou igual ao valor especificado.

---

### 🔹 3.2. Comparação 2: Operador de Magnitude `$lte` (Menor ou Igual)
* **Rota:** `GET /produtos/busca/comparacao/estoque-maximo?max_quantidade=10`
* **Operador Utilizado:** `$lte`
* **Consulta MongoDB:**
  ```python
  {"quantidade": {"$lte": max_quantidade}}
  ```
* **Descrição:** Filtra produtos com estoque crítico (menor ou igual à quantidade informada).

---

### 🔹 3.3. Lógica 1: Operador Lógico `$or` (Disjunção)
* **Rota:** `GET /produtos/busca/logica/categoria-ou-status?categoria=Periféricos&disponivel=true`
* **Operador Utilizado:** `$or`
* **Consulta MongoDB:**
  ```python
  {
    "$or": [
      {"categoria": categoria},
      {"disponivel": disponivel}
    ]
  }
  ```
* **Descrição:** Retorna produtos que pertençam à categoria informada **OU** que possuam a disponibilidade selecionada.

---

### 🔹 3.4. Lógica 2: Operador Lógico `$and` (Conjunção)
* **Rota:** `GET /produtos/busca/logica/categoria-e-status?categoria=Periféricos&disponivel=true`
* **Operador Utilizado:** `$and`
* **Consulta MongoDB:**
  ```python
  {
    "$and": [
      {"categoria": categoria},
      {"disponivel": disponivel}
    ]
  }
  ```
* **Descrição:** Retorna apenas produtos que pertençam à categoria informada **E** que estejam simultaneamente com a disponibilidade indicada.

---

### 👑 3.5. Rota Combo: Operadores Lógicos e de Comparação (`$and` + `$or` + `$lte` + `$gte`)
* **Rota:** `GET /produtos/busca/combo/promocao-ou-estoque?categoria=Periféricos&max_preco=100.0&min_estoque=50`
* **Operadores Utilizados:** `$and`, `$or`, `$lte`, `$gte`
* **Consulta MongoDB:**
  ```python
  {
    "$and": [
      {"categoria": categoria},
      {
        "$or": [
          {"preco": {"$lte": max_preco}},
          {"quantidade": {"$gte": min_estoque}}
        ]
      }
    ]
  }
  ```
* **Descrição:** Busca produtos de uma determinada categoria (`$and`) que atendam a pelo menos uma das seguintes oportunidades (`$or`):
  1. Estão em faixa de preço promocional (`$lte max_preco`);
  2. Possuem alto volume em estoque (`$gte min_estoque`).

---

## ⚙️ 4. Como Executar e Testar o Projeto

### 📦 Pré-requisitos
* Python 3.10+ instalado.

### 📥 1. Instalar as Dependências
No diretório raiz do projeto, instale as dependências:
```bash
pip install -r requirements.txt
```

### 🔐 2. Configurar as Variáveis de Ambiente
Copie o arquivo de exemplo `.env.example` para `.env` e ajuste as credenciais se necessário:
```bash
cp .env.example .env
```

### ▶️ 3. Executar a Aplicação
Inicie o servidor localmente:
```bash
uvicorn main:app --reload
```
Ou simplesmente:
```bash
python main.py
```

### 📚 3. Acessar a Documentação Interativa (Swagger UI)
Com a aplicação em execução, acesse pelo navegador:
* **Swagger UI:** [http://localhost:8000/docs](http://localhost:8000/docs)
* **Redoc:** [http://localhost:8000/redoc](http://localhost:8000/redoc)

Pela interface do Swagger é possível testar interativamente todos os endpoints de CRUD e as consultas avançadas.
