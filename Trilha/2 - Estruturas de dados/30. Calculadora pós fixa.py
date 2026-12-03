# Calculadora pós-fixa (Notação Polonesa Reversa)
#
# Na notação pós-fixa o operador vem DEPOIS dos números:
#   "2 1 + 3 *"  significa  (2 + 1) * 3
#
# Entrada: ["2", "1", "+", "3", "*"]       Saída: 9
# Entrada: ["4", "13", "5", "/", "+"]      Saída: 6     (13 / 5 = 2, divisão inteira)
# Entrada: ["5", "1", "2", "+", "4", "*", "+", "3", "-"]   Saída: 14
#
# Operadores: + - * /
# A divisão deve truncar em direção a zero:  -7 / 2 = -3
#
# Dica: número → empilha. Operador → desempilha 2, calcula, empilha o resultado.


def calcular(tokens):
    pass

# ---------------- Testes (não altere) ----------------
if __name__ == "__main__":
    assert calcular(["2", "1", "+", "3", "*"]) == 9
    assert calcular(["4", "13", "5", "/", "+"]) == 6
    assert calcular(["5", "1", "2", "+", "4", "*", "+", "3", "-"]) == 14
    assert calcular(["-7", "2", "/"]) == -3
    assert calcular(["42"]) == 42
    print("✅ Todos os testes passaram!")