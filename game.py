import os
import time
import random
import msvcrt

mapa = [
    [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 55, 10],
    [3, 0, 0, 0, 4, 0, 0, 1, 0, 0, 4, 0, 1, 0, 1, 0, 0, 0, 0, 3, 55, 11],
    [3, 0, 1, 1, 1, 1, 0, 1, 0, 1, 1, 0, 0, 0, 1, 0, 1, 0, 1, 3, 55, 11],
    [3, 0, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 1, 0, 1, 0, 1, 4, 1, 3, 55, 11],
    [3, 0, 0, 0, 1, 1, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 0, 1, 3, 55, 12],
    [3, 1, 0, 0, 0, 0, 0, 0, 4, 1, 1, 1, 1, 0, 1, 0, 0, 0, 1, 3],
    [3, 1, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 0, 0, 3],
    [3, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 2, 3],
    [3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 5, 0, 5, 0, 3],
    [3, 0, 5, 0, 0, 0, 0, 5, 0, 0, 0, 5, 0, 0, 0, 0, 5, 5, 0, 3],
    [3, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 0, 0, 5, 0, 5, 0, 0, 0, 3, 55, 18],
    [3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 3, 55, 19],
    [3, 0, 0, 0, 0, 0, 5, 0, 0, 0, 5, 0, 0, 0, 0, 5, 0, 5, 0, 3, 55, 19],
    [3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0, 5, 0, 0, 0, 5, 3, 55, 19],
    [3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 3, 55, 20]
]


movimentos = 0
jogador = [1, 1]
cachorros = [11, 1]
ilha = [7, 18]
nivel = 1
vida_cachorros = 3
vida_gatos = 3
atordoado = False
contador_atordoamento = 0


perguntas_1 = [
    "Quanto é a raiz quadrada de 64?",
    "Quanto é 2 elevado a 0?",
    "Qual a área de um quadrado de lado 4 cm?",
    "Quanto é 15 por cento de 200?",
    "Quantos lados possui um hexágono?"
]

perguntas_2 = [
    "Quanto é 2⁵?",
    "Quanto é 7² - 15?",
    "Qual a área de um triângulo de base 10 cm e altura 5 cm?",
    "Qual o MMC entre 12 e 18?",
    "Qual a hipotenusa de um triângulo com catetos 6 e 8?"
]

perguntas_3 = [
    "Qual é a derivada de x²?",
    "Quanto vale o seno de 30°?",
    "Qual a integral de 1?",
    "Quanto é 0!?",
    "Qual a área de um círculo de raio 5 cm? (Use π ≈ 3.14)"
]

def input_com_timer():
    while msvcrt.kbhit():
        msvcrt.getwch()
    inicio = time.time()
    limite = 15
    tentativa = ""
    while True:
        restante = int(limite - (time.time() - inicio))
        if restante <= 0:
            break
        print(f"\rSua resposta: [{restante}s] {tentativa}", end="", flush=True)
        if msvcrt.kbhit():
            char = msvcrt.getwch()
            if char == "\r":
                break
            elif char == "\x08":
                tentativa = tentativa[:-1]
            else:
                tentativa += char
        else:
            time.sleep(0.05)
    print()
    return tentativa.strip()

def fazer_pergunta():
    global vida_cachorros, nivel, atordoado
    sorteio = random.randint(0, 4)

    if nivel == 1:
        print(perguntas_1[sorteio])
        tentativa = input_com_timer()
        if sorteio == 0:
            correta = tentativa == "8"
        elif sorteio == 1:
            correta = tentativa == "1"
        elif sorteio == 2:
            correta = tentativa == "16"
        elif sorteio == 3:
            correta = tentativa == "30"
        elif sorteio == 4:
            correta = tentativa == "6"

    elif nivel == 2:
        print(perguntas_2[sorteio])
        tentativa = input_com_timer()
        if sorteio == 0:
            correta = tentativa == "32"
        elif sorteio == 1:
            correta = tentativa == "34"
        elif sorteio == 2:
            correta = tentativa == "25"
        elif sorteio == 3:
            correta = tentativa == "36"
        elif sorteio == 4:
            correta = tentativa == "10"

    else:
        print(perguntas_3[sorteio])
        tentativa = input_com_timer()
        if sorteio == 0:
            correta = tentativa == "2x"
        elif sorteio == 1:
            correta = tentativa == "0.5"
        elif sorteio == 2:
            correta = tentativa == "x"
        elif sorteio == 3:
            correta = tentativa == "1"
        elif sorteio == 4:
            correta = tentativa == "78.5"

    if correta:
        caixa_texto("\033[1mPRIMEIRO-OFICIAL:\033[0m ISSO! ACERTAMOS EM CHEIO!\n\n- A tripulação felina vibra no convés")
        input("\n\nPressione Enter para continuar...")
        vida_cachorros -= 1
        nivel += 1
        atordoado = True
        if vida_cachorros == 0:
            desenhar_mapa()
            caixa_texto("\033[1mPRIMEIRO-OFICIAL:\033[0m CONSEGUIMOS! A DINASTIA CANINA FOI DERROTADA!")
            input("\n\nPressione Enter para continuar...")
            limpar_terminal()
            caixa_texto("\033[1mPARABÉNS, VOCÊ VENCEU!\033[0m\n\n- A tripulação felina comemora a vitória no convés do navio, enquanto os caninos se retiram derrotados para o horizonte.\n- Nesse dia, a força bruta dos cães foi superada pelo poder da matematica!\n- A ilha permanece segura, protegida pela inteligência e coragem dos gatos.")
            input("\n\nPressione Enter para sair...")
            exit()
    else:
        caixa_texto("\033[1mPRIMEIRO-OFICIAL:\033[0m DROGA! ERRAMOS POR POUCO!")
        input("\n\nPressione Enter para continuar...")

