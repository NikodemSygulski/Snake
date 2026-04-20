
import pygame
import random
import time
from Jablko import Jablko
from Kierunek import Kierunek
from Waz import Waz


SZEROKOSC_EKRANU = 800
WYSOKOSC_EKRANU = 608


tlo = pygame.Surface((SZEROKOSC_EKRANU, WYSOKOSC_EKRANU))
for i in range(25):
    for j in range(19):
        obraz = pygame.image.load('background.png')
        maska = (random.randrange(0,20), random.randrange(0,20), random.randrange(0,20))

        obraz.fill(maska, special_flags = pygame.BLEND_ADD)
        tlo.blit(obraz, (i*32,j*32))

pygame.init()

ekran = pygame.display.set_mode([SZEROKOSC_EKRANU, WYSOKOSC_EKRANU])
zegar = pygame.time.Clock()

#jablko
jablko = Jablko()
jablka = pygame.sprite.Group()
jablka.add(jablko)


#wąż
waz = Waz()
PORUSZ_WEZEM = pygame.USEREVENT + 1
pygame.time.set_timer(PORUSZ_WEZEM, 200)


pygame.display.set_caption("Snake")
gra_działa = True
while gra_działa:
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                gra_działa = False
            if event.key == pygame.K_w:
                waz.zmien_kierunek(Kierunek.GORA)
            if event.key == pygame.K_s:
                waz.zmien_kierunek(Kierunek.DOL)
            if event.key == pygame.K_a:
                waz.zmien_kierunek(Kierunek.LEWO)
            if event.key == pygame.K_d:
                waz.zmien_kierunek(Kierunek.PRAWO)

        elif event.type == PORUSZ_WEZEM:
            waz.auktualizuj()

        elif event.type == pygame.QUIT:
            gra_działa = False
    
    #sprawdzenie czy głowa jest na jabłuku
    kolizja_z_jablkiem = pygame.sprite.spritecollideany(waz, jablka)

    if kolizja_z_jablkiem != None:
        kolizja_z_jablkiem.kill()
        waz.jedz_jablko()
        jablko = Jablko()
        jablka.add(jablko)
            

    ekran.blit(tlo, (0,0))

    #rysowanie segmentu
    waz.rysuj_segmenty(ekran)

    #rysowanie węża
    ekran.blit(waz.obraz, waz.rect)

    #rysowanie jabłek
    for jablko in jablka:
        ekran.blit(jablko.obraz, jablko.rect)

    if waz.sprawdx_kolizje():
        gra_działa = False
    #wyczyszczenie ekranu
    pygame.display.flip()
#zegar 30 FPS
zegar.tick(30)


#opóźnienie 3 sekundaad
#time.sleep(3)
#zamykanie aplikacji
pygame.quit()
