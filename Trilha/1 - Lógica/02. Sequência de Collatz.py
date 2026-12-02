# Sequência de Collatz
#
# Começando em n:
#   - se n for par, o próximo é n / 2
#   - se n for ímpar, o próximo é 3n + 1
# A sequência termina quando chega em 1.
#
# Entrada: 6
# Saída: [6, 3, 10, 5, 16, 8, 4, 2, 1]
#
# Extra: qual número entre 1 e 100 gera a MAIOR sequência?
#        Implemente maior_sequencia(limite) → (numero, tamanho)


def collatz(n):
    pass


def maior_sequencia(limite):
    pass

# ---------------- Testes (não altere) ----------------
if __name__ == "__main__":
    assert collatz(6) == [6, 3, 10, 5, 16, 8, 4, 2, 1]
    assert collatz(1) == [1]
    assert len(collatz(27)) == 112
    assert maior_sequencia(100) == (97, 119)
    print("✅ Todos os testes passaram!")