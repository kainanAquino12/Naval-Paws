# Descrição do jogo

O jogo conta a história de uma batalha entre a dinastia canina e o reino dos gatos. Nessa batalha naval, com desafios matemáticos, você assumirá o papel de Capitão Claw (Inspirado no jogo Claw, de 97. Jogava isso com meu pai em um computador de tubo amarelado). Seu papel é proteger uma ilha, lar de felinos civís inocentes, das garras dos Presas de Ferro: Um grupo canino que busca sobrepujar o reino dos gatos.

Há 2 jeitos de vencer:
1. Chegando na ilha primeiro que os caninos
2. Naufragando os caninos antes que eles cheguem na ilha

O labirinto é definido por correntezas e bombas que podem ser fatais. Encontre o caminho mais eficiente, ou derrote os caninos em uma batalha de inteligência.

--

# Requisitos cumpridos

1. Representação do Tabuleiro:
- O labirinto foi representado como uma matriz
- O labirinto contém:
    1. Espaços livres ("0" na matriz)
    2. Obstáculos ("1", "3", "4" na matriz)
    3. Posição inicial do jogador ([1][1])
    4. Posição de saída ([7][18])

2. Movimentação do Jogador:
- O jogador pode se mover para cima (W), baixo (S), esquerda (A), direita(D)
- O movimento é solicitado via input
- Movimentos inválidos são impedidos (Entrar na correnteza, sair do mapa)

3. Validação de Jogadas:
- O jogo impede:
    1. Sair dos limites do tabuleiro ("3")
    2. Entrar em posições bloqueadas ("1")
    3. As entradas invalidas são tratadas
- Uma mensagem é exibida por 1.5 segundo no terminal quando a jogada for invalida

4. Estado do jogo
- O programa atualiza o tabuleiro a cada iteração do loop while(True)
- A posição é atualizada de forma correta e simples somando e subtraindo valores nas posições x e y
- O jogador visualiza conforme as vidas na lateral do tabuleiro e conforme a posição do navio

5. Condição de vitória
- O jogo detecta a saída de 2 formas:
    1. Quando as vidas dos caninos chega a 0
    2. Quando os gatos chegam na ilha primeiro que os caninos
- Uma mensagem de é exibida ao derrotar os caninos ou alcançar a ilha e uma mensagem final é exibida em uma tela de vitória posterior

6. Encerramento antecipado
- O jogo permite que o jogador saia quando estiver na tela do tabuleiro digitando "sair", "q" ou "0"
- O programa é encerrado e nenhum erro aparece

--

# Regras do Jogo

- Os movimentos são informados na tela pré-jogo, de forma clara e bem definida (W/A/S/D)
- Na versão dos emojis, a representação visual é bem intuitiva. Na versão ASCII foi adicionada uma lista com para melhor entendimento de cada simbolo
- A condição de vitória é dita de forma explicita na tela pré-jogo
- As condições de falha estão implicitas de forma elegante no pré-jogo ("Cuidado com as bombas e correntezas", "Precisamos chegar primeiro na ilha")

--

# Extensões

- O jogo em si é uma releitura de um jogo de labirinto
- Adicionada uma mecânica onde, após 8 jogadas, o jogador pode disparar contra o návio dos caninos. O jogador precisa encontrar um valor numerico, vindo de uma resposta de algum problema matemático. Quando o jogador acerta, o canhoneiro consegue mirar corretamente. Como consequência, o navio dos caninos sofre dano e é atrasado por algumas jogadas.
- Sistema de vida: O jogo tem um sistema de vida, tanto por parte do jogador como do navio dos caninos. Se algum contador chegar a zero, o jogo é encerrado com vitória ou derrota.
- Obstáculo móvel como temporizador: O navio inimigo navega depressa até a ilha, quando ele chega nas exatas cordenadas da ilha, é game over.
- Casas perigosas: Bombas foram espalhadas pelo tabuleiro jogável, quando o jogar esta na mesma casa que uma bomba, é game over.
- Limite de movimentos: Se o jogador fizer o caminho perfeito, acertando pelo menos 2 respostas, o final onde os gatos chegam primeiro na ilha é acionado. Porém, se ele errar a movimentação de uma casa sequer, esse final não é mais possível, restando apenas naufragar a embarcação dos caninos.