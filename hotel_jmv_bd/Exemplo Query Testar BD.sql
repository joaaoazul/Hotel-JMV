SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;

TRUNCATE TABLE `campanhas_marketing`;
TRUNCATE TABLE `categoria_servico`;
TRUNCATE TABLE `clientes`;
TRUNCATE TABLE `comunicacoes_clientes`;
TRUNCATE TABLE `configuracoes_sistema`;
TRUNCATE TABLE `consumos`;
TRUNCATE TABLE `contratos_corporativos`;
TRUNCATE TABLE `descontos_aplicados`;
TRUNCATE TABLE `eventos_espacos`;
TRUNCATE TABLE `eventos_hotel`;
TRUNCATE TABLE `faturas`;
TRUNCATE TABLE `fornecedores`;
TRUNCATE TABLE `funcionarios`;
TRUNCATE TABLE `historico_precos`;
TRUNCATE TABLE `incidentes`;
TRUNCATE TABLE `lista_espera`;
TRUNCATE TABLE `logs_auditoria`;
TRUNCATE TABLE `pacote_servico_itens`;
TRUNCATE TABLE `pacotes_servicos`;
TRUNCATE TABLE `pagamentos`;
TRUNCATE TABLE `preferencias_clientes`;
TRUNCATE TABLE `programa_fidelidade`;
TRUNCATE TABLE `quartos`;
TRUNCATE TABLE `reservas`;
TRUNCATE TABLE `restricoes_quartos`;
TRUNCATE TABLE `rq_ocupacao`;
TRUNCATE TABLE `servicos`;
TRUNCATE TABLE `tarifarios`;
TRUNCATE TABLE `tipo_quarto`;
TRUNCATE TABLE `turnos_funcionarios`;

INSERT INTO `configuracoes_sistema` (`chave`, `valor`, `escopo`) VALUES 
('hotel_name', 'JMV Grand Hotel', 'global'),
('checkin_time', '14:00', 'global'),
('checkout_time', '11:00', 'global');

INSERT INTO `turnos_funcionarios` (`nome_turno`, `hora_inicio`, `hora_fim`) VALUES 
('Manha (Morning)', '07:00:00', '15:00:00'),
('Tarde (Afternoon)', '15:00:00', '23:00:00'),
('Noite (Night)', '23:00:00', '07:00:00');

INSERT INTO `funcionarios` (`nome`, `email`, `cargo`, `id_turno_atual`) VALUES 
('Admin Manager', 'admin@hoteljmv.com', 'Gerente', 1),
('Sarah Reception', 'sarah@hoteljmv.com', 'Recepcionista', 1),
('Mike Night', 'mike@hoteljmv.com', 'Recepcionista', 3),
('Chef Gordon', 'chef@hoteljmv.com', 'Chef', 2);

INSERT INTO `fornecedores` (`nome`, `email`) VALUES 
('Food Supplies Co.', 'orders@foodco.com'),
('Laundry Services Inc.', 'clean@laundryinc.com'),
('Tech Support Ltd.', 'help@tech.com');

INSERT INTO `contratos_corporativos` (`id_fornecedor`, `empresa`, `inicio_vigencia`, `desconto_padrao`) VALUES 
(3, 'Google Portugal', '2024-01-01', 15.00),
(NULL, 'Microsoft', '2024-02-01', 10.00);

INSERT INTO `clientes` (`nome`, `email`, `telemovel`, `nif`, `id_contrato`) VALUES 
('John Doe', 'john.doe@email.com', '912345678', '123456789', NULL),
('Jane Smith', 'jane.smith@email.com', '987654321', '987654321', NULL),
('Corporate User', 'user@google.com', '966555444', '500500500', 1),
('Alice Wonderland', 'alice@wonder.com', '933222111', '111222333', NULL);

INSERT INTO `campanhas_marketing` (`nome`, `codigo`, `validade`, `desconto`) VALUES 
('Summer Sale', 'SUMMER2025', '2025-08-31', 20.00),
('Winter Deal', 'WINTER25', '2025-01-31', 15.00);

