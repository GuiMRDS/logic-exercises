# Girar matriz 90°
#
# Gire a matriz 90 graus no sentido horário.
#
# Entrada:            Saída:
# [[1, 2, 3],         [[7, 4, 1],
#  [4, 5, 6],          [8, 5, 2],
#  [7, 8, 9]]          [9, 6, 3]]
#
# Também precisa funcionar para matrizes que não são quadradas:
# [[1, 2],
#  [3, 4],     →   [[5, 3, 1],
#  [5, 6]]          [6, 4, 2]]
#
# Regra: não use zip() nem bibliotecas. Só laços e índices.
#
# Dica: a linha i da saída é a coluna i da entrada, lida de baixo para cima.


def girar_90(matriz):
    pass

# ---------------- Testes (não altere) ----------------
if __name__ == "__main__":
    assert girar_90([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    assert girar_90([[1, 2], [3, 4], [5, 6]]) == [[5, 3, 1], [6, 4, 2]]
    assert girar_90([[1]]) == [[1]]
    assert girar_90([]) == []
    m = [[1, 2], [3, 4]]
    assert girar_90(girar_90(girar_90(girar_90(m)))) == m
    print("✅ Todos os testes passaram!")
