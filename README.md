# BiblioTech: Gerenciador de Biblioteca Pessoal

## Visão Geral

O BiblioTech é uma aplicação de linha de comando (CLI) desenvolvida em Python, projetada para o gerenciamento eficiente de coleções de livros pessoais. A aplicação permite ao usuário adicionar e listar livros, com persistência de dados em um arquivo local no formato JSON, garantindo que as informações sejam mantidas entre as sessões de uso.

## Funcionalidades

  - **Cadastro de Livros:** Adiciona novos livros à biblioteca através da inserção de título, autor e ano de publicação.
  - **Listagem de Coleção:** Exibe uma lista completa e organizada de todos os livros cadastrados.
  - **Persistência de Dados:** Armazena a coleção de livros de forma segura em um arquivo `biblioteca.json`, que é carregado ao iniciar a aplicação e atualizado a cada modificação.

## Pré-requisitos

Para executar este projeto, é necessário ter o Python 3.x instalado em seu sistema.

## Como Executar

1.  **Clone o repositório ou baixe os arquivos.**
2.  **Salve o código principal** em um arquivo com o nome `bibliotech.py`.
3.  **Navegue até o diretório** onde o arquivo foi salvo através do seu terminal ou prompt de comando.
4.  **Execute a aplicação** com o seguinte comando:
    ```bash
    python bibliotech.py
    ```

## Utilização

Após a execução, um menu interativo será exibido no console, permitindo ao usuário escolher a operação desejada:

```
--- BiblioTech: Menu Principal ---
1. Adicionar um novo livro
2. Listar todos os livros
3. Sair
Escolha uma opção (1-3):
```

Basta inserir o número correspondente à opção desejada e pressionar `Enter` para prosseguir.

## Estrutura do Projeto

O projeto é composto por dois arquivos principais:

  - `bibliotech.py`: Contém toda a lógica da aplicação, incluindo a interface de usuário do console, manipulação de dados e gerenciamento de arquivos.
  - `biblioteca.json`: Arquivo de banco de dados gerado automaticamente na primeira execução para armazenar os dados da coleção de livros.

## Arquitetura do Código

O código-fonte está estruturado da seguinte forma:

  - **Classe `Livro`**: Modela a estrutura de dados para um livro, encapsulando os atributos `titulo`, `autor` e `ano`.

  - **Funções de Manipulação de Arquivos**:

      - `carregar_biblioteca()`: Responsável por ler o arquivo `biblioteca.json` e desserializar os dados para uma lista de objetos em memória. Cria um arquivo vazio caso ele não exista.
      - `salvar_biblioteca(biblioteca)`: Serializa a lista de objetos `Livro` para o formato JSON e a salva no arquivo `biblioteca.json`.

  - **Funções de Interface**:

      - `adicionar_livro(biblioteca)`: Coleta os dados de um novo livro a partir da entrada do usuário e aciona a função de salvamento.
      - `listar_livros(biblioteca)`: Itera sobre a coleção de livros e exibe seus detalhes de forma formatada no console.

  - **Função Principal**:

      - `main()`: Ponto de entrada da aplicação. Contém o loop principal que gerencia o menu e a interação com o usuário.

## Dependências

Este projeto utiliza exclusivamente bibliotecas padrão do Python, como o módulo `json`. Portanto, não há necessidade de instalar dependências externas.