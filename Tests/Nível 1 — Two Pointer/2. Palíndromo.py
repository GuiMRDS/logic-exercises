# Entrada: "racecar"
# Saída: true

# Entrada: "hello"
# Saída: false

def Palindromo(string):
    left = 0
    right = len(string) - 1

    while left < right:
        if string[left] == string[right]:
            return True

        left += 1
        right -= 1

    return False


print(Palindromo("racecar"))
print(Palindromo("hello"))