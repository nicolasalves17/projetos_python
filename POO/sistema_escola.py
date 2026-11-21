#trabalho final do coding
#aluno: Nicolas Alves julião Lemos


#criamos a class aluno

class Aluno:
    def __init__(self, nome, media):
        self.nome = nome
        self.media = media
        self.situacao = ""

        self.classificar_media()

#criamos a função para classificar a média do aluno e definir sua situação.

    def classificar_media(self):
        if self.media >= 7:
            self.situacao = "Aprovado"

        elif self.media >= 5:
            self.situacao = "Recuperação"

        else:
            self.situacao = "Reprovado"


#agora criamos a class escola ce42

class EscolaCE42:
    def __init__(self):
        self.alunos_ce42 = []


#função de matricular um aluno

    def matricular(self):
        nome = input("Digite o nome do aluno que você irá matricular: ")
        media = float(input("Digite a média do aluno: "))
        aluno = Aluno(nome, media)

        self.alunos_ce42.append(aluno)

        print("Aluno cadastrado.")


#função de editar os alunos

    def editar_aluno(self):
        nome_atual = input("Digite o nome atual do aluno: ")

        for aluno in self.alunos_ce42:
            if aluno.nome.lower() == nome_atual.lower():

                novo_nome = input("Digite o novo nome: ")
                nova_media = float(input("Digite a nova média: ").replace(",", "."))

                aluno.nome = novo_nome
                aluno.media = nova_media

                aluno.classificar_media()

                print("Dados do aluno foram atualizados.")

                return

        print("Aluno não encontrado.")


#função de excluir alunos

    def excluir_aluno(self):

        nome = input("Digite o nome do aluno que deseja excluir: ")

        for aluno in self.alunos_ce42:

            if aluno.nome.lower() == nome.lower():

                confirmar = input(
                    f"Tem certeza que deseja excluir {aluno.nome}? (S/N): ").upper()

                if confirmar == "S":
                    self.alunos_ce42.remove(aluno)
                    print("Aluno excluído.")

                else:
                    print("Exclusão cancelada.")

                return

        print("Aluno não encontrado.")


#função de listar os alunos

    def listar_alunos(self, filtro="Todos"):

        print("=" * 20)
        print(f"{'Nome'} | {'Média'} | Situação")
        print("=" * 20)

        encontrou = False

        for aluno in self.alunos_ce42:

            if filtro == "Todos" or aluno.situacao == filtro:

                print(
                    f"{aluno.nome} | "
                    f"{aluno.media} | "
                    f"{aluno.situacao}"
                )

                encontrou = True

        if encontrou == False:
            print("Nenhum aluno encontrado.")

        print("=" * 55)


#função de filtrar os alunos por situação

    def filtrar_alunos(self):

        print("=== FILTRAR ALUNOS ===")
        print("1 - Mostrar todos os alunos")
        print("2 - Mostrar aprovados")
        print("3 - Mostrar alunos em recuperação")
        print("4 - Mostrar reprovados")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            self.listar_alunos("Todos")

        elif opcao == "2":
            self.listar_alunos("Aprovado")

        elif opcao == "3":
            self.listar_alunos("Recuperação")

        elif opcao == "4":
            self.listar_alunos("Reprovado")

        else:
            print("Opção inválida.")


#função de salvar os alunos em um arquivo

    def salvar_alunos(self):

        arquivo = input("Digite o nome do arquivo para salvar: ")

        with open(arquivo, "w", encoding="utf-8") as f:

            for aluno in self.alunos_ce42:

                f.write(
                    f"{aluno.nome},{aluno.media},{aluno.situacao}\n"
                )

        print("Alunos salvos com sucesso.")


#função de carregar os alunos de um arquivo

    def carregar_alunos(self):

        arquivo = input("Digite o nome do arquivo para carregar: ")

        with open(arquivo, "r", encoding="utf-8") as f:

            quantidade = 0

            for linha in f:

                dados = linha.strip().rsplit(",", 2)

                if len(dados) == 3:

                    nome, media, situacao = dados

                    media = float(media)

                    aluno = Aluno(nome, media)

                    self.alunos_ce42.append(aluno)

                    quantidade += 1

        print(f"{quantidade} aluno(s) carregado(s).")


#criamos a escola

escola = EscolaCE42()


#criamos o menu principal

def menu():

    while True:

        print("=== Cadastro Escolar CE-42 ===")
        print("1 - Matricular aluno")
        print("2 - Editar aluno")
        print("3 - Excluir aluno")
        print("4 - Listar alunos")
        print("5 - Filtrar alunos")
        print("6 - Salvar alunos")
        print("7 - Carregar alunos")
        print("8 - Sair")

        opcao = input("Digite a opção desejada: ")

        if opcao == "1":
            escola.matricular()

        elif opcao == "2":
            escola.editar_aluno()

        elif opcao == "3":
            escola.excluir_aluno()

        elif opcao == "4":
            escola.listar_alunos()

        elif opcao == "5":
            escola.filtrar_alunos()

        elif opcao == "6":
            escola.salvar_alunos()

        elif opcao == "7":
            escola.carregar_alunos()

        elif opcao == "8":
            print("Encerrando o sistema...")
            break

        else:
            print("Opção inválida!")


#executando o programa

menu()
