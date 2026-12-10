from behave import given, when, then


@given('a sala "{nome}" tem {lugares:d} lugares e está livre às {hora}')
def step_sala_livre(context, nome, lugares, hora):
    context.sistema.adicionar_sala(nome, lugares)


@given('a sala "{nome}" tem {lugares:d} lugares e está reservada às {hora} pela equipa "{equipa}"')
def step_sala_reservada(context, nome, lugares, hora, equipa):
    context.sistema.adicionar_sala(nome, lugares)
    context.sistema.reservar(nome, hora, equipa)


@when('procuro sala para {pessoas:d} pessoas às {hora}')
def step_procurar(context, pessoas, hora):
    context.hora = hora
    context.resultado = context.sistema.procurar(pessoas, hora)


@then('a sala "{nome}" aparece disponível')
def step_aparece(context, nome):
    assert nome in context.resultado, f"A sala {nome} devia aparecer, mas apareceu: {context.resultado}"


@then('a sala "{nome}" não aparece disponível')
def step_nao_aparece(context, nome):
    assert nome not in context.resultado, f"A sala {nome} não devia aparecer"


@then('não aparece nenhuma sala disponível')
def step_nenhuma(context):
    assert context.resultado == [], f"Não devia aparecer nenhuma sala, mas apareceu: {context.resultado}"


@then('vejo a reserva da equipa "{equipa}" na sala "{nome}"')
def step_ver_reserva(context, equipa, nome):
    reservas = context.sistema.reservas_existentes(context.hora)
    assert (nome, equipa) in reservas, f"Devia ver a reserva de {equipa} na sala {nome}, mas vi: {reservas}"
