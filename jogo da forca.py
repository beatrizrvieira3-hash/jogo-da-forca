import random


def iniciar_jogo():
    """
    Inicializa o jogo da forca.

    Escolhe uma palavra aleatória de uma lista pré-definida,
    cria a estrutura inicial da palavra com lacunas e
    inicializa o conjunto de letras já tentadas.

    Returns:
        palavra_secreta (str): Palavra escolhida aleatoriamente.
        exibicao (list): Lista com "_" representando letras não descobertas.
        letras_tentadas (set): Conjunto vazio para armazenar tentativas.
        tentativas (int): Número máximo de tentativas.
    """
    palavras = ["PYTHON", "PROGRAMACAO", "ESTRUTURA", "ALGORITMO"]
    palavra_secreta = random.choice(palavras)

    exibicao = ["_"] * len(palavra_secreta)

    # Usamos um set porque ele NÃO permite elementos repetidos
    # e possui busca mais rápida (mais eficiente que lista para esse caso)
    letras_tentadas = set()

    tentativas = 6

    return palavra_secreta, exibicao, letras_tentadas, tentativas


def processar_tentativa(letra, palavra_secreta, exibicao, letras_tentadas):
    """
    Processa a tentativa do jogador.

    Verifica se a letra já foi tentada, se está presente na palavra
    e atualiza o estado do jogo.

    Args:
        letra (str): Letra digitada pelo jogador.
        palavra_secreta (str): Palavra que deve ser adivinhada.
        exibicao (list): Estado atual da palavra com lacunas.
        letras_tentadas (set): Conjunto de letras já tentadas.

    Returns:
        acertou (bool): True se a letra estiver na palavra, False caso contrário.
        repetida (bool): True se a letra já foi tentada antes.
    """

    if letra in letras_tentadas:
        return False, True

    letras_tentadas.add(letra)

    acertou = False

    if letra in palavra_secreta:
        for i in range(len(palavra_secreta)):
            if palavra_secreta[i] == letra:
                exibicao[i] = letra
        acertou = True

    return acertou, False


def jogar():
    """
    Função principal que controla o fluxo do jogo.

    Executa o laço principal (while), exibe informações ao usuário,
    solicita entradas e verifica condições de vitória ou derrota.
    """

    palavra_secreta, exibicao, letras_tentadas, tentativas = iniciar_jogo()

    print("🎮 Bem-vindo ao jogo da forca!")

    # Loop principal do jogo
    while tentativas > 0 and "_" in exibicao:

        print("\nPalavra:", " ".join(exibicao))
        print("Letras tentadas:", ", ".join(sorted(letras_tentadas)))
        print("Tentativas restantes:", tentativas)

        letra = input("Digite uma letra: ").upper()

        acertou, repetida = processar_tentativa(
            letra, palavra_secreta, exibicao, letras_tentadas
        )

        if repetida:
            print("⚠️ Você já tentou essa letra!")
            continue

        if acertou:
            print("✅ Boa! Letra correta.")
        else:
            print("❌ Letra incorreta.")
            tentativas -= 1

    # Verificação final
    if "_" not in exibicao:
        print("\n🎉 Parabéns! Você venceu!")
        print("A palavra era:", palavra_secreta)
    else:
        print("\n💀 Você perdeu!")
        print("A palavra era:", palavra_secreta)


# Execução do jogo
if __name__ == "__main__":
    jogar()