def digitar(texto, velocidade=0.04, skippavel=True):
    for i, letra in enumerate(texto):
        print(letra, end="", flush=True)
        if skippavel and msvcrt.kbhit():
            msvcrt.getwch()
            print(texto[i + 1:], end="", flush=True)
            break
        time.sleep(velocidade)
    print()

def caixa_texto(texto, skippavel=True):
    print("\n+--------------------------------------+\n")
    digitar(texto, skippavel=skippavel)
    print("\n+--------------------------------------+\n")

def limpar_terminal():
    os.system("cls" if os.name == "nt" else "clear")

def desenhar_mapa():
    limpar_terminal()

    for linha in range(len(mapa)):
        for coluna in range(len(mapa[linha])):
            if [linha, coluna] == jogador:
                print("😾", end=" ")
            elif [linha, coluna] == cachorros:
                print("🐶", end=" ")
            elif mapa[linha][coluna] == 1:
                print("🌊", end=" ")
            elif mapa[linha][coluna] == 2:
                print("🏝️ ", end=" ")
            elif mapa[linha][coluna] == 3:
                print("⬛", end=" ")
            elif mapa[linha][coluna] == 4:
                print("💣", end=" ")
            elif mapa[linha][coluna] == 5:
                print("🗻", end=" ")
            elif mapa[linha][coluna] == 20:
                print("\033[1mPresa de Ferro\033[0m", end=" ")
            elif mapa[linha][coluna] == 19:
                print("❤️", end=" ")
            elif mapa[linha][coluna] == 18:
                print("\033[1mVidas\033[0m", end=" ")
            elif mapa[linha][coluna] == 10:
                print("\033[1mGarras do Norte\033[0m", end=" ")
            elif mapa[linha][coluna] == 11:
                print("❤️", end=" ")
            elif mapa[linha][coluna] == 12:
                print("\033[1mVidas\033[0m", end=" ")
            elif mapa[linha][coluna] == 55:
                print(" ", end=" ")
            elif mapa[linha][coluna] == 15:
                print("🖤", end=" ")
            else:
                print("🟦", end=" ")
        print()


limpar_terminal()
caixa_texto("- Há muito, muito tempo, a dinastia canina vem subrepujando a raça felina\ncom sua força bruta e números superiores." \
"\n\n- Os gatos e os cães se enfrentam novamente no campo de batalha naval...\n\n- Seu nome é \033[1mCapitão Claw\033[0m, e você navega pelos Garras do Norte\n\n- É sua missão proteger a ilha com civis inocentes e derrotar os caninos, usando sua \ninteligência e astúcia para superar os desafios que surgirão!")
input("\nPressione Enter para continuar...")
limpar_terminal()
caixa_texto("\033[1mPRIMEIRO-OFICIAL:\033[0m\nCAPITÃO, OS CANINOS ESTÃO SE APROXIMANDO!\nPRECISAMOS CHEGAR PRIMEIRO NA ILHA A QUALQUER CUSTO!\nO NAVIO DELES É MUITO VELOZ E ESTAMOS EM MEIO A CORRENTEZA\nNÃO TEREMOS A MENOR CHANCE...\n\n- Use W/A/S/D para se mover pelo mapa e evitar os obstáculos.\n- Em tempos, você terá a chance de atacar os caninos com um desafio matemático.\n- Se acertar, os caninos perdem uma vida e são desacelerados. Se errar, eles continuam avançando.\n- Cuidado com as bombas e as correntezas, elas podem ser fatais!\n- O jogo é vencido ao alcancar a ilha antes dos caninos ou ao naufragar eles completamente.")
input("\n\nPressione Enter para começar a batalha...")

