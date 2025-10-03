import math
import csv

def encontrar_divisores(numero):
    """
    Encontra os dois divisores de um número. Se for primo, retorna 1 e o próprio número.
    """
    if numero < 2:
        return None, None
    
    # Otimização: procurar divisores até a raiz quadrada do número
    for i in range(2, int(math.sqrt(numero)) + 1):
        if numero % i == 0:
            return i, numero // i
    
    # Se nenhum divisor for encontrado, o número é primo
    return 1, numero

def main():
    vet_ellen = []
    print("Digite números inteiros positivos (digite -1 para encerrar):")

    while True:
        try:
            entrada = int(input())
            if entrada == -1:
                break
            elif entrada > 1:
                if entrada not in vet_ellen:
                    vet_ellen.append(entrada)
            else:
                print(f"Número inválido ({entrada}). Digite um inteiro maior que 1.")
        except ValueError:
            print("Entrada inválida. Por favor, digite um número inteiro.")

    if not vet_ellen:
        print("Nenhum número válido foi inserido. Encerrando.")
        return

    resultados = []
    for numero in vet_ellen:
        div1, div2 = encontrar_divisores(numero)
        if div1 is not None and div2 is not None:
            resultados.append({"numero": numero, "div1": div1, "div2": div2})

    # Imprimir resultados na tela
    print("\n--- Resultados ---")
    for res in resultados:
        print(f"{res['numero']} tem divisores {res['div1']} e {res['div2']}")

    # Gerar arquivo CSV
    nome_arquivo_csv = "resultado.csv"
    with open(nome_arquivo_csv, "w", newline="") as csvfile:
        fieldnames = ["numero", "div1", "div2"]
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)

        writer.writeheader()
        for res in resultados:
            writer.writerow(res)

    print(f"\nResultados também foram salvos em \'{nome_arquivo_csv}\'")

if __name__ == "__main__":
    main()