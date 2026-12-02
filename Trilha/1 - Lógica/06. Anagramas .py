# Anagramas
#
# Duas frases são anagramas quando usam exatamente as mesmas letras,
# na mesma quantidade. Ignore espaços e maiúsculas/minúsculas.
#
# Entrada: "Roma", "amor"                  Saída: True
# Entrada: "Iracema", "America"            Saída: True
# Entrada: "casa", "saco"                  Saída: False
#
# Regra: não use sorted(). Use um dicionário para contar as letras
# (mesma ideia do Nível 6 — HashMap).
#
# Extra: agrupar_anagramas(["amor", "roma", "casa", "ramo", "saca"])
#        → [["amor", "roma", "ramo"], ["casa", "saca"]]


def sao_anagramas(a, b):
    pass


def agrupar_anagramas(palavras):
    pass

# ---------------- Testes (não altere) ----------------
if __name__ == "__main__":
    assert sao_anagramas("Roma", "amor") == True
    assert sao_anagramas("Iracema", "America") == True
    assert sao_anagramas("casa", "saco") == False
    assert sao_anagramas("aab", "abb") == False
    assert agrupar_anagramas(["amor", "roma", "casa", "ramo", "saca"]) == [["amor", "roma", "ramo"], ["casa", "saca"]]
    print("✅ Todos os testes passaram!")
