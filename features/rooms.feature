@US1
Feature: Ver as salas livres
  Como organizador de reuniões
  Quero ver a disponibilidade das salas
  Para poder reservar uma sala adequada

  Scenario: Há uma sala com capacidade suficiente
    Given a sala "Lisboa" tem 10 lugares e está livre às 10:00
    When procuro sala para 8 pessoas às 10:00
    Then a sala "Lisboa" aparece disponível

  Scenario: Todas as salas adequadas estão reservadas
    Given a sala "Lisboa" tem 10 lugares e está reservada às 10:00 pela equipa "Marketing"
    And a sala "Porto" tem 4 lugares e está livre às 10:00
    When procuro sala para 8 pessoas às 10:00
    Then não aparece nenhuma sala disponível
    And vejo a reserva da equipa "Marketing" na sala "Lisboa"

  Scenario: A sala é demasiado pequena
    Given a sala "Porto" tem 4 lugares e está livre às 10:00
    When procuro sala para 8 pessoas às 10:00
    Then a sala "Porto" não aparece disponível
