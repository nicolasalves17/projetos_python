
class guerreiro:
    def __init__(self, nome):
        self.nome = nome
        self.vida = 100

    def alimentar(self):
        if self.vida >= 100:
            print("Você já está cheio de comida.")
        elif self.vida > 0:
            pratos = int(input("Digite quantos pratos de comida você vai dar ao seu guerreiro:  "))
            self.vida += (pratos * 10)
            print(f"O guerreiro viking {self.nome} comeu {pratos} pratos de comida e adquiriu mais vida.")
        else:
            print(f"Seu guerreiro viking {self.nome} morreu e você não pode mais alimentá-lo.")

    def dar_agua(self):
        if self.vida >= 100:
            print("Você já está cheio de água.")
        elif self.vida > 0:
            copos = int(input("Digite quantos copos de água você vai dar ao seu guerreiro:  "))
            self.vida += (copos * 10)
            print(f"O guerreiro viking {self.nome} bebeu {copos} copos de água e adquiriu mais vida.")
        else:
            print(f"Seu guerreiro viking {self.nome} morreu e você não pode mais dar água.")

    def lutar(self):
        if self.vida > 0:
            q_lutas = int(input("Digite quantas vezes você quer que seu guerreiro lute:  "))
            self.vida -= (q_lutas * 10)
            print(f"O guerreiro viking {self.nome} lutou {q_lutas} vezes e perdeu vida.")
        else:
            print(f"Seu guerreiro viking {self.nome} morreu e você não pode mais lutar.")

    def navegar(self):
        if self.vida > 0:
            q_dias = int(input("Digite quantos dias você quer que seu guerreiro navegue no mar:  "))
            self.vida -= (q_dias * 10)
            print(f"O guerreiro viking {self.nome} navegou {q_dias} dias e perdeu vida.")
        else:
            print(f"Seu guerreiro viking {self.nome} morreu e você não pode mais navegar.")

    def status(self):
        print(f"Nome: {self.nome}")
        print(f"Vida: {self.vida}")

        if self.vida > 0:
            print("Status: Vivo")
        else:
            print("Status: Morto")


def menu():
    print("Mini-jogo de guerreiro viking em python.")
    nome_guerreiro = input("Digite o nome do seu guerreiro: ")
    guerreiro1 = guerreiro(nome_guerreiro)
    while True:
        print("-" * 20)
        print(f"1. Alimentar {nome_guerreiro}")
        print("2. Dar água ao guerreiro.")
        print("3. Lutar com seu guerreiro e arriscar sua vida.")
        print("4. Navegar em alto mar e arriscar sua vida.")
        print("5. Status do guerreiro.")
        print("6. Sair")
        opcao = int(input("Digite uma opção do menu para seu guerreiro realizar:  "))
        print("-" * 20)
        if opcao == 1:
            guerreiro1.alimentar()
        elif opcao == 2:
            guerreiro1.dar_agua()
        elif opcao == 3:
            guerreiro1.lutar()
        elif opcao == 4:
            guerreiro1.navegar()
        elif opcao == 5:
            guerreiro1.status()
        elif opcao == 6:
            break
        else:
            print("Opção inválida.")

menu()
