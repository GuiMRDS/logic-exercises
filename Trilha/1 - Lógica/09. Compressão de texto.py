# Compressão de texto (Run-Length Encoding)
#
# Troque letras repetidas em sequência pela letra + quantidade.
# Se a letra aparece só uma vez, não escreva o 1.
#
# Entrada: "aaabccdddd"   Saída: "a3bc2d4"
# Entrada: "abc"          Saída: "abc"
# Entrada: "aaaaaaaaaaaa" Saída: "a12"
#
# Depois faça o caminho inverso:
# Entrada: "a3bc2d4"      Saída: "aaabccdddd"
#
# Cuidado: a quantidade pode ter mais de um dígito.


def comprimir(texto):
    pass


def descomprimir(texto):
    pass

# ---------------- Testes (não altere) ----------------
if __name__ == "__main__":
    assert comprimir("aaabccdddd") == "a3bc2d4"
    assert comprimir("abc") == "abc"
    assert comprimir("") == ""
    assert comprimir("a" * 12) == "a12"
    assert descomprimir("a3bc2d4") == "aaabccdddd"
    assert descomprimir("a12b") == "a" * 12 + "b"
    assert descomprimir(comprimir("xxxyyzzzzzzzzzzz")) == "xxxyyzzzzzzzzzzz"
    print("✅ Todos os testes passaram!")