while True:
    if vida_cachorros == 2:
        mapa[11][21] = 15
    elif vida_cachorros == 1:
        mapa[12][21] = 15

    if vida_gatos == 2:
        mapa[1][21] = 15
    elif vida_gatos == 1:
        mapa[2][21] = 15

    desenhar_mapa()
    movimentos += 1

    comando = input("\nMover com W/A/S/D: ").lower()
    if comando not in ("w", "a", "s", "d", "sair", "q", "0"):
        print("Comando inválido! Use W/A/S/D para se mover ou 'sair' para encerrar o jogo.")
        time.sleep(1.5)
        continue

    if comando == "sair" or comando == "q" or comando == "0":
        break

    posicao_anterior = jogador[:]

    if comando == "w":
        jogador[0] -= 1
    elif comando == "s":
        jogador[0] += 1
    elif comando == "a":
        jogador[1] -= 1
    elif comando == "d":
        jogador[1] += 1

    celula = mapa[jogador[0]][jogador[1]]

    if celula == 3:
        jogador[0], jogador[1] = posicao_anterior
        desenhar_mapa()
        caixa_texto("\033[1mPRIMEIRO-OFICIAL:\033[0m NÃO PODEMOS FUGIR DA BATALHA, TEM FILHOTES E FÊMEAS NA ILHA!")
        input("\n\nPressione Enter para continuar...")
    elif celula == 2:
        desenhar_mapa()
        caixa_texto("\033[1mPRIMEIRO-OFICIAL:\033[0m CONSEGUIMOS! A DINASTIA CANINA FOI DERROTADA!")
        input("\n\nPressione Enter para continuar...")
        limpar_terminal()
        caixa_texto("\033[1mPARABÉNS, VOCÊ VENCEU!\033[0m\n\n- A tripulação felina comemora a vitória no convés do navio, enquanto os caninos se retiram derrotados para o horizonte.\n- Nesse dia, a força bruta dos cães foi superada pelo poder da matematica!\n- A ilha permanece segura, protegida pela inteligência e coragem dos gatos.")
        input("\n\nPressione Enter para sair...")
        exit()
    elif celula == 4:
        desenhar_mapa()
        caixa_texto("\033[1mPRIMEIRO-OFICIAL:\033[0m DROGA, UMA BOMBA?!\n- Um clarão e um estouro ensurdam todos no navio...\n- Sons do casco se partindo gritam a derrota do reino dos gatos.\n\nGAME OVER.")
        input("\n\nPressione Enter para sair...")
        break
    elif celula == 1:
        jogador[0], jogador[1] = posicao_anterior
        desenhar_mapa()
        caixa_texto("- O casco do navio range enquanto as ondas fortes batem...\n\033[1mPRIMEIRO-OFICIAL:\033[0m NÃO PODEMOS ENTRAR NA CORRENTEZA! SERIA O FIM...\n\n - O navio foi danificado [-1 VIDA]")
        input("\n\nPressione Enter para continuar...")
        vida_gatos -= 1
        if vida_gatos == 0:
            desenhar_mapa()
            caixa_texto("\033[1mPRIMEIRO-OFICIAL:\033[0m O NAVIO ESTÁ AFUNDANDO!\n- A tripulação felina grita em pânico enquanto o navio começa a afundar...\n\nGAME OVER.")
            input("\n\nPressione Enter para sair...")
            break

    if movimentos == 8:
        desenhar_mapa()
        caixa_texto("\033[1mCANHONEIRO:\033[0m CAPITÃO, OS CANHÕES ESTÃO PRONTOS \nQUAIS AS COORDENADAS DO INIMIGO?", skippavel=False)
        fazer_pergunta()
        movimentos = 0

    if cachorros[1] < 18 and atordoado == False:
            cachorros[1] += 1
    elif cachorros[0] > 7 and atordoado == False:
            cachorros[0] -= 1
    if cachorros == [7, 18]:
        desenhar_mapa()
        caixa_texto("\033[1mPRIMEIRO-OFICIAL:\033[0m OS CANINOS CHEGARAM NA ILHA!\nPERDEMOS ESSA BATALHA...\n\nGAME OVER.")
        input("\n\nPressione Enter para sair...")
        break
    if atordoado:    
        contador_atordoamento += 1
    if contador_atordoamento == 5:
        atordoado = False
        contador_atordoamento = 0