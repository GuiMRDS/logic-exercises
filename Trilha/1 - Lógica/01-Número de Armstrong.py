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
    # Descobre a quantidade de dígitos
    quantidade = 0
    temp = n

    if temp == 0:
        quantidade = 1
    else:
        while temp > 0:
            temp //= 10
            quantidade += 1

    # Calcula a soma dos dígitos elevados à potência
    soma = 0
    temp = n

    while temp > 0:
        digito = temp % 10
        soma += digito ** quantidade
        temp //= 10

    return soma == n


# ---------------- Testes (não altere) ----------------
if __name__ == "__main__":
    assert eh_armstrong(153) == True
    assert eh_armstrong(154) == False
    assert eh_armstrong(9474) == True
    assert eh_armstrong(370) == True
    assert eh_armstrong(0) == True
    assert eh_armstrong(10) == False
    print("Todos os testes passaram!")