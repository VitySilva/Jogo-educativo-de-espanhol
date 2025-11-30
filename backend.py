import random

class JogoCores:
    def __init__(self):
        self.cores = {
            "rojo": "vermelho",
            "azul": "azul",
            "verde": "verde",
            "amarillo": "amarelo",
            "negro": "preto",
            "blanco": "branco",
            "morado": "roxo",
            "naranja": "laranja",
            "rosa": "rosa",
            "gris": "cinza"
        }
        self.pontuacao = 0
        self.cor_atual = None

    def nova_pergunta(self):
        self.cor_atual = random.choice(list(self.cores.keys()))
        return self.cor_atual

    def verificar_resposta(self, resposta_usuario):
        resposta_certa = self.cores[self.cor_atual].lower()
        if resposta_usuario.lower().strip() == resposta_certa:
            self.pontuacao += 1
            return True
        return False
