import string

def main():
    print("Hello from multi-agent!")

    valores = [0.2, 0.3, 0.1, 0.4, 0.41]

    lista = ['b', 'c', 'a', 'd', 'd']
    lista_ordenada = []
    
    # Ordenar os índices com base nos valores em ordem decrescente
    sorted_indices = sorted(range(len(valores)), key=lambda i: valores[i], reverse=True)
    lista_ordenada = [lista[i] for i in sorted_indices]
    
    print("Lista ordenada:", lista_ordenada)

main()
