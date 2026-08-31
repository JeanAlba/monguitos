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