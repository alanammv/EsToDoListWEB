INSERT INTO tarefa (nomeTarefa, descricao, categoria, dataPrazo, prioridade, status)
VALUES
('Trabalho de História',
'Capítulo 4 e resumo de 2 páginas',
'Escola', '2026-12-10', 'ALTA', 'Pendente'),
('Trabalho de português', 'Verbos no passado','Escola','2026-11-26','MEDIA','Pendente'),
('Lista de Matemática', 'Exercícios da página 142', 'Escola', '2026-11-28', 'ALTA', 'Pendente'),
('Leitura de Biologia', 'Artigo sobre ecossistemas', 'Escola', '2026-11-30', 'BAIXA', 'Pendente');
 
SELECT * FROM tarefa;