# Validador de CPF
#
# Um CPF tem 11 dígitos. Os 2 últimos são dígitos verificadores:
#
# 1º dígito: multiplique os 9 primeiros dígitos por 10, 9, 8, ..., 2 e some.
#            dv1 = (soma * 10) % 11   (se der 10, vira 0)
# 2º dígito: multiplique os 10 primeiros dígitos por 11, 10, 9, ..., 2 e some.
#            dv2 = (soma * 10) % 11   (se der 10, vira 0)
#
# CPFs com todos os dígitos iguais (111.111.111-11) são inválidos.
# A entrada pode vir com ou sem pontuação.
#
# Entrada: "529.982.247-25"   Saída: True
# Entrada: "52998224724"      Saída: False
# Entrada: "111.111.111-11"   Saída: False


def cpf_valido(cpf):
    pass

# ---------------- Testes (não altere) ----------------
if __name__ == "__main__":
    assert cpf_valido("529.982.247-25") == True
    assert cpf_valido("52998224725") == True
    assert cpf_valido("52998224724") == False
    assert cpf_valido("111.111.111-11") == False
    assert cpf_valido("123") == False
    assert cpf_valido("168.995.350-09") == True
    print("✅ Todos os testes passaram!")