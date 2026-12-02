# Conversor de bases
#
# Converta de decimal para binário e de binário para decimal
# SEM usar bin(), int(x, 2) ou format().
#
# Entrada: 10       Saída: "1010"
# Entrada: 0        Saída: "0"
# Entrada: "1010"   Saída: 10
#
# Extra: decimal_para_base(n, base) para qualquer base de 2 a 16
#        255 na base 16 → "FF"


def decimal_para_binario(n):
    pass


def binario_para_decimal(texto):
    pass


def decimal_para_base(n, base):
    pass

# ---------------- Testes (não altere) ----------------
if __name__ == "__main__":
    assert decimal_para_binario(10) == "1010"
    assert decimal_para_binario(0) == "0"
    assert decimal_para_binario(1) == "1"
    assert decimal_para_binario(255) == "11111111"
    assert binario_para_decimal("1010") == 10
    assert binario_para_decimal("0") == 0
    assert binario_para_decimal("11111111") == 255
    assert decimal_para_base(255, 16) == "FF"
    assert decimal_para_base(8, 8) == "10"
    print("✅ Todos os testes passaram!")
