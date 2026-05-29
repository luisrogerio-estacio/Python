# bubble.sort.py

# Método Bubble Sort
def bubbleSort(array):

    for i in range(len(array)):

        for j in range(0, len(array) - i - 1):

            # Comparação dos elementos adjacentes
            if array[j] > array[j + 1]:

                # Troca dos valores
                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp


# Array com 15 números
numeros = [45, 12, 89, 3, 27, 91, 56, 10, 74, 38, 5, 66, 21, 99, 14]

print("Array original:")
print(numeros)

# Aplicando o Bubble Sort
bubbleSort(numeros)

print("\nArray ordenado de forma crescente:")
print(numeros)