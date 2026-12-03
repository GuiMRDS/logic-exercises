# Número de Armstrong
#
# Um número é de Armstrong quando a soma de cada dígito, elevado à
# quantidade de dígitos, é igual ao próprio número.
#
#   153 → 1³ + 5³ + 3³ = 1 + 125 + 27 = 153  ✅
#
# Entrada: 153   Saída: True
# Entrada: 154   Saída: False
# Entrada: 9474  Saída: True
#
# Regra: não converta o número para string. Use % e //.


def eh_armstrong(n):
    pass


# ---------------- Testes (não altere) ----------------
if __name__ == "__main__":
    assert eh_armstrong(153) == True
    assert eh_armstrong(154) == False
    assert eh_armstrong(9474) == True
    assert eh_armstrong(370) == True
    assert eh_armstrong(0) == True
    assert eh_armstrong(10) == False
    print("✅ Todos os testes passaram!")