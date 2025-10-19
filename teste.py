import pygame as pg
import time as t
# inicializar o jogo e suas variaveis
pg.init()

tamanho_tela = (800, 800)
tela = pg.display.set_mode(tamanho_tela)
pg.display.set_caption("Break Breaker")

#variaveis normais
tamanho_bola = 15
tamamho_jogador = 100

qtd_blocos_por_linha = 8
qtd_linha_de_blocos = 5
qtd_total_blocos = qtd_blocos_por_linha * qtd_linha_de_blocos

# criando um elemento  do pygame
bola = pg.Rect(50, 500, tamanho_bola, tamanho_bola) # e' um objeto de uma classe do pygame, precisa de (x, y, largura, altura)
jogador = pg.Rect(0, 750, tamamho_jogador, 15)


def criar_os_blocos(qtd_blocos_por_linha, qtd_linha_de_blocos):
    blocos = []

    largura_tela = tamanho_tela[0] 
    altura_tela = tamanho_tela[1] 
    distancia_entre_os_blocos = 5
    largura_bloco = largura_tela / 8 - distancia_entre_os_blocos
    altura_bloco = 15
    distancia_entre_os_blocos = altura_bloco+ 10
    print(altura_bloco)

    for j in range(qtd_linha_de_blocos):
        for i in range(qtd_blocos_por_linha): # 8
            bloco = pg.Rect(i*(largura_bloco + distancia_entre_os_blocos), j* distancia_entre_os_blocos, largura_bloco, altura_bloco)            
            blocos.append(bloco)

      
    return blocos

cores = {
    "branca" : (255,255,255),
    "preto": (0, 0, 0),
    "amarela": (255, 255 , 0),
    "vermelho": (255, 0 , 0),
    "azul": (0, 0, 255),
    "verde": (0, 255, 0),
}

fim_de_jogo = False
pontuacao = 0
movimento_da_bola = [1, -1]

# criar oque o jogo vai fazer e quais suas regras
def movimentar_jogador(evento):
    if evento.type == pg.KEYDOWN:
        if evento.key == pg.K_RIGHT:
            if jogador.x + tamamho_jogador < tamanho_tela[0]:
                jogador.x += 1
        if evento.key == pg.K_LEFT:
            if jogador.x > 0:
                jogador.x -= 1         
def movimentar_bola(bola):
    movimento = movimento_da_bola
    bola.x = bola.x + movimento[0]
    bola.y = bola.y + movimento[1]
    
    if bola.x <= 0:
        movimento[0] = - movimento[0]
    if bola.y <= 0:
        movimento[1] = - movimento[1]
        
    if bola.x + tamanho_bola >= tamanho_tela[0]:
        movimento[0] = - movimento[0]
    if bola.y + tamanho_bola >= tamanho_tela[1]:
        movimento = None



    if jogador.collidepoint(bola.x, bola.y):
        movimento[1] = - movimento[1]

    for bloco in blocos:
        if bloco.collidepoint(bola.x, bola.y):
            blocos.remove(bloco)
            movimento[1] = - movimento[1]


    return movimento
    

def atualizar_pontuacao(pontuacao):
    fonte = pg.font.Font(None, 30)
    texto = fonte.render(f"Pontuacao: {pontuacao}", 1, cores["amarela"])
    tela.blit(texto, (0, 780))
    if pontuacao >= qtd_total_blocos:
        return True
    else:
        return False



# desenhar as coisas na tela
def criar_inicio_jogo():
    tela.fill(cores["preto"])
    pg.draw.rect(tela, cores["azul"], jogador)
    pg.draw.rect(tela, cores["branca"], bola)

def desenhar_blocos(blocos):
    for bloco in blocos:
            pg.draw.rect(tela, cores["verde"], bloco)



blocos = criar_os_blocos(qtd_blocos_por_linha, qtd_linha_de_blocos)

t.sleep(10)
# definir um loop e um fim
while not fim_de_jogo:
    criar_inicio_jogo()
    desenhar_blocos(blocos)
    fim_de_jogo = atualizar_pontuacao(qtd_total_blocos - len(blocos))
    for evento in pg.event.get():
        if evento.type == pg.QUIT:
            fim_de_jogo = True
    movimentar_jogador(evento)
    movimento_bola = movimentar_bola(bola)
    if not movimento_bola:
        fim_de_jogo = True

    pg.time.wait(1)
    pg.display.flip()

pg.quit()