INSERT INTO `tipo_quarto` (`nome_tipo`, `capacidade_padrao`, `pet_friendly`) VALUES 
('Single Standard', 1, 0),
('Double Deluxe', 2, 1),
('Suite Presidential', 4, 1);

INSERT INTO `tarifarios` (`id_tipo`, `data_inicio`, `preco`) VALUES 
(1, '2024-01-01', 85.00),
(2, '2024-01-01', 140.00),
(3, '2024-01-01', 300.00);

INSERT INTO `quartos` (`numero`, `andar`, `estado`, `id_tipo`) VALUES 
('101', 1, 'ocupado', 1), 
('102', 1, 'disponivel', 1), 
('103', 1, 'manutencao', 1), 
('201', 2, 'disponivel', 2),
('202', 2, 'ocupado', 2),
('301', 3, 'limpeza', 3); 

INSERT INTO `categoria_servico` (`nome_categoria`) VALUES 
('Restaurante'), ('Bar'), ('Spa'), ('Quarto');

INSERT INTO `servicos` (`id_categoria`, `nome_servico`, `preco_servico`) VALUES 
(1, 'Breakfast Buffet', 15.00),
(1, 'Dinner Menu', 30.00),
(2, 'Cocktail', 10.00),
(3, 'Full Massage', 50.00),
(4, 'Champagne Bottle', 60.00);

INSERT INTO `reservas` (`id_cliente`, `id_quarto`, `data_entrada`, `data_saida`, `n_hospedes`, `status`, `check_in`, `check_out`) VALUES 
(1, 102, DATE_SUB(NOW(), INTERVAL 10 DAY), DATE_SUB(NOW(), INTERVAL 8 DAY), 1, 'concluida', DATE_SUB(NOW(), INTERVAL 10 DAY), DATE_SUB(NOW(), INTERVAL 8 DAY));

INSERT INTO `reservas` (`id_cliente`, `id_quarto`, `data_entrada`, `data_saida`, `n_hospedes`, `status`, `check_in`) VALUES 
(2, 101, DATE_SUB(NOW(), INTERVAL 1 DAY), DATE_ADD(NOW(), INTERVAL 2 DAY), 1, 'ativa', DATE_SUB(NOW(), INTERVAL 1 DAY));

INSERT INTO `reservas` (`id_cliente`, `id_quarto`, `data_entrada`, `data_saida`, `n_hospedes`, `status`, `check_in`) VALUES 
(3, 202, NOW(), DATE_ADD(NOW(), INTERVAL 3 DAY), 2, 'ativa', NOW());

INSERT INTO `reservas` (`id_cliente`, `id_quarto`, `data_entrada`, `data_saida`, `n_hospedes`, `status`) VALUES 
(4, 301, DATE_ADD(NOW(), INTERVAL 5 DAY), DATE_ADD(NOW(), INTERVAL 7 DAY), 2, 'pendente');

INSERT INTO `consumos` (`id_reserva`, `id_servico`, `quantidade`, `preco_uni`) VALUES 
(1, 1, 2, 15.00), 
(2, 4, 1, 50.00),
(3, 5, 1, 60.00);

INSERT INTO `faturas` (`id_cliente`, `id_reserva`, `data_emissao`, `valor_final`, `estado_pagamento`) VALUES 
(1, 1, DATE_SUB(NOW(), INTERVAL 8 DAY), 200.00, 'pago'); 

INSERT INTO `pagamentos` (`id_fatura`, `valor_pag`, `metodo`) VALUES 
(1, 200.00, 'CartaoCredito');

INSERT INTO `faturas` (`id_cliente`, `id_reserva`, `data_emissao`, `valor_final`, `estado_pagamento`) VALUES 
(2, 2, NOW(), 500.00, 'pendente');

INSERT INTO `incidentes` (`id_quarto`, `id_funcionario`, `tipo`, `status`, `id_reserva`) VALUES 
(3, 2, 'Air Conditioning Breakdown', 'aberto', NULL), 
(NULL, 2, 'Lost Key', 'resolvido', 1);

INSERT INTO `programa_fidelidade` (`id_cliente`, `nivel`, `pontos`) VALUES 
(1, 'Silver', 150),
(2, 'Gold', 500);

SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;