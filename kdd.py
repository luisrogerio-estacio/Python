# kdd.py

import time



# Bubble Sort

def bubbleSort(array):

    for i in range(len(array)):

        for j in range(0, len(array) - i - 1):

            if array[j] > array[j + 1]:

                temp = array[j]
                array[j] = array[j + 1]
                array[j + 1] = temp

    return array



# Selection Sort

def selectionSort(array):

    for i in range(len(array)):

        menor = i

        for j in range(i + 1, len(array)):

            if array[menor] > array[j]:
                menor = j

        temp = array[i]
        array[i] = array[menor]
        array[menor] = temp

    return array



# Lista que armazenará as palavras

palavras = list()



# Leitura do arquivo TXT

with open("loremipsum.txt", "r", encoding="utf-8") as arquivo:

    for linha in arquivo:

        # Separando as palavras da linha
        palavras_linha = linha.split()

        # Adicionando palavras na lista
        for palavra in palavras_linha:
            palavras.append(palavra)


print("Quantidade de palavras encontradas:")
print(len(palavras))



# Bubble Sort

bubble_lista = palavras.copy()

inicio = time.time()

bubbleSort(bubble_lista)

fim = time.time()

print("\n========== BUBBLE SORT ==========")
print(bubble_lista)
print("Tempo de execução:", fim - inicio, "segundos")



# Selection Sort

selection_lista = palavras.copy()

inicio = time.time()

selectionSort(selection_lista)

fim = time.time()

print("\n========== SELECTION SORT ==========")
print(selection_lista)
print("Tempo de execução:", fim - inicio, "segundos")



# Método sort()

sort_lista = palavras.copy()

inicio = time.time()

sort_lista.sort()

fim = time.time()

print("\n========== SORT NATIVO ==========")
print(sort_lista)
print("Tempo de execução:", fim - inicio, "segundos")



# Salvando palavras ordenadas em novo TXT

with open("palavras_ordenadas.txt", "w", encoding="utf-8") as novo_arquivo:

    for palavra in sort_lista:
        novo_arquivo.write(palavra + "\n")


print("\nArquivo palavras_ordenadas.txt criado com sucesso!")