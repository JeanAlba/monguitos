Hub de Vagas de Tecnologia (Job Board)
Simula um problema real de mercado, excelente para demonstrar visão de negócios aos recrutadores.

Estrutura JSON:

titulo: string (ex: "Desenvolvedor Backend")

salario_mensal: float (ex: 8500.00)

experiencia_anos: integer (ex: 3)

remoto: boolean (ex: true)

nivel: string (ex: "Pleno")

As 5 Buscas Avançadas:

Comparação 1: Vagas pagando acima de R$ 5000 ($gt).

Comparação 2: Vagas exigindo no máximo 2 anos de experiência ($lte).

Lógica 1: Vagas nível "Júnior" OU "Estágio" ($or).

Lógica 2: Vagas remotas E nível "Sênior" ($and).

Combo Chefão: Vagas remotas ($and) que paguem acima de R$ 10000 ($gt) OU exijam menos de 4 anos de experiência ($lt).

**Estrutura do Documento (Vaga)**

| Campo | Tipo | Exemplo | Descrição |
| --- | --- | --- | --- |
| `titulo` | String | "Engenheiro Backend" | Nome da posição |
| `empresa` | String | "TechCorp" | Nome da contratante |
| `salario` | Float | 12500.50 | Remuneração mensal |
| `candidatos` | Integer | 14 | Número de pessoas que já aplicaram |
| `remoto` | Boolean | true | Indica se é 100% home office |
| `senioridade` | String | "Pleno" | Nível exigido (Júnior, Pleno, Sênior) |

```json
{
  "titulo": "Engenheiro Backend",
  "empresa": "TechCorp",
  "salario": 12500.50,
  "candidatos": 14,
  "remoto": true,
  "senioridade": "Pleno"
}

```

**As 5 Buscas Avançadas (Filtros da Plataforma)**

* **Comparação 1: Vagas Premium (`$gte`)**
Filtra oportunidades com salário maior ou igual a R$ 10.000.
*PyMongo:* `{"salario": {"$gte": 10000.0}}`
*Rota:* `/vagas/busca/premium`
* **Comparação 2: Baixa Concorrência (`$lte`)**
Filtra vagas que receberam 5 ou menos candidaturas, ideais para aplicar rápido.
*PyMongo:* `{"candidatos": {"$lte": 5}}`
*Rota:* `/vagas/busca/baixa-concorrencia`
* **Lógica 1: Porta de Entrada (`$or`)**
Busca vagas focadas em quem está começando.
*PyMongo:* `{"$or": [{"senioridade": "Junior"}, {"senioridade": "Estagio"}]}`
*Rota:* `/vagas/busca/iniciantes`
* **Lógica 2: O Sonho Dev (`$and`)**
Busca estritamente vagas que sejam 100% home office e nível Sênior.
*PyMongo:* `{"$and": [{"remoto": true}, {"senioridade": "Senior"}]}`
*Rota:* `/vagas/busca/remoto-senior`
* **Combo Chefão: Filtro de Ouro (`$and` + `$or` + `$gt` + `$lte`)**
O usuário busca vagas que sejam obrigatoriamente remotas (`$and`), e que tenham um salário acima de R$ 8.000 (`$gt`) OU uma concorrência muito baixa, de no máximo 2 candidatos (`$lte`).
*PyMongo:*
```python
{
  "$and": [
    {"remoto": true},
    {"$or": [
      {"salario": {"$gt": 8000.0}},
      {"candidatos": {"$lte": 2}}
    ]}
  ]
}
