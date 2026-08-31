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

//--

A sua proposta cobre muito bem a parte de queries NoSQL (MongoDB/PyMongo), mas não atende aos requisitos estruturais da entrega.
O seu JSON atual possui apenas 1 entidade plana (Vaga), enquanto a requisição exige ao mínimo 3 classes no diagrama UML com relações de Associação e Agregação, além de mapear essas 3 classes dentro do JSON.
O que falta implementar
 * Definir 3 classes interdependentes: Em vez de manter empresa e candidatos como strings ou inteiros planos, transforme-os em classes próprias: Empresa, Vaga e Candidato (ou Candidatura).
 * Relacionamento de Agregação (losango vazado no UML): A Empresa agrega várias Vagas (1 para 0..*). Se a vaga for excluída, a empresa continua existindo.
 * Relacionamento de Associação (linha simples com seta): A Vaga associa-se a múltiplos Candidatos (0..* para 0..* ou 1 para 0..*).
 * Atualizar a estrutura JSON: Aninhar os objetos ou listas para refletir as 3 entidades modeladas.
 * Diagrama UML gráfico: Desenhar o modelo no Astah UML Academic (ou ferramenta similar).
1. Proposta das 3 Classes para o UML
| Classe | Atributos Principais | Relação |
|---|---|---|
| Empresa | cnpj: String, nome: String, setor: String | Agrega Vaga (1 Empresa tem 0..* Vagas) |
| Vaga | titulo: String, salario: Float, remoto: Boolean, senioridade: String | Pertence a Empresa e Associa-se a Candidato |
| Candidato | nome: String, email: String, anos_experiencia: Integer | Associado a Vaga (1 Vaga recebe 0..* Candidatos) |
2. Novo Mapeamento JSON (Documento Aninhado)
{
  "titulo": "Engenheiro Backend",
  "salario": 12500.50,
  "remoto": true,
  "senioridade": "Pleno",
  "empresa": {
    "cnpj": "12.345.678/0001-90",
    "nome": "TechCorp",
    "setor": "Tecnologia"
  },
  "candidatos": [
    {
      "nome": "Ana Silva",
      "email": "ana.silva@email.com",
      "anos_experiencia": 4
    },
    {
      "nome": "Carlos Souza",
      "email": "carlos.dev@email.com",
      "anos_experiencia": 3
    }
  ]
}

3. Ajuste nas Consultas MongoDB (Compatibilidade)
Como os campos agora estão aninhados:
 * Para filtrar pela quantidade de candidatos (ex: $lte 2), utilize o operador $size no PyMongo:
   {"candidatos": {"$size": 2}} ou filtre pelo tamanho do array na agregação.
 * Para filtrar por atributos da empresa (ex: setor):
   {"empresa.setor": "Tecnologia"}.

