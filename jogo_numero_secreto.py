# Jogo do Número Secreto - Versão Terminal (Python)
# Arquivo único para usar no GitHub / Alura

# Códigos de cores (ANSI) para deixar o jogo colorido no terminal
VERDE = "\033[92m"
VERMELHO = "\033[91m"
AMARELO = "\033[93m"
AZUL = "\033[94m"
CIANO = "\033[96m"
ROXO = "\033[95m"
RESET = "\033[0m"

# Apresentação do jogo
print(AZUL + "====================================" + RESET)
print(AZUL + "        JOGO DO NÚMERO SECRETO      " + RESET)
print(AZUL + "====================================" + RESET)

print(AMARELO + "Regras do jogo:" + RESET)
print("- Eu escolhi um número secreto.")
print("- Você terá 5 tentativas para adivinhar.")
print("- Em cada palpite, eu digo se o número é MAIOR ou MENOR.")
print("- Se acertar, o jogo acaba na hora.")
print("- Se errar todas, eu mostro qual era o número.\n")

# Número secreto escolhido por você (fixo, sem biblioteca externa)
numero_secreto = 27            # Você pode trocar esse número se quiser
maximo_tentativas = 5          # Quantidade de tentativas permitidas

# Pergunta o nome do jogador
nome_jogador = input(CIANO + "Antes de começar, qual é o seu nome? " + RESET)

print(f"\nBoa sorte, {nome_jogador}!")
print("Vamos começar...\n")

# Lista para guardar os palpites digitados
palpites = []

# Variável para saber se o jogador acertou ou não
acertou = False

# Laço de repetição para as tentativas
for tentativa in range(1, maximo_tentativas + 1):
    print(AZUL + "------------------------------------" + RESET)
    print(f"Tentativa {tentativa} de {maximo_tentativas}")

    # Lê o palpite do jogador
    palpite = int(input("Digite seu palpite: "))
    palpites.append(palpite)  # guarda o palpite na lista

    # Verifica o palpite usando condicionais
    if palpite == numero_secreto:
        print(VERDE + "\nParabéns! Você acertou o número secreto! 🎉" + RESET)
        print(VERDE + f"Você precisou de {tentativa} tentativa(s)." + RESET)
        acertou = True
        break
    elif palpite > numero_secreto:
        print(AMARELO + "Dica: o seu palpite foi MAIOR que o número secreto." + RESET)
    else:
        print(AMARELO + "Dica: o seu palpite foi MENOR que o número secreto." + RESET)

# Fim do jogo (fora do laço)
print(AZUL + "\n====================================" + RESET)
print(AZUL + "              FIM DO JOGO           " + RESET)
print(AZUL + "====================================" + RESET)

if not acertou:
    print(VERMELHO + "Suas tentativas acabaram. Você NÃO acertou o número. 😢" + RESET)
    print(VERMELHO + f"O número secreto era: {numero_secreto}." + RESET)
else:
    print(VERDE + "Muito bem, você conseguiu vencer o desafio! 👏" + RESET)

# Mostra um resumo dos palpites
print(ROXO + "\nResumo dos seus palpites:" + RESET)
print(palpites)

# Assinatura final com seu nome
print(ROXO + "\nJogo desenvolvido por:" + RESET)
print(ROXO + "Letícia Francine Moraes - 3°1" + RESET)
