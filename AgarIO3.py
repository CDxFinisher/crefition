import pygame
import random
import math

pygame.init()

EKRAN_G = 1200
EKRAN_Y = 800

HARITA_G = 2000
HARITA_Y = 2000

ekran = pygame.display.set_mode((EKRAN_G, EKRAN_Y))
pygame.display.set_caption("Mini AgarIO Advanced - High Performance Server")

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
        self.hedef_x = x
        self.hedef_y = y

    @property
    def yaricap(self):
        return int(math.sqrt(self.kutle))

    def hareket(self, h_x, h_y):
        # DÜZELTME: Minimum taban hız 0.4'ten 2.5'e yükseltildi.
        # Büyük hücreler artık çok daha esnek ve hızlı hareket edebilecek.
        hiz = max(2.5, 8 - self.yaricap * 0.05)

        dx = h_x - self.x
        dy = h_y - self.y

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


oyuncu = Hucre(HARITA_G / 2, HARITA_Y / 2, "Efe", (50, 150, 255))
oyuncu_parcalari = [oyuncu]
botlar = []

for i in range(250):
    botlar.append(
        Hucre(
            random.randint(0, HARITA_G),
            random.randint(0, HARITA_Y),
            f"Bot{i + 1}",
            (random.randint(50, 255), random.randint(50, 255), random.randint(50, 255)),
            True
        )
    )

yemler = []
for i in range(3500):
    yemler.append([
        random.randint(0, HARITA_G),
        random.randint(0, HARITA_Y),
        (random.randint(80, 255), random.randint(80, 255), random.randint(80, 255))
    ])

calisiyor = True
oyun_bitti = False

