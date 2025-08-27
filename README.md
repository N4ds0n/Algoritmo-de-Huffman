# Compactador de Arquivos com Algoritmo de Huffman

## 📄 Descrição do Projeto

Este trabalho implementa um sistema de compactação e descompactação de arquivos utilizando o **algoritmo de Huffman**. O programa, desenvolvido em Python, demonstra na prática a aplicação do algoritmo para a redução do tamanho de arquivos de texto, abordando conceitos de estruturas de dados (árvores e heaps), manipulação de arquivos e compressão sem perda de dados.

### Principais Funcionalidades:

* **Análise de Frequência:** Realiza a leitura de um arquivo de entrada (`entrada.txt`) e calcula a frequência de cada caractere presente no texto.
* **Construção da Árvore de Huffman:** Com base nas frequências, constrói uma árvore binária otimizada.
* **Geração de Códigos:** Atribui códigos binários de tamanho variável para cada caractere (os mais frequentes recebem códigos menores).
* **Compactação:** Converte o texto original em sua representação binária compactada e salva o resultado em um arquivo (`saida.huf`).
* **Descompactação:** Reverte o processo para restaurar o conteúdo original. *(Nota: A lógica de decodificação nesta versão ainda é um placeholder e precisa ser implementada)*.
* **Interface de Menu:** Oferece um menu simples no terminal para que o usuário escolha entre compactar, descompactar ou sair.

## 🧠 Como Funciona o Algoritmo de Huffman

O processo de compactação segue os passos clássicos do algoritmo de Huffman:

1.  **Cálculo de Frequência:** O programa lê o arquivo de texto e conta quantas vezes cada caractere aparece.
2.  **Criação dos Nós:** Cada caractere é transformado em um "nó" de uma árvore, contendo o próprio caractere e sua frequência.
3.  **Construção da Árvore:** Utilizando uma fila de prioridade (min-heap), os dois nós de menor frequência são repetidamente combinados em um novo nó pai (cuja frequência é a soma dos filhos), até que reste apenas um nó: a raiz da árvore de Huffman.
4.  **Geração dos Códigos Binários:** A árvore é percorrida recursivamente. Para cada passo à esquerda, adiciona-se `0` ao código; para cada passo à direita, adiciona-se `1`. O caminho da raiz até um nó folha (que contém um caractere) forma o código de Huffman para aquele caractere.
5.  **Codificação do Arquivo:** O texto original é substituído pela concatenação dos códigos de Huffman correspondentes a cada um de seus caracteres, gerando uma longa string de bits, que é então salva em um arquivo binário.

## 🛠️ Estrutura do Código

O projeto está organizado nas seguintes funções e classes principais:

* **`class No`**: Representa um nó na árvore de Huffman, armazenando o caractere, sua frequência e as referências para os filhos esquerdo e direito.
* **`criar_arvore_huffman(frequencias)`**: Constrói a árvore de Huffman a partir do dicionário de frequências usando um min-heap.
* **`gerar_codigos(no)`**: Percorre a árvore para criar o dicionário de mapeamento `caractere -> código binário`.
* **`compactar(arquivo_entrada, arquivo_saida)`**: Orquestra todo o processo de compactação.
* **`descompactar(arquivo_compactado, arquivo_saida)`**: Orquestra o processo de descompactação.
* **`menu()`**: Controla a interação com o usuário através de uma interface de linha de comando.

## 🚀 Como Usar

1.  **Clone o repositório:**
    ```bash
    git clone [URL_DO_SEU_REPOSITORIO]
    cd [NOME_DA_PASTA]
    ```

2.  **Crie o arquivo de entrada:**
    Na mesma pasta do script, crie um arquivo chamado `entrada.txt` e adicione o texto que você deseja compactar.

3.  **Execute o script:**
    ```bash
    python nome_do_seu_arquivo.py
    ```

4.  **Interaja com o menu:**
    * Digite `1` para compactar o arquivo `entrada.txt`. O resultado será salvo em `saida.huf`.
    * Digite `2` para descompactar o arquivo `saida.huf`.
    * Digite `3` para sair do programa.
