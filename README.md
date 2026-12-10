# Reserva de salas · BDD com Behave

Exemplo do grupo 8 (DSI 26/27, ISCTE-IUL), baseado no sistema de reserva de salas de Thompson, *Defining Digital Solutions*.

**US1:** Como organizador de reuniões, quero ver a disponibilidade das salas, para poder reservar uma sala adequada.

| Ficheiro | O que é |
|---|---|
| `features/rooms.feature` | Cenários Gherkin da US1 (tag `@US1`) |
| `features/steps/rooms_steps.py` | Liga cada frase Gherkin ao código |
| `salas.py` | O sistema de reservas |
| `relatorio.py` | Gera a documentação viva (`relatorio.html`) |
| `.github/workflows/bdd.yml` | Corre os testes no GitHub a cada push e pull request |

## Correr

```
pip install -r requirements.txt
behave
```

Para gerar o relatório:

```
behave -f json -o resultados.json -f pretty
python relatorio.py
```
