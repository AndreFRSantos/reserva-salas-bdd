"""Sistema de reserva de salas de reunião (exemplo do livro de Thompson)."""


class SistemaReservas:
    def __init__(self):
        self.salas = {}       # nome -> número de lugares
        self.reservas = []    # (sala, hora, equipa)

    def adicionar_sala(self, nome, lugares):
        self.salas[nome] = lugares

    def reservar(self, sala, hora, equipa):
        self.reservas.append((sala, hora, equipa))

    def esta_livre(self, sala, hora):
        return all(not (s == sala and h == hora) for s, h, _ in self.reservas)

    def procurar(self, pessoas, hora):
        """Devolve as salas livres a essa hora com lugares suficientes."""
        return [
            nome
            for nome, lugares in self.salas.items()
            if lugares >= pessoas and self.esta_livre(nome, hora)
        ]

    def reservas_existentes(self, hora):
        """Devolve as reservas a essa hora, para o organizador ver quem ocupa as salas."""
        return [(sala, equipa) for sala, h, equipa in self.reservas if h == hora]
