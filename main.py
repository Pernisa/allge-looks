def jogo_da_forca():
    import random

    palavras = ['python', 'desenvolvimento', 'programacao', 'computador', 'tecnologia']
    palavra_secreta = random.choice(palavras)
    letras_acertadas = ['_'] * len(palavra_secreta)
    tentativas = 6
    letras_usadas = []

    print("Bem-vindo ao Jogo da Forca!")

    while tentativas > 0 and '_' in letras_acertadas:
        print("\nPalavra: " + ' '.join(letras_acertadas))
        print(f"Tentativas restantes: {tentativas}")
        print(f"Letras usadas: {', '.join(letras_usadas)}")

        palpite = input("Digite uma letra: ").lower()

        if len(palpite) != 1 or not palpite.isalpha():
            print("Por favor, digite apenas uma letra.")
            continue

        if palpite in letras_usadas:
            print("Você já usou essa letra. Tente outra.")
            continue

        letras_usadas.append(palpite)

        if palpite in palavra_secreta:
            for index, letra in enumerate(palavra_secreta):
                if letra == palpite:
                    letras_acertadas[index] = palpite
            print("Boa! Você acertou uma letra.")
        else:
            tentativas -= 1
            print("Letra incorreta.")

    if '_' not in letras_acertadas:
        print(f"\nParabéns! Você ganhou! A palavra era '{palavra_secreta}'.")
    else:
        print(f"\nVocê perdeu! A palavra era '{palavra_secreta}'.")


if __name__ == "__main__":
    jogo_da_forca()