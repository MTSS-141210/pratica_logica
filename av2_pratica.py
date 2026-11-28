# 1. LISTA DE DADOS
filmes = [
    {"codigo": 1, "titulo": "O Rei Leão", "genero": "Animação", "ano": 1994, "nota": 8.5},
    {"codigo": 2, "titulo": "Matrix", "genero": "Ficção científica", "ano": 1999, "nota": 8.7},
    {"codigo": 3, "titulo": "Central do Brasil", "genero": "Drama", "ano": 1998, "nota": 8.0},
    {"codigo": 4, "titulo": "Cidade de Deus", "genero": "Crime", "ano": 2002, "nota": 8.6},
    {"codigo": 5, "titulo": "harry Potter e o prisioneiro de Azkaban", "genero": "Fantasia", "ano": 2004, "nota": 9.9},
]

# FUNCIONALIDADES
def exibir_menu():
    # Mostra as opções do menu principal
    print("\n===== CATÁLOGO DE FILMES =====")
    print("1 - Cadastrar filme")
    print("2 - Listar filmes")
    print("3 - Buscar filme")
    print("4 - Remover filme")
    print("5 - Sair")


def cadastrar(lista):
    # Cadastra um novo filme, sem permitir código repetido
    print("\n--- Cadastrar filme ---")
    codigo = ler_inteiro("Código: ")
    posicao, _ = buscar_por_codigo(lista, codigo)
    if posicao != -1:
        print("Já existe um filme com esse código.")
        return
    titulo = ler_texto("Título: ")
    genero = ler_texto("Gênero: ")
    ano = ler_inteiro("Ano de lançamento: ")
    nota = ler_nota("Nota de (0/10): ")
    filme = {
        "codigo": codigo,
        "titulo": titulo,
        "genero": genero,
        "ano": ano,
        "nota": nota,
    }
    lista.append(filme)
    print("Filme cadastrado com sucesso!")


def listar(lista):
    # Lista todos os filmes, um por linha, com os dados formatados
    print("\n--- Lista de filmes ---")
    if len(lista) == 0:
        print("Nenhum filme cadastrado.")
        return
    for filme in lista:
        print(f"- {filme['titulo']} ({filme['genero']}, {filme['ano']}) - Nota: {filme['nota']}")


def buscar_por_codigo(lista, codigo):
    # Busca sequencial: percorre a lista do início ao fim
    # Retorna o índice do filme (ou -1 se não existir) e o número de comparações
    comparacoes = 0
    for i in range(len(lista)):
        comparacoes += 1
        if lista[i]["codigo"] == codigo:
            return i, comparacoes
    return -1, comparacoes


def buscar_por_titulo(lista, titulo):
    # Busca sequencial pelo título, sem diferenciar maiúsculas de minúsculas
    comparacoes = 0
    for i in range(len(lista)):
        comparacoes += 1
        if lista[i]["titulo"].lower() == titulo.lower():
            return i, comparacoes
    return -1, comparacoes


def mostrar_filme(filme):
    # Exibe todos os campos de um filme
    print(f"Código: {filme['codigo']}")
    print(f"Título: {filme['titulo']}")
    print(f"Gênero: {filme['genero']}")
    print(f"Ano: {filme['ano']}")
    print(f"Nota: {filme['nota']}")


def buscar_registro(lista):
    # Pergunta se a busca é por código ou título e mostra o resultado
    print("\n--- Buscar filme ---")
    if len(lista) == 0:
        print("Nenhum filme cadastrado.")
        return
    print("1 - Buscar por código")
    print("2 - Buscar por título")
    tipo = input("Escolha: ").strip()
    if tipo == "1":
        codigo = ler_inteiro("Código do filme: ")
        posicao, comparacoes = buscar_por_codigo(lista, codigo)
    elif tipo == "2":
        titulo = ler_texto("Título do filme: ")
        posicao, comparacoes = buscar_por_titulo(lista, titulo)
    else:
        print("Opção inessistente.")
        return
    # Se a posição for -1, o filme não existe na lista
    if posicao == -1:
        print("Filme não encontrado.")
    else:
        print("Filme encontrado!!!")
        mostrar_filme(lista[posicao])
    print(f"Comparações realizadas: {comparacoes}")


def remover(lista):
    # Remove um filme pelo código, usando pop() com o índice encontrado na busca
    print("\n--- Remover filme ---")
    if len(lista) == 0:
        print("Nenhum filme cadastrado.")
        return
    codigo = ler_inteiro("Código do filme a remover: ")
    posicao, _ = buscar_por_codigo(lista, codigo)
    if posicao == -1:
        print("Filme não encontrado.")
    else:
        removido = lista.pop(posicao)
        print(f"Filme '{removido['titulo']}' removido com sucesso!")

# VALIDAÇÕES
def ler_inteiro(mensagem):
    # Repete a pergunta até o usuário digitar um número inteiro maior que zero
    while True:
        valor = input(mensagem).strip()
        try:
            numero = int(valor)
            if numero > 0:
                return numero
            print("Digite um número maior que zero.")
        except ValueError:
            print("Entrada inválida. Digite apenas números inteiros.")


def ler_nota(mensagem):
    # Repete a pergunta até o usuário digitar uma nota entre 0 e 10
    while True:
        valor = input(mensagem).strip().replace(",", ".")
        try:
            nota = float(valor)
            if 0 <= nota <= 10:
                return nota
            print("A nota deve estar entre 0 e 10.")
        except ValueError:
            print("Entrada inválida. Digite um número, por exemplo 8.5.")


def ler_texto(mensagem):
    # Não aceita texto vazio
    while True:
        valor = input(mensagem).strip()
        if valor != "":
            return valor
        print("O campo não pode ficar vazio.")


# ESCOLHAS
def main(lista):
    # O menu se repete até o usuário escolher a opção 5 (Sair)
    opcao = ""
    while opcao != "5":
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()
        if opcao == "1":
            cadastrar(lista)
        elif opcao == "2":
            listar(lista)
        elif opcao == "3":
            buscar_registro(lista)
        elif opcao == "4":
            remover(lista)
        elif opcao == "5":
            print("Tenha um bom dia. Divirtace!")
        else:
            print("Opção inválida. Escolha um número de 1 a 5.")


main(filmes)