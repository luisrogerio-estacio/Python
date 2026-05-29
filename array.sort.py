# array.sort.py

# Array de números inteiros aleatórios
numeros = [45, 12, 89, 3, 27, 91, 56, 10, 74, 38, 5, 66, 21, 99, 14]

print("Array original:")
print(numeros)

# Ordenação crescente
numeros.sort()

print("\nArray ordenado de forma crescente:")
print(numeros)

# Ordenação decrescente
numeros.sort(key=None, reverse=True)

print("\nArray ordenado de forma decrescente:")
print(numeros)


# Array de strings
dados = [
    "Carlos",
    "15/08/1998",
    "123.456.789-00",
    "MG-12.345.678",
    "Ana",
    "22/11/2001",
    "987.654.321-00",
    "SP-98.765.432"
]

print("\nArray de strings original:")
print(dados)

# Ordenação crescente
dados.sort()

print("\nArray de strings ordenado de forma crescente:")
print(dados)

# Ordenação decrescente
dados.sort(key=None, reverse=True)

print("\nArray de strings ordenado de forma decrescente:")
print(dados)