while calisiyor:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            calisiyor = False

        elif event.type == pygame.KEYDOWN and not oyun_bitti:
            if event.key == pygame.K_SPACE:
                yeni_parcalar = []
                for parca in oyuncu_parcalari[:]:
                    if parca.kutle >= 800:
                        yeni_kutle = parca.kutle / 2
                        parca.kutle = yeni_kutle

                        mx, my = pygame.mouse.get_pos()
                        merkez_x = sum(p.x for p in oyuncu_parcalari) / len(oyuncu_parcalari)
                        merkez_y = sum(p.y for p in oyuncu_parcalari) / len(oyuncu_parcalari)

                        toplam_kutle = sum(p.kutle for p in oyuncu_parcalari)
                        gecici_zoom = max(0.15, 40 / int(math.sqrt(toplam_kutle)))
                        k_x = merkez_x - (EKRAN_G / gecici_zoom) / 2
                        k_y = merkez_y - (EKRAN_Y / gecici_zoom) / 2
                        dunya_mx = k_x + mx / gecici_zoom
                        dunya_my = k_y + my / gecici_zoom

                        fırlama_dx = dunya_mx - parca.x
                        fırlama_dy = dunya_my - parca.y
                        aci = math.atan2(fırlama_dy, fırlama_dx) if (fırlama_dx != 0 or fırlama_dy != 0) else 0

                        yeni = Hucre(parca.x + math.cos(aci) * 50, parca.y + math.sin(aci) * 50, parca.isim, parca.renk)
                        yeni.kutle = yeni_kutle

                        yeni.hiz_x = math.cos(aci) * 25
                        yeni.hiz_y = math.sin(aci) * 25

                        yeni_parcalar.append(yeni)

                oyuncu_parcalari.extend(yeni_parcalar)

    if not oyun_bitti:
        mx, my = pygame.mouse.get_pos()

        toplam_kutle = sum(p.kutle for p in oyuncu_parcalari) if oyuncu_parcalari else 400
        zoom = max(0.15, 40 / int(math.sqrt(toplam_kutle)))

        merkez_x = sum(p.x for p in oyuncu_parcalari) / len(oyuncu_parcalari) if oyuncu_parcalari else HARITA_G / 2
        merkez_y = sum(p.y for p in oyuncu_parcalari) / len(oyuncu_parcalari) if oyuncu_parcalari else HARITA_Y / 2

        kamera_x = merkez_x - (EKRAN_G / zoom) / 2
        kamera_y = merkez_y - (EKRAN_Y / zoom) / 2

        hedef_x = kamera_x + mx / zoom
        hedef_y = kamera_y + my / zoom

        for parca in oyuncu_parcalari:
            parca.hareket(hedef_x, hedef_y)

        for parca in oyuncu_parcalari:
            parca.kutle -= 0.01
            parca.kutle = max(400, parca.kutle)

        for bot in botlar:
            if random.randint(1, 40) == 1:
                bot.hedef_x = random.randint(0, HARITA_G)
                bot.hedef_y = random.randint(0, HARITA_Y)

            bot.hareket(bot.hedef_x, bot.hedef_y)
            bot.kutle -= 0.005
            bot.kutle = max(400, bot.kutle)

        gorus_sol = kamera_x - 100
        gorus_sag = kamera_x + (EKRAN_G / zoom) + 100
        gorus_ust = kamera_y - 100
        gorus_alt = kamera_y + (EKRAN_Y / zoom) + 100

        tum_hucreler = oyuncu_parcalari + botlar

        for yem in yemler[:]:
            if not (gorus_sol < yem[0] < gorus_sag and gorus_ust < yem[1] < gorus_alt):
                continue

            for hucre in tum_hucreler:
                if abs(hucre.x - yem[0]) < hucre.yaricap and abs(hucre.y - yem[1]) < hucre.yaricap:
                    mesafe = math.sqrt((hucre.x - yem[0]) ** 2 + (hucre.y - yem[1]) ** 2)
                    if mesafe < hucre.yaricap:
                        hucre.kutle += 8
                        yemler.remove(yem)
                        yemler.append([
                            random.randint(0, HARITA_G),
                            random.randint(0, HARITA_Y),
                            (random.randint(80, 255), random.randint(80, 255), random.randint(80, 255))
                        ])
                        break

        for avci in tum_hucreler[:]:
            for av in tum_hucreler[:]:
                if avci == av:
                    continue

                if avci.kutle > av.kutle * 1.15:
                    if abs(avci.x - av.x) < avci.yaricap and abs(avci.y - av.y) < avci.yaricap:
                        mesafe = math.sqrt((avci.x - av.x) ** 2 + (avci.y - av.y) ** 2)

                        if mesafe < avci.yaricap:
                            avci.kutle += av.kutle * 0.8

                            if av in oyuncu_parcalari:
                                oyuncu_parcalari.remove(av)
                                if len(oyuncu_parcalari) == 0:
                                    oyun_bitti = True
                            elif av in botlar:
                                botlar.remove(av)

                            tum_hucreler = oyuncu_parcalari + botlar
                            break

    ekran.fill((245, 245, 245))

    izgara = 100
    for x in range(0, HARITA_G, izgara):
        sx = int((x - kamera_x) * zoom)
        pygame.draw.line(ekran, (220, 220, 220), (sx, 0), (sx, EKRAN_Y))

    for y in range(0, HARITA_Y, izgara):
        sy = int((y - kamera_y) * zoom)
        pygame.draw.line(ekran, (220, 220, 220), (0, sy), (EKRAN_G, sy))

    for yem in yemler:
        sx = int((yem[0] - kamera_x) * zoom)
        sy = int((yem[1] - kamera_y) * zoom)
        if -20 < sx < EKRAN_G + 20 and -20 < sy < EKRAN_Y + 20:
            pygame.draw.circle(ekran, yem[2], (sx, sy), max(2, int(4 * zoom)))

    tum_hucreler = oyuncu_parcalari + botlar
    for hucre in tum_hucreler:
        sx = int((hucre.x - kamera_x) * zoom)
        sy = int((hucre.y - kamera_y) * zoom)
        r = int(hucre.yaricap * zoom)

        if -r < sx < EKRAN_G + r and -r < sy < EKRAN_Y + r:
            pygame.draw.circle(ekran, hucre.renk, (sx, sy), max(1, r))
            isim = font2.render(hucre.isim, True, (0, 0, 0))
            ekran.blit(isim, (sx - isim.get_width() // 2, sy - isim.get_height() // 2))

    liderler = sorted(tum_hucreler, key=lambda h: h.kutle, reverse=True)
    pygame.draw.rect(ekran, (255, 255, 255), (950, 10, 230, 220))
    baslik = font.render(f"Liderlik ({len(tum_hucreler)} Aktif)", True, (0, 0, 0))
    ekran.blit(baslik, (960, 15))

    for i, h in enumerate(liderler[:10]):
        y = 50 + i * 18
        yazi = font2.render(f"{i + 1}. {h.isim} ({int(h.kutle)})", True, (0, 0, 0))
        ekran.blit(yazi, (970, y))

    if oyun_bitti:
        siyah_perde = pygame.Surface((EKRAN_G, EKRAN_Y))
        siyah_perde.set_alpha(200)
        siyah_perde.fill((0, 0, 0))
        ekran.blit(siyah_perde, (0, 0))

        go_yazi = font.render("GAME OVER", True, (255, 50, 50))
        ekran.blit(go_yazi, (EKRAN_G // 2 - go_yazi.get_width() // 2, EKRAN_Y // 2 - go_yazi.get_height() // 2))

    pygame.display.flip()
    saat.tick(60)

pygame.quit()
