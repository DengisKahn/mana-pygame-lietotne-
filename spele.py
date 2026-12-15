

import pygame
import random

pygame.mixer.pre_init(44100, -16, 2, 512)
pygame.init()
pygame.mixer.init()

skana_klikskis = pygame.mixer.Sound("mixkit-game-ball-tap-2073.wav")
skana_karogs = pygame.mixer.Sound("mixkit-cartoon-laugh-voice-2882.wav")
skana_spradziens = pygame.mixer.Sound("mixkit-digital-sweep-effect-2631.wav")
skana_uzvara = pygame.mixer.Sound("mixkit-arabian-mystery-harp-notification-2489.wav")

saraksts=[[0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
          [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],]

saraksts_f=[[False,False,False,False,False,False,False,False,False,False,False,False,False,False,False,],
            [False,False,False,False,False,False,False,False,False,False,False,False,False,False,False,],
            [False,False,False,False,False,False,False,False,False,False,False,False,False,False,False,],
            [False,False,False,False,False,False,False,False,False,False,False,False,False,False,False,],
            [False,False,False,False,False,False,False,False,False,False,False,False,False,False,False,],
            [False,False,False,False,False,False,False,False,False,False,False,False,False,False,False,],
            [False,False,False,False,False,False,False,False,False,False,False,False,False,False,False,],
            [False,False,False,False,False,False,False,False,False,False,False,False,False,False,False,],
            [False,False,False,False,False,False,False,False,False,False,False,False,False,False,False,],
            [False,False,False,False,False,False,False,False,False,False,False,False,False,False,False,],
            [False,False,False,False,False,False,False,False,False,False,False,False,False,False,False,],
            [False,False,False,False,False,False,False,False,False,False,False,False,False,False,False,],
            [False,False,False,False,False,False,False,False,False,False,False,False,False,False,False,],
            [False,False,False,False,False,False,False,False,False,False,False,False,False,False,False,],
            [False,False,False,False,False,False,False,False,False,False,False,False,False,False,False,],]

rindas=15
kollonas=15
minu_sk=25

koordinatas=[(r,k) for r in range(rindas) for k in range(kollonas)]

minu_koordinates=random.sample(koordinatas, minu_sk)

for rinda, kollona in minu_koordinates:
    saraksts[rinda][kollona] = -1

for r in range(15):
    for k in range(15):
        if saraksts[r][k] == -1:
            continue

        minu_skaits = 0

        for blakus_rinda in [-1, 0, 1]:
            for blakus_kollona in [-1, 0, 1]:
                if blakus_rinda == 0 and blakus_kollona == 0:
                    continue

                kaimina_r = r + blakus_rinda
                kaimina_k = k + blakus_kollona

                if 0 <= kaimina_r < 15 and 0 <= kaimina_k < 15:
                    if saraksts[kaimina_r][kaimina_k] == -1:
                        minu_skaits += 1

        saraksts[r][k] = minu_skaits

def atvert_laucinu(r, k):
    if not (0 <= r < rindas and 0 <= k < kollonas):
        return

    if saraksts_f[r][k] == True or saraksts_f[r][k] == "karogs":
        return

    saraksts_f[r][k] = True

    if saraksts[r][k] == 0:
        for blakus_rinda in [-1, 0, 1]:
            for blakus_kollona in [-1, 0, 1]:
                if blakus_rinda == 0 and blakus_kollona == 0:
                    continue
                atvert_laucinu(r + blakus_rinda, k + blakus_kollona)

def uzvara():
    for r in range(rindas):
        for k in range(kollonas):
            if saraksts[r][k] != -1 and saraksts_f[r][k] != True:
                return False
    return True

def atvert_visas_minas():
    for r in range(rindas):
        for k in range(kollonas):
            if saraksts[r][k] == -1:
                saraksts_f[r][k] = True

PLATUMS = 900
AUGSTUMS = 900
LAUCINA_IZMERS = PLATUMS // kollonas

ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Minesweeper")
fonts = pygame.font.SysFont("arial", 32, bold=True)

mina_bilde = pygame.image.load("mina.png").convert()
mina_bilde = pygame.transform.scale(mina_bilde, (LAUCINA_IZMERS, LAUCINA_IZMERS))

tukss_bilde = pygame.image.load("tukss.png").convert()
tukss_bilde = pygame.transform.scale(tukss_bilde, (LAUCINA_IZMERS, LAUCINA_IZMERS))

atverta_bilde = pygame.image.load("atverta.png").convert()
atverta_bilde = pygame.transform.scale(atverta_bilde, (LAUCINA_IZMERS, LAUCINA_IZMERS))

CIPARU_BILDES = {}
for i in range(1, 9):
    bilde = pygame.image.load(f"{i}.png").convert()
    bilde = pygame.transform.scale(bilde, (LAUCINA_IZMERS, LAUCINA_IZMERS))
    CIPARU_BILDES[i] = bilde

def zimet_laukumu():
    for r in range(rindas):
        for k in range(kollonas):
            x = k * LAUCINA_IZMERS
            y = r * LAUCINA_IZMERS

            if saraksts_f[r][k] == False:
                ekrans.blit(tukss_bilde, (x, y))
            elif saraksts_f[r][k] == "karogs":
                ekrans.blit(tukss_bilde, (x, y))
                ekrans.blit(mina_bilde, (x, y))
            else:
                ekrans.blit(atverta_bilde, (x, y))

                vertiba = saraksts[r][k]
                if vertiba == -1:
                    ekrans.blit(mina_bilde, (x, y))
                elif vertiba > 0:
                    ekrans.blit(CIPARU_BILDES[vertiba], (x, y))
spele_notiek = True
spele_beigusies = False

while spele_notiek:
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            spele_notiek = False

        if notikums.type == pygame.MOUSEBUTTONDOWN and not spele_beigusies:
            pele_x, pele_y = notikums.pos
            k = pele_x // LAUCINA_IZMERS
            r = pele_y // LAUCINA_IZMERS

            if notikums.button == 1:
                if saraksts_f[r][k] == False:
                    if saraksts[r][k] == -1:
                        skana_spradziens.play()
                        atvert_visas_minas()
                        spele_beigusies = True
                        pygame.display.set_caption("Minesweeper - ZAUDĒJI!")
                    else:
                        skana_klikskis.play()
                        atvert_laucinu(r, k)
                        if uzvara():
                            skana_uzvara.play()
                            spele_beigusies = True
                            pygame.display.set_caption("Minesweeper - UZVARĒJI!")

            elif notikums.button == 3:
                if saraksts_f[r][k] == False:
                    saraksts_f[r][k] = "karogs"
                    skana_karogs.play()
                elif saraksts_f[r][k] == "karogs":
                    saraksts_f[r][k] = False
                    skana_karogs.play()

    zimet_laukumu()
    pygame.display.flip()



pygame.quit()
