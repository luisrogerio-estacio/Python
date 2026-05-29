# selection.sort.py

# Array com 15 números inteiros sem ordenação
array = [45, 12, 89, 3, 27, 91, 56, 10, 74, 38, 5, 66, 21, 99, 14]

print("Array original:")
print(array)

# Algoritmo Selection Sort
for i in range(len(array)):

    # Variável que recebe o índice atual
    menor = i

    # Percorre o restante do array
    for j in range(i + 1, len(array)):

        # Verifica qual elemento possui o menor valor
        if array[menor] > array[j]:
            menor = j

    # Troca dos valores
    temp = array[i]
    array[i] = array[menor]
    array[menor] = temp

# Exibição do array ordenado
print("\nArray ordenado de forma crescente:")
print(array)