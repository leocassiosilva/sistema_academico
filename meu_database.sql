
/* Script para criar o banco de dados do sistema acadêmico */
CREATE DATABASE sistema_academico;

/*Sql para criar a tabela de alunos */

CREATE TABLE "Aluno" (
    "id" BIGSERIAL PRIMARY KEY,
    "nome" VARCHAR(250) NOT NULL,
    "email" VARCHAR(254) NOT NULL UNIQUE,
    "cpf" VARCHAR(14) NOT NULL UNIQUE,
    "data_ingresso" DATE NOT NULL
);


SELECT 
    a.id AS aluno_id,
    a.nome,
    COALESCE(SUM(c.valor_inscricao), 0) AS total_devido
FROM academico_aluno a
LEFT JOIN academico_matricula m 
    ON m.aluno_id = a.id 
       AND m.status_pagamento = 'pendente'
LEFT JOIN academico_curso c 
    ON c.id = m.curso_id
WHERE a.id = 1 /* Exemplo de filtro por aluno específico */
GROUP BY a.id, a.nome;


SELECT 
    a.id AS aluno_id,
    a.nome,
    COALESCE(SUM(c.valor_inscricao), 0) AS total_devido
FROM academico_aluno a
LEFT JOIN academico_matricula m 
    ON m.aluno_id = a.id 
       AND m.status_pagamento = 'pago'
LEFT JOIN academico_curso c 
    ON c.id = m.curso_id
WHERE a.id = 1 /* Exemplo de filtro por aluno específico */
GROUP BY a.id, a.nome;
