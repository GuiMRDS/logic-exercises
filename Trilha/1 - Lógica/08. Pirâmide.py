# Pirâmide
#
# Devolva uma lista de strings formando uma pirâmide de altura n.
# Não deixe espaços sobrando à direita.
#
# Entrada: 3
# Saída:
# ["  *",
#  " ***",
#  "*****"]
#
#   *
#  ***
# *****
#
# Extra: losango(n) → pirâmide + pirâmide invertida (sem repetir a linha do meio)


def piramide(n):
    pass


def losango(n):
    pass

# ---------------- Testes (não altere) ----------------
if __name__ == "__main__":
    assert piramide(3) == ["  *", " ***", "*****"]
    assert piramide(1) == ["*"]
    assert piramide(0) == []
    assert losango(2) == [" *", "***", " *"]
    for linha in losango(4):
        print(linha)
    print("✅ Todos os testes passaram!")
