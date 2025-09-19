import matplotlib.pyplot as plt
from collections import Counter

#classe para representar um livro
class Livro:
    def __init__(self, titulo, autor, ano_publicacao, genero):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = ano_publicacao
        self.genero = genero
    
    def __str__(self):
        return f"'{self.titulo}' por {self.autor}, publicado em {self.ano_publicacao}, gênero: {self.genero}"

#listas para armazenar livros e dados
biblioteca = []
generos = []

#função para adicionar livros (com validação)
def adicionar_livro():
    # valida título
    while True:
        titulo = input("Digite o título do livro: ").strip()
        if titulo:
            break
        print("O título não pode ficar em branco!")

    # valida autor
    while True:
        autor = input("Digite o autor do livro: ").strip()
        if autor:
            break
        print("O autor não pode ficar em branco!")

    # valida ano
    while True:
        ano_input = input("Digite o ano de publicação: ").strip()
        if ano_input.isdigit() and int(ano_input) > 0:
            ano = int(ano_input)
            break
        print("Digite um ano válido (apenas números).")

    # valida gênero
    while True:
        genero = input("Digite o gênero do livro: ").strip()
        if genero:
            break
        print("O gênero não pode ficar em branco!")

    # cria objeto e adiciona na lista
    novo_livro = Livro(titulo, autor, ano, genero)
    biblioteca.append(novo_livro)
    generos.append(genero)
    print(f"\nLivro '{titulo}' adicionado à biblioteca.\n")

#função para listar livros
def listar_livros():
    print("\nLivros na biblioteca:")
    if biblioteca:
        for livro in biblioteca:
            print(livro)
    else:
        print("Nenhum livro cadastrado.\n")

#função para buscar livro pelo título
def buscar_livro():
    titulo = input("Digite o título do livro que deseja buscar: ").strip()
    if not titulo:
        print("\nO título não pode ficar em branco!\n")
        return
    for livro in biblioteca:
        if livro.titulo.lower() == titulo.lower():
            print("\nLivro encontrado:", livro, "\n")
            return
    print("\nLivro não encontrado.\n")

#função para mostrar gráfico por gênero
def mostrar_grafico():
    if not generos:
        print("\nNenhum livro cadastrado para gerar gráfico.\n")
        return
    contagem_generos = Counter(generos)
    plt.bar(contagem_generos.keys(), contagem_generos.values())
    plt.xlabel('Gênero')
    plt.ylabel('Número de Livros')
    plt.title('Quantidade de Livros por Gênero')

    #exibir valores no gráfico
    for i, valor in enumerate(contagem_generos.values()):
        plt.text(i, valor, str(valor), ha='center', va='bottom')
    
    plt.show()

#loop principal
print("Bem-vindo ao sistema da Biblioteca!\n")

while True:
    escolha = input("Digite uma opção (adicionar / pesquisar / listar / encerrar): ").lower()

    if escolha == "adicionar":
        adicionar_livro()
    elif escolha == "pesquisar":
        buscar_livro()
    elif escolha == "listar":
        listar_livros()
    elif escolha == "encerrar":
        mostrar_grafico()
        print("\nEncerrando o sistema. Até mais!")
        break
    else:
        print("Opção inválida. Tente novamente.\n")
