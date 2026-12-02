# Números romanos
#
# I=1  V=5  X=10  L=50  C=100  D=500  M=1000
# Quando um símbolo menor vem antes de um maior, ele subtrai: IV=4, IX=9, XL=40, CM=900
#
# Entrada: 1994    Saída: "MCMXCIV"
# Entrada: 58      Saída: "LVIII"
# Entrada: "IV"    Saída: 4
#
# Limite: 1 até 3999


def para_romano(n):
    pass


def de_romano(texto):
    pass

# ---------------- Testes (não altere) ----------------
if __name__ == "__main__":
    assert para_romano(1994) == "MCMXCIV"
    assert para_romano(58) == "LVIII"
    assert para_romano(4) == "IV"
    assert para_romano(3999) == "MMMCMXCIX"
    assert de_romano("IV") == 4
    assert de_romano("MCMXCIV") == 1994
    for i in range(1, 4000):
        assert de_romano(para_romano(i)) == i
    print("✅ Todos os testes passaram!")
