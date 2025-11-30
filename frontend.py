from colorama import Fore, Style, init
from backend import JogoCores

init(autoreset=True)


cores_terminal = {
    "vermelho": Fore.RED,
    "azul": Fore.BLUE,
    "verde": Fore.GREEN,
    "amarelo": Fore.YELLOW,
    "preto": Fore.BLACK,
    "branco": Fore.WHITE,
    "roxo": Fore.MAGENTA,
    "rosa": Fore.MAGENTA,
    "cinza": Fore.WHITE,
    "laranja": Fore.YELLOW
}

class InterfaceCores:
    def __init__(self):
        self.jogo = JogoCores()

    def mostrar_boas_vindas(self):
        print(Fore.CYAN + Style.BRIGHT + "\n🎨 Bem-vindo(a) ao Jogo das Cores em Espanhol! 🎨")
        print(Fore.YELLOW + "Tente traduzir corretamente as cores apresentadas.\n")

    def jogar(self):
        self.mostrar_boas_vindas()
        continuar = True

        while continuar:
            cor_espanhol = self.jogo.nova_pergunta()
            print(Fore.MAGENTA + f"Qual é a tradução de '{cor_espanhol}' em português?")
            resposta = input(Fore.WHITE + "👉 Sua resposta: ")

            if self.jogo.verificar_resposta(resposta):
                cor_pt = self.jogo.cores[cor_espanhol]
                print(cores_terminal[cor_pt] + "✅ Correto! Muito bem!")
            else:
                cor_certa = self.jogo.cores[cor_espanhol]
                print(Fore.RED + "❌ Errado!")
                print("A resposta certa era: " + cores_terminal[cor_certa] + cor_certa)

            print(Fore.CYAN + f"Pontuação atual: {self.jogo.pontuacao}\n")

            opcao = input(Fore.YELLOW + "Quer jogar novamente? (s/n): ")
            if opcao.lower() != "s":
                continuar = False

        print(Fore.BLUE + Style.BRIGHT + f"\n🎯 Jogo encerrado! Pontuação final: {self.jogo.pontuacao}\n")
