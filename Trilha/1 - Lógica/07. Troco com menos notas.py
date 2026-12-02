# Troco com menos notas
#
# Dado um valor inteiro, devolva quantas notas/moedas de cada tipo
# são necessárias, usando a MENOR quantidade possível.
#
# Notas disponíveis: 100, 50, 20, 10, 5, 2, 1
#
# Entrada: 187
# Saída: {100: 1, 50: 1, 20: 1, 10: 1, 5: 1, 2: 1}
#
# Não inclua no dicionário as notas que não foram usadas.
#
# Depois de resolver, use essa função no seu CaixaEletronico.py
# para mostrar quais notas o cliente vai receber no saque.


def calcular_troco(valor):
    pass

# ---------------- Testes (não altere) ----------------
if __name__ == "__main__":
    assert calcular_troco(187) == {100: 1, 50: 1, 20: 1, 10: 1, 5: 1, 2: 1}
    assert calcular_troco(0) == {}
    assert calcular_troco(8) == {5: 1, 2: 1, 1: 1}
    assert calcular_troco(400) == {100: 4}
    print("✅ Todos os testes passaram!")
