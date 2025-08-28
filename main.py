# BiblioTech - Sua Biblioteca Pessoal

import json

class Livro:
    """
    Representa um livro na biblioteca.
    """
    def __init__(self, titulo, autor, ano):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano

    def __str__(self):
        return f"'{self.titulo}' por {self.autor} ({self.ano})"

# --- FUNÇÕES PARA MANIPULAR ARQUIVOS ---

def carregar_biblioteca():
    try:
        with open('biblioteca.json', 'r', encoding='utf-8') as arquivo:
            dados_livros = json.load(arquivo)
            # Precisamos converter a lista de dicionários de volta para uma lista de objetos Livro.
            biblioteca = [Livro(dado['titulo'], dado['autor'], dado['ano']) for dado in dados_livros]
            return biblioteca
    except FileNotFoundError:
        # Se o arquivo não for encontrado (primeira vez que rodamos), retorna uma lista vazia.
        return []
    except json.JSONDecodeError:
        # Se o arquivo estiver vazio ou corrompido, também retorna uma lista vazia.
        return []

def salvar_biblioteca(biblioteca):
    """
    Salva a lista de livros atual no arquivo biblioteca.json.
    """
    # 'w' significa que estamos abrindo em modo de escrita (write).
    # Isso apaga o conteúdo anterior do arquivo e escreve o novo.
    with open('biblioteca.json', 'w', encoding='utf-8') as arquivo:
        # Como JSON não entende 'objetos' Livro, convertemos nossa lista de objetos
        # para uma lista de dicionários, que é um formato que o JSON entende.
       
        dados_livros = [{'titulo': livro.titulo, 'autor': livro.autor, 'ano': livro.ano} for livro in biblioteca]
       
        # json.dump() escreve os dados no arquivo no formato JSON.
        # 'indent=4' faz com que o arquivo fique formatado e fácil de ler.
        json.dump(dados_livros, arquivo, indent=4, ensure_ascii=False)

# --- Funções do menu ---

def adicionar_livro(biblioteca):

    # Pede ao usuário os detalhes de um livro e o adiciona à biblioteca.

    print("\n--- Adicionar Novo Livro ---")
    titulo = input("Digite o título do livro: ")
    autor = input("Digite o autor do livro: ")
    ano = input("Digite o ano de publicação do livro: ")

    novo_livro = Livro(titulo, autor, ano)
    biblioteca.append(novo_livro)

    # Após adicionar, salvamos a biblioteca no arquivo.
    salvar_biblioteca(biblioteca)
    print(f"O livro '{titulo}' foi adicionado e a biblioteca foi salva!")

def listar_livros(biblioteca):
    # Exibe todos os livros que estão na biblioteca.

    print("\n--- Meus Livros ---")
    if not biblioteca:
        print("Sua biblioteca está vazia.")
    else:
        for i, livro in enumerate(biblioteca, start=1):
            print(f"{i}. {livro}")


def main():
    # Função principal que executa o programa.

    biblioteca_pessoal = carregar_biblioteca()
    
    while True:
        print("\n--- BiblioTech: Menu Principal ---")
        print("1. Adicionar um novo livro")
        print("2. Listar todos os livros")
        print("3. Sair")
        
        escolha = input("Escolha uma opção (1-3): ")

        if escolha == '1':
            adicionar_livro(biblioteca_pessoal)
        elif escolha == '2':
            listar_livros(biblioteca_pessoal)
        elif escolha == '3':
            print("Obrigado por usar o BiblioTech! Até mais.")
            break
        else:
            print("Opção inválida. Por favor, tente novamente.")

if __name__ == "__main__":
    main()