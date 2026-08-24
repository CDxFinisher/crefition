import pygame
import random
import math

pygame.init()

EKRAN_G = 1200
EKRAN_Y = 800

HARITA_G = 5000
HARITA_Y = 5000

ekran = pygame.display.set_mode((EKRAN_G, EKRAN_Y))
pygame.display.set_caption("Mini AgarIO Advanced")

font = pygame.font.SysFont("arial", 24)
font2 = pygame.font.SysFont("arial", 18)

saat = pygame.time.Clock()

class Hucre:

    def __init__(self, x, y, isim, renk, bot=False):
        self.x = x
        self.y = y
        self.isim = isim
        self.renk = renk
        self.bot = bot
        self.kutle = 400
        self.hiz_x = 0
        self.hiz_y = 0

    @property
    def yaricap(self):
        return int(math.sqrt(self.kutle))

    def hareket(self, hedef_x, hedef_y):

        hiz = max(0.4, 8 - self.yaricap * 0.1)

        dx = hedef_x - self.x
        dy = hedef_y - self.y

        uzaklik = math.sqrt(dx * dx + dy * dy)

        if uzaklik > 0:
            self.x += dx / uzaklik * hiz
            self.y += dy / uzaklik * hiz

        self.x = max(0, min(HARITA_G, self.x))
        self.y = max(0, min(HARITA_Y, self.y))
        self.x += self.hiz_x
        self.y += self.hiz_y
        self.hiz_x *= 0.92
        self.hiz_y *= 0.92

oyuncu = Hucre(

    HARITA_G / 2,
    HARITA_Y / 2,
    "Efe",
    (50, 150, 255)
)
oyuncu_parcalari = [oyuncu]
botlar = []

for i in range(50):
    botlar.append(
        Hucre(
            random.randint(0, HARITA_G),
            random.randint(0, HARITA_Y),
            f"Bot{i+1}",
            (
                random.randint(50,255),
                random.randint(50,255),
                random.randint(50,255)
            ),
            True
        )
    )

yemler = []

for i in range(1000):
    yemler.append([
        random.randint(0, HARITA_G),
        random.randint(0, HARITA_Y),
        (
            random.randint(80,255),
            random.randint(80,255),
            random.randint(80,255)
        )
    ])

calisiyor = True

while calisiyor:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_SPACE:

                    yeni_parcalar = []

                    for parca in oyuncu_parcalari[:]:

                        if parca.kutle < 800:
                            continue

                        yeni_kutle = parca.kutle / 2

                        parca.kutle = yeni_kutle

                        yeni = Hucre(
                            parca.x + 50,
                            parca.y,
                            parca.isim,
                            parca.renk
                        )

                        yeni.kutle = yeni_kutle

                        yeni.hiz_x = 20

                        yeni_parcalar.append(yeni)

                        oyuncu_parcalari.extend(yeni_parcalar)
            calisiyor = False

    mx, my = pygame.mouse.get_pos()

    zoom = max(0.25, 40 / oyuncu.yaricap)

    merkez_x = sum(p.x for p in oyuncu_parcalari) / len(oyuncu_parcalari)
    merkez_y = sum(p.y for p in oyuncu_parcalari) / len(oyuncu_parcalari)

    kamera_x = merkez_x - (EKRAN_G / zoom) / 2
    kamera_y = merkez_y - (EKRAN_Y / zoom) / 2

    hedef_x = kamera_x + mx / zoom
    hedef_y = kamera_y + my / zoom

    for parca in oyuncu_parcalari:
        parca.hareket(hedef_x, hedef_y)

    oyuncu.kutle -= 0.01
    oyuncu.kutle = max(400, oyuncu.kutle)

    for bot in botlar:

        if random.randint(1, 40) == 1:
            bot.hedef_x = random.randint(0, HARITA_G)
            bot.hedef_y = random.randint(0, HARITA_Y)

        if not hasattr(bot, "hedef_x"):
            bot.hedef_x = random.randint(0, HARITA_G)
            bot.hedef_y = random.randint(0, HARITA_Y)

        bot.hareket(bot.hedef_x, bot.hedef_y)

        bot.kutle -= 0.005
        bot.kutle = max(400, bot.kutle)

    tum_hucreler = oyuncu_parcalari + botlar

    for hucre in tum_hucreler:

        for yem in yemler[:]:

            mesafe = math.sqrt(
                (hucre.x - yem[0])**2 +
                (hucre.y - yem[1])**2
            )

            if mesafe < hucre.yaricap:

                hucre.kutle += 8

                yemler.remove(yem)

                yemler.append([
                    random.randint(0, HARITA_G),
                    random.randint(0, HARITA_Y),
                    (
                        random.randint(80,255),
                        random.randint(80,255),
                        random.randint(80,255)
                    )
                ])

    ekran.fill((245,245,245))

    izgara = 100

    for x in range(0, HARITA_G, izgara):

        sx = int((x - kamera_x) * zoom)

        pygame.draw.line(
            ekran,
            (220,220,220),
            (sx,0),
            (sx,EKRAN_Y)
        )

    for y in range(0, HARITA_Y, izgara):

        sy = int((y - kamera_y) * zoom)

        pygame.draw.line(
            ekran,
            (220,220,220),
            (0,sy),
            (EKRAN_G,sy)
        )

    for yem in yemler:

        sx = int((yem[0] - kamera_x) * zoom)
        sy = int((yem[1] - kamera_y) * zoom)

        if -20 < sx < EKRAN_G+20 and -20 < sy < EKRAN_Y+20:

            pygame.draw.circle(
                ekran,
                yem[2],
                (sx, sy),
                max(2, int(4 * zoom))
            )

    for hucre in tum_hucreler:

        sx = int((hucre.x - kamera_x) * zoom)
        sy = int((hucre.y - kamera_y) * zoom)

        r = int(hucre.yaricap * zoom)

        pygame.draw.circle(
            ekran,
            hucre.renk,
            (sx, sy),
            r
        )

        isim = font2.render(
            hucre.isim,
            True,
            (0,0,0)
        )

        ekran.blit(
            isim,
            (sx - isim.get_width()//2,
             sy - isim.get_height()//2)
        )

    liderler = sorted(
        tum_hucreler,
        key=lambda h: h.kutle,
        reverse=True
    )

    pygame.draw.rect(
        ekran,
        (255,255,255),
        (950,10,230,220)
    )

    baslik = font.render(
        "Liderlik",
        True,
        (0,0,0)
    )

    ekran.blit(baslik,(1000,15))

    for i, h in enumerate(liderler[:10]):

        y = 50 + i * 18

        yazi = font2.render(
            f"{i+1}. {h.isim}",
            True,
            (0,0,0)
        )

        ekran.blit(yazi,(970,y))

    pygame.display.flip()

    saat.tick(60)

pygame.quit()