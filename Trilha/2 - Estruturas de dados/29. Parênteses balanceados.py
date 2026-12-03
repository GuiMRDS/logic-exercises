# Parênteses balanceados
#
# Verifique se todos os ( [ { abertos são fechados na ordem correta.
# Qualquer outro caractere deve ser ignorado.
#
# Entrada: "({[]})"          Saída: True
# Entrada: "([)]"            Saída: False
# Entrada: "(("              Saída: False
# Entrada: "if (x[0]) { }"   Saída: True
#
# Dica: use uma pilha (stack). Abriu → empilha. Fechou → desempilha e compara.


def balanceado(texto):
    pass

# ---------------- Testes (não altere) ----------------
if __name__ == "__main__":
    assert balanceado("({[]})") == True
    assert balanceado("([)]") == False
    assert balanceado("((") == False
    assert balanceado("))") == False
    assert balanceado("") == True
    assert balanceado("if (x[0]) { }") == True
    print("✅ Todos os testes passaram!")