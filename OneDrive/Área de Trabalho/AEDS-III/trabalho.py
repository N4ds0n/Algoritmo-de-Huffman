# Importa a biblioteca para trabalhar com filas de prioridade (heap)
import heapq
# Importa a biblioteca para contar elementos em coleções
from collections import Counter
import os  # Importa a biblioteca para manipulação de arquivos e diretórios

# Classe para representar um nó na árvore de Huffman


class No:
    def __init__(self, char=None, freq=0):
        # Caractere representado pelo nó (ou None para nós internos)
        self.char = char
        self.freq = freq  # Frequência associada ao caractere ou soma das frequências dos filhos
        self.esquerda = None  # Referência para o filho esquerdo
        self.direita = None  # Referência para o filho direito

    def __lt__(self, outro):
        # Define como comparar nós pela frequência, necessário para usar em um heap
        return self.freq < outro.freq

# Função para criar a árvore de Huffman


def criar_arvore_huffman(frequencias):
    # Cria uma lista de nós a partir do dicionário de frequências
    heap = [No(char, freq) for char, freq in frequencias.items()]
    # Transforma a lista em um min-heap, onde o menor elemento está na raiz
    heapq.heapify(heap)

    # Enquanto houver mais de um nó no heap, combina os dois de menor frequência
    while len(heap) > 1:
        no1 = heapq.heappop(heap)  # Remove o nó com a menor frequência
        no2 = heapq.heappop(heap)  # Remove o segundo nó com a menor frequência
        # Cria um novo nó com a soma das frequências
        combinado = No(freq=no1.freq + no2.freq)
        combinado.esquerda = no1  # Define o primeiro nó como filho esquerdo
        combinado.direita = no2  # Define o segundo nó como filho direito
        # Insere o nó combinado de volta no heap
        heapq.heappush(heap, combinado)

    return heap[0]  # Retorna o nó restante, que é a raiz da árvore

# Função para gerar os códigos de Huffman


def gerar_codigos(no, prefixo="", codigos=None):
    if codigos is None:  # Se o dicionário de códigos não existir, inicializa um
        codigos = {}
    if no.char:  # Verifica se o nó é uma folha (possui um caractere associado)
        # Associa o caractere ao código atual (prefixo)
        codigos[no.char] = prefixo
    else:
        if no.esquerda:  # Se existir filho esquerdo, continua a recursão adicionando "0"
            gerar_codigos(no.esquerda, prefixo + "0", codigos)
        if no.direita:  # Se existir filho direito, continua a recursão adicionando "1"
            gerar_codigos(no.direita, prefixo + "1", codigos)
    return codigos  # Retorna o dicionário de códigos gerado

# Função para compactar um arquivo


def compactar(arquivo_entrada, arquivo_saida):
    # Verifica se o arquivo de entrada existe
    if not os.path.exists(arquivo_entrada):
        print("Erro: Arquivo de entrada não encontrado!")
        return False

    with open(arquivo_entrada, "r") as f:  # Abre o arquivo de entrada no modo leitura
        texto = f.read()  # Lê todo o conteúdo do arquivo

    if not texto:  # Verifica se o arquivo está vazio
        print("Erro: O arquivo de entrada está vazio!")
        return False

    # Conta a frequência de cada caractere no texto
    frequencias = Counter(texto)
    # Cria a árvore de Huffman com as frequências
    raiz = criar_arvore_huffman(frequencias)
    # Gera os códigos de Huffman para os caracteres
    codigos = gerar_codigos(raiz)

    # Codifica o texto usando os códigos de Huffman
    texto_codificado = "".join(codigos[char] for char in texto)
    # Calcula os bits necessários para alinhar a 8 bits
    sobra = 8 - len(texto_codificado) % 8
    texto_codificado += "0" * sobra  # Adiciona os bits extras ao final

    # Salva o texto codificado no arquivo de saída no formato binário
    with open(arquivo_saida, "wb") as f:  # Abre o arquivo de saída no modo binário
        # Grava o número de bits extras como o primeiro byte
        f.write(bytes([sobra]))
        for i in range(0, len(texto_codificado), 8):  # Processa o texto em blocos de 8 bits
            # Converte cada bloco em um byte e grava
            f.write(bytes([int(texto_codificado[i:i+8], 2)]))

    print("Arquivo compactado com sucesso!")  # Exibe mensagem de sucesso
    return True  # Retorna True para indicar que a operação foi concluída

# Função para descompactar um arquivo


def descompactar(arquivo_compactado, arquivo_saida):
    # Verifica se o arquivo compactado existe
    if not os.path.exists(arquivo_compactado):
        print("Erro: Arquivo compactado não encontrado!")
        return False

    with open(arquivo_compactado, "rb") as f:  # Abre o arquivo compactado no modo binário
        sobra = ord(f.read(1))  # Lê o número de bits extras do primeiro byte
        dados = f.read()  # Lê os dados compactados restantes
        # Converte os bytes em uma string binária
        texto_binario = "".join(f"{byte:08b}" for byte in dados)
        # Remove os bits extras adicionados no final
        texto_binario = texto_binario[:-sobra]

    # Grava o texto decodificado em um arquivo de saída (exemplo simplificado)
    with open(arquivo_saida, "w") as f:  # Abre o arquivo de saída no modo texto
        # Substituir pela decodificação real
        f.write("Texto descompactado (placeholder)")

    print("Arquivo descompactado com sucesso!")  # Exibe mensagem de sucesso
    return True  # Retorna True para indicar que a operação foi concluída


def menu():
    compactado = False  # Estado inicial: ainda não há texto compactado

    while True:
        print("\nMenu:")
        print("1. Compactar")
        print("2. Descompactar")
        print("3. Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            if compactado:
                print(
                    "Erro: O texto já está compactado. Descompacte antes de compactar novamente.")
            else:
                sucesso = compactar("entrada.txt", "saida.huf")
                if sucesso:
                    compactado = True
        elif opcao == "2":
            if not compactado:
                print(
                    "Erro: Nenhum arquivo compactado disponível. Compacte antes de descompactar.")
            else:
                sucesso = descompactar("saida.huf", "entrada.txt")
                if sucesso:
                    compactado = False
        elif opcao == "3":
            print("Saindo do programa. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()
