@US1
Feature: Ver as salas livres
  Como organizador de reuniões
  Quero ver a disponibilidade das salas
  Para poder reservar uma sala adequada

  Scenario: Há uma sala com capacidade suficiente
    Given a sala "Lisboa" tem 10 lugares e está livre às 10:00
    When procuro sala para 8 pessoas às 10:00
    Then a sala "Lisboa" aparece disponível
