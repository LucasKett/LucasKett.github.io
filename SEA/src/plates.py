# Detailed ink line drawings (viewBox 0 0 100 100). Line work only: no hatch shading.
import math, random
R = random.Random(7)

def O(d, w=1.15): return '<path d="%s" stroke-width="%s"/>' % (d, w)
def T(d, w=.5, op=.85): return '<path d="%s" stroke-width="%s" opacity="%s"/>' % (d, w, op)
def C(cx, cy, r, w=1.0): return '<circle cx="%s" cy="%s" r="%s" stroke-width="%s"/>' % (cx, cy, r, w)
def E(cx, cy, rx, ry, w=1.0): return '<ellipse cx="%s" cy="%s" rx="%s" ry="%s" stroke-width="%s"/>' % (cx, cy, rx, ry, w)

def bricks(x0, y0, x1, y1, bh=3.2, bw=5.0, w=.38):
    s = ''
    rows = int((y1 - y0) / bh + .001)
    for r in range(rows + 1):
        s += 'M%.1f %.1fH%.1f' % (x0, y0 + r * bh, x1)
    for r in range(rows):
        x = x0 + (bw / 2 if r % 2 else 0) + (bw if not r % 2 else 0)
        while x < x1 - .5:
            s += 'M%.1f %.1fV%.1f' % (x, y0 + r * bh, y0 + (r + 1) * bh)
            x += bw
    return T(s, w)

def tiles(x0, x1, y0, y1, rows, r=2.2, w=.42):
    s = ''
    for k in range(rows):
        y = y0 + (y1 - y0) * k / max(1, rows - 1)
        x = x0 + (r if k % 2 else 0)
        while x < x1 - r * .5:
            s += 'M%.1f %.1fa%.1f %.1f 0 0 0 %.1f 0' % (x, y, r, r * .8, 2 * r) if False else 'M%.1f %.1fq%.1f %.1f %.1f 0' % (x, y, r, r * 1.1, 2 * r)
            x += 2 * r
    return T(s, w)

def ripples(x0, x1, y0, y1, n, w=.45):
    s = ''
    for k in range(n):
        y = y0 + (y1 - y0) * k / max(1, n - 1)
        a = R.uniform(x0, x0 + (x1 - x0) * .35); b = R.uniform(x0 + (x1 - x0) * .55, x1)
        L = (b - a); seg = max(2, int(L / 9))
        d = 'M%.1f %.1f' % (a, y)
        for j in range(seg):
            d += 'q%.1f %.1f %.1f 0' % (L / seg / 2, -1.2 if j % 2 == 0 else 1.2, L / seg)
        s += d
    return T(s, w)

def clump(cx, cy, rx, ry, n=11, w=1.0, leaves=True):
    pts = []
    for i in range(n):
        a = 2 * math.pi * i / n
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    d = 'M%.1f %.1f' % pts[0]
    for i in range(n):
        p1 = pts[(i + 1) % n]; pm = pts[i]
        mx, my = (pm[0] + p1[0]) / 2, (pm[1] + p1[1]) / 2
        vx, vy = mx - cx, my - cy; l = math.hypot(vx, vy) or 1
        d += 'Q%.1f %.1f %.1f %.1f' % (mx + vx / l * rx * .55, my + vy / l * ry * .55, p1[0], p1[1])
    s = O(d, w)
    if leaves:
        t = ''
        for i in range(int(n * 1.6)):
            a = R.uniform(0, 2 * math.pi); rr = R.uniform(.15, .75)
            x = cx + rx * rr * math.cos(a); y = cy + ry * rr * math.sin(a)
            t += 'M%.1f %.1fq%.1f %.1f %.1f %.1f' % (x, y, rx * .12, -ry * .12, rx * .2, ry * .04)
        s += T(t, .4)
    return s

def leaf(x, y, ang, l=14, w=4.5, lw=.9):
    a = math.radians(ang); ex = x + math.cos(a) * l; ey = y + math.sin(a) * l
    nx, ny = -math.sin(a) * w, math.cos(a) * w; mx, my = (x + ex) / 2, (y + ey) / 2
    s = O('M%.1f %.1fQ%.1f %.1f %.1f %.1fQ%.1f %.1f %.1f %.1f' % (x, y, mx + nx, my + ny, ex, ey, mx - nx, my - ny, x, y), lw)
    s += T('M%.1f %.1fL%.1f %.1f' % (x, y, ex, ey), .5)
    v = ''
    for j in range(1, 5):
        tt = j / 5; px = x + (ex - x) * tt; py = y + (ey - y) * tt
        v += 'M%.1f %.1fl%.1f %.1f M%.1f %.1fl%.1f %.1f' % (px, py, (nx * .55 + math.cos(a) * 2) * (1 - tt * .4), (ny * .55 + math.sin(a) * 2) * (1 - tt * .4), px, py, (-nx * .55 + math.cos(a) * 2) * (1 - tt * .4), (-ny * .55 + math.sin(a) * 2) * (1 - tt * .4))
    return s + T(v, .35)

def window(x, y, w, h, arch=True):
    if arch:
        s = O('M%.1f %.1fV%.1fQ%.1f %.1f %.1f %.1fQ%.1f %.1f %.1f %.1fV%.1fZ' % (x, y + h, y + w / 2, x, y - w * .1, x + w / 2, y - w * .1, x + w, y - w * .1, x + w, y + w / 2, y + h), .8)
        s += T('M%.1f %.1fV%.1f M%.1f %.1fH%.1f' % (x + w / 2, y - w * .05, y + h, x, y + h * .55, x + w), .35)
    else:
        s = O('M%.1f %.1fH%.1fV%.1fH%.1fZ' % (x, y, x + w, y + h, x), .8) + T('M%.1f %.1fV%.1f M%.1f %.1fH%.1f' % (x + w / 2, y, y + h, x, y + h / 2, x + w), .35)
    return s

def rocks(pts, n=22, L=4.0):
    """sparse rock-face marks (short strokes along the slope), not shading."""
    s = ''
    for _ in range(n):
        x, y = R.choice(pts)
        s += 'M%.1f %.1fl%.1f %.1f' % (x + R.uniform(-3, 3), y + R.uniform(-3, 3), R.uniform(1, L), R.uniform(2, L + 2))
    return T(s, .4, .7)

SK = {}
def add(k, subj, body): SK[k] = (subj, body)

# ---------- Hanoi ----------
def turtle():
    s = ''
    s += O('M8 87Q30 80 50 82Q72 80 92 87Q72 92 50 92Q28 92 8 87Z')
    s += bricks(14, 84, 86, 88, 2.1, 4.2, .3)
    # tier 1
    s += O('M30 84V68H70V84') + bricks(30, 69, 70, 84, 3.0, 5.0)
    s += O('M28 68H72', 1.0) + T('M29 66H71M30 64.5H70', .4)
    s += O('M44 84V76Q50 69 56 76V84', .9) + T('M44 80H56M50 71V84M47 73V84M53 73V84', .35)
    s += window(34, 71, 6, 9) + window(60, 71, 6, 9)
    # tier 2
    s += O('M34 66V54H66V66') + bricks(34, 55, 66, 66, 3.0, 5.0)
    s += O('M32 54H68', 1.0) + T('M33 52.5H67', .4)
    s += window(40, 57, 6, 8) + window(54, 57, 6, 8)
    # tier 3
    s += O('M38 52V43H62V52') + bricks(38, 44, 62, 52, 3.0, 5.0)
    s += window(46.5, 44.5, 7, 7)
    # roof
    s += O('M33 43L50 29L67 43Z') + O('M31 43.5H69', 1.0)
    for i in range(-6, 7):
        s += T('M%.1f 43L%.1f %.1f' % (50 + i * 2.6, 50 + i * .55, 30.5 + abs(i) * .15), .4)
    s += tiles(36, 64, 35, 41.5, 3, 1.9, .35)
    s += O('M50 29V19', 1.0) + T('M46.5 23H53.5M47.5 26.5H52.5', .5) + C(50, 17.5, 1.5, .8)
    # willow
    s += O('M12 88Q10 60 13 38Q14 30 10 22', 1.2) + O('M16 88Q15 60 17 40Q18 32 15 24', 1.0) + T('M13 60l3 -2M12 52l3 -2M13 70l3 -2', .4)
    for i, (sx, sy, ex, ey) in enumerate([(10, 22, 2, 50), (11, 24, 6, 62), (13, 22, 12, 56), (15, 22, 20, 52), (16, 24, 26, 46), (10, 24, 0, 40), (14, 26, 23, 58), (12, 24, 8, 70), (16, 26, 28, 62)]):
        s += T('M%d %dQ%.1f %.1f %d %d' % (sx, sy, (sx + ex) / 2 - 4, (sy + ey) / 2 - 8, ex, ey), .6)
        t = ''
        for j in range(1, 7):
            tt = j / 7; px = sx + (ex - sx) * tt - 2 * math.sin(tt * 3.1) ; py = sy + (ey - sy) * tt
            t += 'M%.1f %.1fl-1.2 2.2M%.1f %.1fl1.2 2.2' % (px, py, px, py)
        s += T(t, .35)
    # reeds
    for x in (88, 92, 95):
        s += T('M%d 90Q%d 76 %d 66' % (x, x + 1, x + R.choice((-2, 2, 3))), .6) + T('M%d 84l-4 -6M%d 80l4 -6' % (x, x), .45)
    s += ripples(4, 96, 94, 99, 3)
    return s
add('turtle', 'Turtle Tower, Hoàn Kiếm Lake', turtle())

def eggcoffee():
    s = E(50, 86, 42, 8, 1.1) + E(50, 85.5, 33, 5.5, .5) + E(50, 85.5, 24, 3.6, .35)
    s += O('M22 46H78Q78 80 50 82Q22 80 22 46Z') + E(50, 46, 28, 6.5, 1.1) + E(50, 46.8, 24, 5, .5)
    s += T('M30 46.5Q40 43 50 46Q60 49 70 46M34 48.5Q44 46 54 49M40 44.5Q50 43 60 45', .45)
    s += T('M26 56H74M25 62Q50 68 75 62M27 70Q50 76 73 70', .45) + T('M30 52Q50 58 70 52', .4)
    s += O('M77 52Q95 52 92 67Q89 76 74 74', 1.1) + O('M77 57Q88 57 86 66Q84 70 75 69', .7)
    for dx in (-12, 0, 12):
        s += T('M%d 38Q%d 31 %d 25Q%d 19 %d 12Q%d 8 %d 4' % (50 + dx, 44 + dx, 52 + dx, 56 + dx, 50 + dx, 46 + dx, 51 + dx), .7)
    s += O('M6 76L36 63', 1.1) + O('M6 76Q2 80 7 81Q12 79 10 75Q8 73 6 76', .9) + T('M12 72L33 64', .35)
    s += T('M12 88h6M80 88h7M30 91h5', .4)
    return s
add('eggcoffee', 'Egg coffee', eggcoffee())

def litgate():
    s = O('M6 92H94') + O('M10 88H90', 1.0) + bricks(10, 88.5, 90, 92, 1.8, 6, .3) + T('M14 92V96M50 92V96M86 92V96', .4)
    for x in (24, 68):
        s += O('M%d 88V50H%d V88' % (x, x + 8), 1.0) + T('M%d 56H%d M%d 80H%d' % (x, x + 8, x, x + 8), .4) + O('M%d 50h-1.5V48h11V50h-1.5' % x, .8) + T('M%.1f 52V86' % (x + 4), .35)
    s += O('M18 50H82V57H18Z') + T('M22 53.5H78', .4) + O('M44 50V57M56 50V57', .5)
    s += O('M44 88V66Q50 58 56 66V88', 1.0) + T('M44 66H56M50 60V88M47 62V88M53 62V88M44 72H56M44 80H56', .35)
    s += O('M6 50Q50 30 94 50L88 57H12Z') + tiles(14, 86, 44, 54, 4, 2.4, .4)
    for i in range(-5, 6): s += T('M%.1f 50L%.1f %.1f' % (50 + i * 7.5, 50 + i * 3.8, 38 + abs(i) * 1.6), .35)
    s += O('M26 33Q50 18 74 33L69 40H31Z') + tiles(32, 68, 31, 38, 3, 2.2, .4)
    s += O('M44 18Q50 8 56 18', .9) + O('M50 18V8', 1.0) + T('M46 11Q50 5 54 11', .5)
    s += O('M6 50q-2 -3 1 -5M94 50q2 -3 -1 -5M26 33q-2 -3 0 -5M74 33q2 -3 0 -5', .8)
    return s
add('litgate', 'Temple of Literature gate', litgate())

# ---------- Ninh Binh ----------
def karst():
    s = O('M0 74L10 50Q16 38 22 44Q28 48 32 60L44 74') + O('M28 74L46 36Q52 18 60 14Q68 20 74 38L98 74')
    s += rocks([(14, 56), (20, 52), (38, 56), (56, 30), (62, 40), (70, 52), (80, 62), (50, 52), (46, 60)], 34, 4)
    s += T('M52 22Q56 34 52 46M58 20Q62 30 60 44M66 28Q70 40 66 54M44 44Q48 54 44 66', .45)
    s += clump(18, 42, 7, 3.5, 7, .8) + clump(60, 14, 5, 2.4, 6, .8) + clump(34, 66, 7, 3, 7, .7)
    s += T('M0 78Q14 75 28 78T56 78T84 78T100 78M4 83Q18 80 32 83T60 83T88 83M10 88Q24 85 38 88T66 88T94 88', .45)
    s += O('M22 96Q46 99 78 90L72 84H28Z', 1.0) + T('M26 90Q48 94 74 87M30 86H70', .4)
    s += O('M44 82L50 66L56 82', .9) + T('M50 66V84M47 76L53 76', .4)
    s += O('M58 85L82 97', 1.0) + O('M82 97l3 2', .8)
    s += T('M86 74q4 -8 6 -2M10 70q-4 -6 -7 -1', .4)
    s += T('M8 20q4 -4 8 0q4 -4 8 0M68 8q4 -4 8 0q4 -4 8 0', .5)
    return s
add('karst', 'Karst peaks and a rowing boat, Tam Coc', karst())

def hangmua():
    s = O('M0 92Q16 70 36 64Q52 60 66 46T100 26') + O('M0 92H100V92')
    s += T('M2 88Q18 68 36 63M0 95Q20 76 42 70Q58 66 72 54T100 34', .5)
    for k in range(14):
        y0 = 86 - k * 3.4; x0 = 4 + k * 3.8
        s += T('M%.1f %.1fl4 -2M%.1f %.1fl3 -2' % (x0 + 20, y0 - 8 + (k % 3), x0 + 30, y0 - 14), .35)
    # stairway
    s += T('M14 84L18 80L16 76L22 72L20 69L28 66M30 64L36 62L34 59L42 56L40 53L50 50M52 48L58 46L56 43L64 40L62 37L72 34', .55)
    for k in range(14):
        s += T('M%.1f %.1fh3' % (16 + k * 4.2, 83 - k * 3.1), .5)
    s += clump(10, 80, 8, 3.6, 7, .8) + clump(46, 56, 6, 3, 7, .8) + clump(30, 70, 6, 3, 7, .8)
    s += O('M76 36V26H90V36') + O('M72 26L83 17L94 26Z', 1.0) + O('M70 26Q83 22 96 26', .7) + T('M78 36V28M83 36V28M88 36V28M72 25L83 19L92 25', .4)
    s += T('M2 40q6 -7 14 -3M22 22q6 -6 12 -2M86 12q4 -4 8 0q4 -4 8 0', .5)
    s += T('M56 20Q62 16 70 20T84 14', .4)
    return s
add('hangmua', 'Hang Mua ridge and stairway', hangmua())

# ---------- Phong Nha ----------
def _roofy(x):
    best = 60
    for (x0, y0, cx, cy, x1, y1) in ((3, 60, 3, 14, 50, 9), (50, 9, 97, 14, 97, 60)):
        for k in range(0, 101):
            t = k / 100.; X = (1-t)**2*x0 + 2*t*(1-t)*cx + t*t*x1; Y = (1-t)**2*y0 + 2*t*(1-t)*cy + t*t*y1
            if abs(X - x) < 1.2: best = min(best, Y)
    return best

def paradise():
    s = O('M3 98V60Q3 14 50 9Q97 14 97 60V98', 1.2)
    s += rocks([(8, 44), (10, 64), (14, 82), (91, 44), (88, 64), (84, 82), (22, 28), (78, 28)], 24, 4)
    # stalactites hang from the roof, each rooted on the arch
    for x, l in ((13, 16), (20, 24), (28, 18), (36, 26), (43, 14), (58, 14), (65, 28), (72, 18), (80, 24), (87, 14)):
        y0 = _roofy(x)
        s += O('M%.1f %.1fQ%.1f %.1f %.1f %.1fQ%.1f %.1f %.1f %.1f' % (x - 3, y0 - .5, x - 1.2, y0 + l * .55, x, y0 + l, x + 1.2, y0 + l * .55, x + 3, y0 - .5), .9)
        s += T('M%.1f %.1fL%.1f %.1f' % (x - .6, y0 + 3, x - .3, y0 + l - 4), .35)
    # the great column, pinched at the waist where drip met mound
    s += O('M45 10Q49 32 48.5 54Q47 78 42 98', 1.1) + O('M55 10Q51 32 51.5 54Q53 78 58 98', 1.1)
    s += T('M47 18Q50 34 50 50M50 60Q50 78 48 92', .4)
    # stalagmites, rounded like candles
    for x, h_ in ((22, 20), (31, 12), (71, 14), (80, 22)):
        s += O('M%d 98Q%d %d %d %dQ%d %d %d 98' % (x - 6, x - 4, 98 - h_ * .7, x, 98 - h_, x + 4, 98 - h_ * .7, x + 6), .9)
    # boardwalk with rail, and a walker for scale
    s += O('M5 94H95', 1.0) + T('M5 90H95M12 94V90M24 94V90M36 94V90M64 94V90M76 94V90M88 94V90', .5)
    s += C(38, 79, 1.7, .8) + O('M38 81V88M34.5 83.5L41.5 83.5M38 88L36 93M38 88L40 93', .8)
    return s
add('paradise', 'Paradise Cave, stalactites and boardwalk', paradise())

def caveboat():
    s = O('M0 66V30Q4 10 20 8Q32 8 37 28L45 35L56 33L63 22Q69 6 84 6Q98 8 100 24V66', 1.2)
    s += rocks([(6, 30), (10, 48), (18, 22), (86, 22), (92, 44), (76, 38), (28, 30), (70, 28)], 30, 4.5)
    s += T('M8 22Q14 38 10 56M17 14Q23 30 20 46M84 12Q90 28 88 46M74 18Q80 32 77 44', .45)
    s += clump(18, 10, 9, 3.4, 7, .8) + clump(84, 7, 8, 3, 7, .8) + clump(50, 34, 6, 2.4, 6, .7)
    # the cave mouth, an uneven opening with teeth along the lip
    s += O('M24 80Q22 62 30 54Q38 46 47 49Q57 44 65 53Q74 61 72 80', 1.1)
    for x in (34, 41, 55, 62):
        s += O('M%d %dl2 7l2 -7' % (x - 2, 50 + (4 if x in (34, 62) else 1)), .8)
    s += T('M30 74Q30 62 36 58M66 74Q66 62 60 58', .4)
    # long-tail boat: low hull, canopy, a seated figure and the tail shaft
    s += O('M28 87Q50 91 74 84L70 79H33Z', 1.0) + T('M34 83H69', .4)
    s += O('M42 79Q50 66 60 79', .9) + T('M46 79Q51 70 56 79', .4) + C(51, 75, 1.6, .8)
    s += O('M74 84L94 90', 1.0) + O('M94 90l3 1', .8) + T('M95 87l3 -2M95 94l3 2', .5)
    s += ripples(0, 100, 90, 100, 4) + T('M6 85q4 -2 8 0M84 80q4 -2 8 0', .4)
    s += T('M10 4q4 -4 8 0q4 -4 8 0M62 2q4 -4 8 0q4 -4 8 0', .5)
    return s
add('caveboat', 'Boat into Phong Nha Cave, Son River', caveboat())

def hcmroad():
    s = O('M0 46L12 16Q18 6 24 18L38 46', 1.15) + O('M58 42L74 10Q84 -2 92 14L100 36', 1.15)
    s += rocks([(10, 34), (18, 30), (28, 38), (66, 30), (82, 26), (92, 32)], 22, 4)
    s += T('M14 20Q18 30 16 40M22 22Q26 32 24 42M76 14Q80 24 78 34M86 16Q90 24 88 32', .45)
    s += clump(8, 47, 9, 3.6, 7, .8) + clump(94, 40, 7, 3.2, 7, .8)
    # the road, winding up and away
    s += O('M20 99Q62 88 46 72Q30 60 56 50Q70 44 62 38', 1.1) + O('M74 99Q96 88 72 74Q58 64 72 54Q80 48 70 40', 1.1)
    s += T('M47 98Q74 88 59 74Q46 62 64 53Q73 48 66 40', .5, .8)
    s += clump(12, 68, 11, 4.6, 8, .9) + clump(90, 66, 8, 3.6, 7, .8) + clump(14, 88, 9, 3.6, 7, .8)
    # a scooter with its rider on the bend
    s += C(38, 86, 3, .9) + C(53, 86, 3, .9)
    s += O('M38 86L40 79Q42 77 46 78L50 78Q53 78 53 86', .9) + O('M41 78L47 72H51L50 78', .9) + O('M50 74L54 73M54 73L55 79', .9)
    s += C(47, 64.5, 2.1, .9) + O('M47 67Q46 72 47 75', .9) + T('M47 69L53 73', .6)
    s += T('M8 14q4 -4 8 0q4 -4 8 0M44 8q4 -4 8 0q4 -4 8 0', .5)
    return s
add('hcmroad', 'Ho Chi Minh Road through the karst', hcmroad())


# ---------- Hue / Hoi An ----------
def pagoda():
    s = O('M26 94H74', 1.1) + O('M22 98H78', 1.0) + bricks(26, 94.2, 74, 98, 1.8, 5, .3)
    y = 92
    for k in range(7):
        w = 36 - k * 3.8; x0 = 50 - w / 2; x1 = 50 + w / 2; th = 8.4
        s += O('M%.1f %.1fV%.1fH%.1fV%.1f' % (x0, y, y - th, x1, y), 1.0)
        s += O('M%.1f %.1fQ%.1f %.1f %.1f %.1fL%.1f %.1fQ%.1f %.1f %.1f %.1f' % (x0 - 4.2, y - th + .6, 50, y - th - 3.6, x1 + 4.2, y - th + .6, x1 + 3, y - th + 2, 50, y - th - 1.6, x0 - 3, y - th + 2), .9)
        s += tiles(x0 - 2, x1 + 2, y - th + .4, y - th + .4, 1, 1.6, .3)
        s += window(50 - 2.2, y - th + 2.5, 4.4, 5.2, True) if k < 6 else ''
        s += T('M%.1f %.1fV%.1f M%.1f %.1fV%.1f' % (x0 + 1.5, y - .6, y - th + 1.2, x1 - 1.5, y - .6, y - th + 1.2), .45)
        y -= th
    s += O('M50 %.1fV%.1f' % (y, y - 12), 1.0) + T('M46 %.1fH54M47 %.1fH53' % (y - 7, y - 10), .5) + C(50, y - 13, 1.4, .8)
    s += T('M10 98q6 -6 12 0M78 98q6 -6 12 0M4 94l10 0', .4)
    return s
add('pagoda', 'Thiên Mụ pagoda, Hue', pagoda())

def lantern():
    s = T('M50 0V14', .9) + O('M40 14H60V21Z', .9) + O('M40 14H60', 1.0) + O('M40 14V21H60V14', 1.0) + T('M43 14V21M47 14V21M53 14V21M57 14V21', .35)
    s += O('M50 21Q10 50 50 80Q90 50 50 21Z')
    for k in range(-5, 6):
        s += T('M50 21Q%.1f 50 50 80' % (50 + k * 8.6), .45)
    for y in (32, 41, 50, 59, 68):
        dx = (30 if y in (41, 59) else 36 if y == 50 else 20 if y in (32, 68) else 25)
        s += T('M%.1f %dQ50 %.1f %.1f %d' % (50 - dx * .92, y, y + 4, 50 + dx * .92, y), .35)
    s += O('M40 80H60V87H40Z', 1.0) + T('M43 80V87M47 80V87M53 80V87M57 80V87', .35)
    for k, x in enumerate((38, 42, 46, 50, 54, 58, 62)):
        L = 12 + (k % 2) * 3 + (3 - abs(k - 3)) * 1.5
        s += T('M%d 87V%.1f' % (x, 87 + L), .6) + T('M%d %.1fl1.5 3' % (x, 87 + L - 1), .3)
    s += T('M8 52Q18 44 28 52M72 52Q82 44 92 52', .4)
    return s
add('lantern', 'Hoi An silk lantern', lantern())

def bridge():
    s = O('M2 78Q50 62 98 78') + O('M2 83Q50 67 98 83') + bricks(2, 72, 98, 84, 3, 6, .3) if False else ''
    s += O('M2 78Q50 62 98 78', 1.1) + O('M2 84Q50 68 98 84', 1.1)
    for i in range(1, 12):
        x = 2 + i * 8; y = 78 - 16 * (1 - ((x - 50) / 48) ** 2)
        s += T('M%.1f %.1fL%.1f %.1f' % (x, y + 1, x, y + 7), .35)
    s += O('M16 68Q50 36 84 68', 1.0) + O('M20 70Q50 42 80 70', .8)
    s += O('M20 66Q50 34 80 66L75 70H25Z', 1.0) + tiles(26, 74, 60, 68, 4, 2.3, .38)
    for i in range(-6, 7): s += T('M%.1f 67L%.1f %.1f' % (50 + i * 5.6, 50 + i * 2.8, 44 + abs(i) * 1.7), .35)
    s += O('M24 72V64M76 72V64M30 72V63M70 72V63', .8)
    for x in (34, 40, 46, 54, 60, 66): s += T('M%d 72V65' % x, .5)
    s += O('M22 70H78', 1.0) + T('M28 66V72M72 66V72', .4)
    s += O('M50 46V34', 1.0) + O('M45 38H55', .8) + T('M42 36Q50 30 58 36', .45)
    for x in (22, 38, 62, 78): s += T('M%d 84V96' % x, .5) + T('M%d 84l-3 5M%d 84l3 5' % (x, x), .3)
    s += ripples(2, 98, 90, 99, 4)
    return s
add('bridge', 'Japanese Covered Bridge, Hoi An', bridge())

# ---------- Da Lat ----------
def pine():
    s = O('M46 98Q45 60 48 18') + O('M54 98Q55 60 52 18')
    for y in range(24, 96, 5): s += T('M%d %dq4 2 8 0' % (47 + (96 - y) * .01, y), .35)
    for k, (y, w) in enumerate([(26, 20), (38, 30), (52, 38), (68, 44), (84, 48)]):
        for sd in (-1, 1):
            s += O('M50 %d Q%d %d %d %d' % (y, 50 + sd * w * .5, y - 5, 50 + sd * w, y + 9), 1.0)
            for j in range(1, 11):
                bx = 50 + sd * w * j / 11; by = y + 9 * (j / 11) ** 1.6 - 4 * math.sin(math.pi * j / 11)
                ln = 8 - j * .35
                s += T('M%.1f %.1fl%.1f %.1f M%.1f %.1fl%.1f %.1f M%.1f %.1fl%.1f %.1f' % (bx, by, sd * 1.5, ln, bx, by, sd * 3.5, ln * .8, bx, by, -sd * .5, ln * .9), .4)
    s += O('M50 18V6', 1.0) + T('M47 10l-3 4M53 10l3 4M46 14l-4 3M54 14l4 3M50 6l0 -3', .45)
    s += C(30, 90, 2.4, .6) + C(70, 92, 2.4, .6) + C(24, 78, 2, .5)
    s += T('M18 99H82M26 96q6 -3 12 0M62 96q6 -3 12 0', .45)
    return s
add('pine', 'Da Lat pine', pine())

def crazy():
    s = O('M24 96Q18 74 28 58Q36 46 30 30Q36 12 52 16Q64 20 62 34Q58 46 64 56Q72 74 64 96', 1.2)
    s += O('M31 98Q26 76 34 62Q42 50 36 34Q40 20 50 22', .6)
    for y in range(30, 96, 6):
        s += T('M%.1f %dQ%d %d %d %d' % (26 + math.sin(y / 9) * 3, y, 46, y - 3 + math.sin(y / 5) * 2, 64 - math.cos(y / 9) * 3, y + 2), .4)
    s += window(41, 32, 8, 11, True) + window(34, 58, 8, 11, True) + window(50, 78, 8, 11, True) + window(44, 50, 6, 8, True)
    s += O('M60 38Q84 28 90 44Q86 58 72 54', 1.1) + O('M64 40Q80 34 85 44Q82 52 72 49', .6) + T('M70 30Q74 26 80 30M86 40l4 0', .4)
    s += O('M72 54Q84 64 76 74Q70 80 78 92', 1.1) + O('M70 54Q80 62 72 72Q66 78 72 92', .7)
    s += O('M32 17Q27 6 36 4Q45 6 42 17', 1.0) + T('M34 12Q38 8 41 13', .4)
    s += T('M12 98H94M10 94q6 -4 14 0M82 96q6 -4 12 0', .45)
    s += T('M88 20q4 -3 8 0M6 30q4 -3 8 0', .4) + C(92, 62, 3, .6) + T('M92 65V72M88 70q4 -2 8 0', .4)
    return s
add('crazy', 'Crazy House, Da Lat', crazy())

# ---------- Saigon / Mekong ----------
def moto():
    s = ''
    for cx in (24, 78):
        s += C(cx, 74, 15, 1.2) + C(cx, 74, 12, .5) + C(cx, 74, 3, .8)
        for a in range(0, 180, 20):
            r = math.radians(a)
            s += T('M%.1f %.1fL%.1f %.1f' % (cx - 12 * math.cos(r), 74 - 12 * math.sin(r), cx + 12 * math.cos(r), 74 + 12 * math.sin(r)), .3)
    s += O('M24 74L42 54H62L78 74') + O('M42 54L50 74H70L60 54', 1.0) + O('M62 54L70 38H82', 1.1) + O('M82 38V42M66 44L80 44', .9)
    s += O('M76 36q4 -4 8 -2', .8) + C(87, 44, 3.4, .8) + T('M84 42l6 -2', .4)
    s += O('M32 49H58Q62 53 57 55H34Q29 53 32 49Z') + T('M36 51H56', .35)
    s += O('M46 56H66L70 66H50Z', 1.0) + T('M50 60H66M52 64H68', .35) + O('M60 70H84Q88 70 86 73', .9)
    s += O('M3 40H31V56H3Z') + O('M5 30H29V40H5Z') + O('M7 22H25V30H7Z')
    s += T('M3 48H31M17 40V56M17 30V40M5 35H29M17 22V30', .4) + T('M5 40L31 56M5 56L31 40', .3)
    s += T('M31 48L40 54M31 56L36 56', .5)
    s += T('M2 92H98M14 95H40M60 96H90', .5)
    return s
add('moto', 'Saigon motorbike', moto())

def fruitboat():
    s = O('M2 74Q50 98 98 74L90 62H10Z') + T('M12 68H88M18 72H82M26 77H74M10 64H90', .4) + T('M8 70L92 70', .3)
    for x in range(14, 90, 8): s += T('M%d 62Q%d 66 %d 72' % (x, x + 1, x - 1), .3)
    def fruit(cx, cy, r, k):
        d = C(cx, cy, r, .9) + T('M%.1f %.1fq%.1f %.1f %.1f %.1f' % (cx - r * .7, cy - r * .2, r * .3, -r * .6, r * .8, -r * .5), .35)
        if k == 0: d += T('M%.1f %.1fl0 -%.1f M%.1f %.1fl%.1f -1.2' % (cx, cy - r, 1.5, cx, cy - r - 1.5, 2), .4)  # stem
        if k == 1: d += T('M%.1f %.1fq%.1f %.1f %.1f %.1f' % (cx - r, cy, r, r * .7, 2 * r, 0), .35)
        if k == 2: d += T('M%.1f %.1fL%.1f %.1fM%.1f %.1fL%.1f %.1f' % (cx - r * .6, cy - r * .6, cx + r * .6, cy + r * .6, cx - r * .6, cy + r * .6, cx + r * .6, cy - r * .6), .3)
        return d
    for i, (cx, cy, r, k) in enumerate([(30, 54, 8.5, 0), (46, 53, 8.5, 1), (62, 55, 8, 2), (38, 41, 8.5, 1), (54, 40, 8.5, 0), (46, 28, 8, 2), (22, 56, 6, 1), (72, 58, 6, 0)]):
        s += fruit(cx, cy, r, k)
    s += O('M80 62V14', 1.0) + O('M80 14L96 20L80 27Z', .9) + T('M84 17L92 20M84 23L90 21', .35)
    s += T('M72 26V40M68 32V46', .5) + C(72, 42, 3, .7) + C(68, 48, 3, .7)
    s += O('M10 62L18 46L28 62', .9) + T('M18 46V62M14 54H24', .4) + T('M10 62Q18 58 28 62', .4)
    s += ripples(0, 100, 88, 99, 4)
    return s
add('fruitboat', 'Mekong floating-market boat', fruitboat())

def coconut():
    s = O('M46 98Q44 66 50 34') + O('M53 98Q53 66 57 34')
    for y in range(40, 98, 5): s += T('M%.1f %dq3.5 2 7.5 0' % (46.2 - (98 - y) * .03, y), .45)
    for ang, ln in [(-165, 36), (-140, 38), (-112, 32), (-72, 32), (-42, 38), (-16, 36), (-176, 26), (4, 26)]:
        a = math.radians(ang); ex = 54 + math.cos(a) * ln; ey = 34 + math.sin(a) * ln * .55 + ln * .38
        cx = 54 + math.cos(a) * ln * .5; cy = 34 + math.sin(a) * ln * .8 - 6
        s += O('M54 34Q%.1f %.1f %.1f %.1f' % (cx, cy, ex, ey), 1.0)
        for j in range(2, 12):
            tt = j / 12.5; px = (1 - tt) ** 2 * 54 + 2 * tt * (1 - tt) * cx + tt * tt * ex; py = (1 - tt) ** 2 * 34 + 2 * tt * (1 - tt) * cy + tt * tt * ey
            ln2 = 7 * (1 - tt * .6)
            s += T('M%.1f %.1fl-1.5 %.1fM%.1f %.1fl2 %.1f' % (px, py, ln2, px, py, ln2 * .9), .38)
    for (cx, cy) in [(51, 39), (58, 40), (54, 45)]:
        s += C(cx, cy, 4.3, .9) + T('M%.1f %.1fq2 -2 4 0' % (cx - 2, cy), .3)
    s += T('M26 99H80M30 96q6 -3 12 0M62 96q6 -3 12 0', .45)
    s += O('M70 90Q76 80 82 90', .7) + T('M76 90V84', .4)
    return s
add('coconut', 'Coconut palm, Ben Tre', coconut())

# ---------- Cambodia ----------
def tower(cx, w, top, base):
    h = base - top; s = ''
    s += O('M%.1f %.1fV%.1fQ%.1f %.1f %.1f %.1fQ%.1f %.1f %.1f %.1fV%.1f' % (cx - w / 2, base, top + h * .45, cx - w / 2, top + h * .1, cx, top, cx + w / 2, top + h * .1, cx + w / 2, top + h * .45, base), 1.0)
    for k in range(1, 6):
        yy = top + h * (.08 + k * .15)
        ww = w / 2 * (.55 + k * .09)
        s += T('M%.1f %.1fQ%.1f %.1f %.1f %.1f' % (cx - ww, yy, cx, yy - 2.4, cx + ww, yy), .45)
    s += T('M%.1f %.1fV%.1fM%.1f %.1fV%.1f' % (cx - w * .18, top + h * .12, base, cx + w * .18, top + h * .12, base), .35)
    s += O('M%.1f %.1fV%.1f' % (cx, top, top - h * .1), .7)
    return s
def angkor():
    s = O('M2 86H98V92H2Z') + bricks(2, 86.5, 98, 92, 1.8, 5, .3)
    s += O('M10 86V76H90V86', 1.0) + bricks(10, 77, 90, 86, 2.8, 4.5, .3)
    for x in range(14, 90, 8): s += O('M%d 86V80Q%d 77 %d 80V86' % (x, x + 3, x + 6), .5)
    for (cx, w, top) in [(50, 18, 18), (30, 13, 40), (70, 13, 40), (15, 9, 55), (85, 9, 55)]:
        s += tower(cx, w, top, 76)
    s += O('M36 76V70H64V76', .8) + T('M38 73H62', .35)
    s += O('M30 98H70', .8) + T('M4 96H96M10 99H40M60 99H90M12 92V96M88 92V96', .45)
    s += T('M2 50q6 -4 12 0M84 30q6 -4 12 0M60 8q4 -3 8 0q4 -3 8 0', .4)
    s += ripples(8, 92, 96, 100, 2)
    return s
add('angkor', 'Angkor Wat towers', angkor())

def bayon():
    s = O('M26 94V44Q26 16 50 10Q74 16 74 44V94') + O('M22 96H78', 1.0) + O('M18 99H82', .9)
    s += bricks(26, 80, 74, 94, 3.0, 6, .35) + T('M26 56H74M26 70H74M26 28H74', .5)
    # big face
    s += E(50, 40, 12, 14, .5) if False else ''
    s += O('M36 33Q41 28 46 33', .9) + O('M54 33Q59 28 64 33', .9)
    s += T('M37 35Q41 38 45 35M55 35Q59 38 63 35', .6)
    s += O('M50 34V50Q46 54 42 51', .9) + O('M50 50Q54 54 58 51', .9)
    s += O('M37 58Q50 68 63 58Q50 62 37 58Z', .9) + T('M40 60Q50 64 60 60M41 58H59', .4)
    s += T('M31 44H39M61 44H69M30 50H38M62 50H70', .4)
    # headdress / crown
    s += O('M30 28Q50 18 70 28', .9) + T('M34 26L36 20M42 23L43 16M50 21V13M58 23L57 16M66 26L64 20', .45)
    s += O('M44 11Q50 -1 56 11', 1.0) + T('M46 8Q50 2 54 8M50 10V3', .4)
    s += O('M26 44H74', .6)
    s += T('M12 92l8 -6M82 92l8 -6M6 98l10 0', .4)
    return s
add('bayon', 'Bayon face tower', bayon())

# ---------- Laos ----------
def hammock():
    s = O('M10 98Q6 58 14 26') + O('M18 98Q14 58 20 26') + O('M88 98Q92 58 84 26') + O('M96 98Q100 58 90 26')
    for x0, sd in ((16, 1), (88, -1)):
        for y in range(34, 96, 6):
            s += T('M%.1f %dq%.1f 2 %.1f 0' % (x0 - sd * 5 + (98 - y) * .02 * sd, y, sd * 4, sd * 8), .4)
    for sx, sd in ((17, 1), (87, -1)):
        for ang, ln in [(-160, 24), (-130, 28), (-100, 22), (-60, 22), (-30, 26), (-10, 20), (-190, 14)]:
            a = math.radians(ang if sd > 0 else 180 - ang); ex = sx + math.cos(a) * ln; ey = 26 + math.sin(a) * ln * .6 + ln * .3
            cx = sx + math.cos(a) * ln * .5; cy = 26 + math.sin(a) * ln * .7 - 4
            s += O('M%d 26Q%.1f %.1f %.1f %.1f' % (sx, cx, cy, ex, ey), .9)
            for j in range(2, 9):
                tt = j / 9.5; px = (1 - tt) ** 2 * sx + 2 * tt * (1 - tt) * cx + tt * tt * ex; py = (1 - tt) ** 2 * 26 + 2 * tt * (1 - tt) * cy + tt * tt * ey
                s += T('M%.1f %.1fl-1.2 4M%.1f %.1fl1.6 3.6' % (px, py, px, py), .35)
    s += O('M18 48Q50 90 86 48') + O('M20 52Q50 86 84 52', .6) + O('M22 56Q50 82 82 56', .5)
    for k in range(1, 13):
        x = 18 + k * 5.2; y0 = 48 + 30 * math.sin(math.pi * (x - 18) / 68) * .98 - 6
        s += T('M%.1f %.1fL%.1f %.1f' % (x, y0 + 2, x + (50 - x) * .02, y0 + 10 + (6 - abs(k - 6.5)) * .8), .35)
    s += T('M26 58Q50 74 76 58', .4)
    s += O('M34 50Q50 60 66 50', .6)
    s += T('M4 99H96M14 96l5 -3M80 96l5 -3M50 96q6 -3 12 0', .45)
    s += T('M26 36q10 6 18 0', .3)
    return s
add('hammock', 'Hammock on Don Det', hammock())

def coffee():
    s = O('M2 74Q38 62 96 26', 1.2) + O('M2 77Q38 65 96 29', .6)
    for (x, y, a, l) in [(18, 68, -118, 22), (30, 64, 70, 22), (44, 56, -122, 24), (56, 50, 62, 24), (70, 41, -125, 22), (82, 33, 60, 20), (92, 28, -80, 14)]:
        s += leaf(x, y, a, l, 6.5)
    for (cx, cy) in [(38, 64), (44, 67), (49, 62), (63, 52), (69, 55), (57, 58), (76, 46), (82, 42)]:
        s += C(cx, cy, 3.9, .9) + T('M%.1f %.1fq1.2 -1 2.4 0M%.1f %.1fl1 -2' % (cx - 1.4, cy - 1, cx - .5, cy - 3.6), .35)
    for (cx, cy) in [(22, 74), (28, 76)]:
        s += C(cx, cy, 2.2, .5) + T('M%d %dq3 -1 6 1' % (cx - 3, cy), .35)
    s += T('M26 99H74M32 96h6M60 96h8', .45)
    return s
add('coffee', 'Coffee branch, Bolaven Plateau', coffee())

def waterfall():
    s = O('M0 12H36L40 96H0') + O('M64 14H100V96H60')
    s += rocks([(8, 30), (20, 50), (10, 72), (28, 36), (30, 82), (74, 30), (88, 54), (78, 78), (92, 36), (70, 60)], 36, 5)
    s += T('M2 22L16 28L10 36L26 40M2 48L18 54L12 62L30 66M4 76L22 80L16 88', .55) + T('M66 24L82 30L76 38L94 42M70 56L88 60L82 70L98 74', .55)
    s += clump(8, 12, 9, 4, 8, .9) + clump(90, 12, 10, 4, 8, .9) + clump(24, 10, 7, 3, 7, .7)
    s += O('M36 14Q42 8 50 12Q58 8 64 14') + O('M38 18Q50 12 62 18', .5)
    for x in range(40, 62, 3): s += T('M%d 18V%d' % (x, 78 + (x % 5) * 2), .5 if x % 2 else .35)
    for x in (44, 51, 57): s += T('M%d 34V54M%d 58V70' % (x, x + 1), .9)
    for k in range(5): s += T('M%d %dq4 -3 8 0' % (38 + k * 5, 88 + k % 2), .5)
    s += O('M34 92Q50 104 66 92', .9) + T('M30 96Q50 106 70 96', .5)
    for (cx, cy, r) in [(34, 95, 3.4), (66, 97, 3.4), (44, 98, 2.6), (56, 99, 2.6), (24, 98, 2), (76, 98, 2)]: s += C(cx, cy, r, .6)
    s += T('M14 6q4 -4 8 0M70 4q4 -4 8 0', .4)
    return s
add('waterfall', 'Bolaven waterfall', waterfall())

# ---------- Thailand ----------
def gloves():
    s = O('M20 58Q10 26 40 18Q76 12 82 44Q86 64 64 72L60 88H30L26 72Z')
    s += O('M24 56Q16 32 38 24Q70 20 76 44', .5)
    s += O('M26 72H64', 1.0) + O('M30 80H58', .9) + T('M28 76H62M32 84H56', .4)
    s += T('M24 40Q40 34 48 48Q44 62 28 60', .9) + T('M28 38Q42 32 50 44', .5) + T('M30 44Q40 42 44 50', .4)
    for k in range(8): s += T('M%d %dq4 -2 8 0' % (22 + k * 6, 30 - abs(k - 3) * 1.5 + 4), .3)
    s += T('M34 24q8 -5 18 -2M62 24q8 2 12 12', .4)
    s += O('M30 88H60V98H30Z', 1.0) + T('M34 88V98M39 88V98M44 88V98M49 88V98M54 88V98', .45)
    s += T('M26 96H64', .3) + O('M30 80Q28 84 30 88M60 80Q62 84 60 88', .6)
    s += T('M10 30q4 -6 10 -4M80 16q6 -2 8 4', .4)
    return s
add('gloves', 'Muay Thai gloves', gloves())

def chedi():
    s = O('M14 94H86V88H14Z') + bricks(14, 88.4, 86, 94, 1.9, 5, .3) + O('M20 88V80H80V88') + bricks(20, 80.4, 80, 88, 2.5, 5, .3) + O('M26 80V72H74V80') + bricks(26, 72.4, 74, 80, 2.6, 5, .3)
    s += O('M32 72Q32 44 50 36Q68 44 68 72Z', 1.1)
    for k in range(1, 7): s += T('M%.1f %dQ50 %d %.1f %d' % (34 + k * .4, 72 - k * 4.6, 70 - k * 4.8, 66 - k * .4, 72 - k * 4.6), .45)
    for k in range(-3, 4): s += T('M%.1f 72Q%.1f 50 50 36' % (50 + k * 5.3, 50 + k * 3.6), .35)
    for (y, w) in [(36, 12), (30, 9), (25, 7)]:
        s += O('M%d %dH%dV%dH%dZ' % (50 - w, y, 50 + w, y - 5, 50 - w), .9) + T('M%d %.1fH%d' % (50 - w, y - 2.5, 50 + w), .35)
    s += O('M50 20V4', 1.0) + T('M46 9H54M47 14H53M48 6H52', .5) + C(50, 3, 1.2, .6)
    for x in (22, 78): s += T('M%d 94V99' % x, .5)
    s += O('M8 84Q12 72 18 66', .7) + T('M10 80l4 0M12 74l4 0', .4) + O('M92 84Q88 72 82 66', .7) + T('M90 80l-4 0M88 74l-4 0', .4)
    s += T('M2 99H98M24 4q4 -3 8 0M70 10q4 -3 8 0', .4)
    return s
add('chedi', 'Golden chedi, Doi Suthep', chedi())

def khaosoi():
    s = O('M8 48H92Q90 84 50 90Q10 84 8 48Z') + O('M8 48Q50 38 92 48Q50 58 8 48Z', 1.0)
    s += T('M12 60Q50 70 88 60M16 70Q50 80 84 70M24 80Q50 86 76 80', .45) + T('M12 54Q50 62 88 54', .35)
    s += O('M36 90H64', .8) + O('M32 93H68', .6) + T('M30 96H70', .4)
    # noodles
    for k in range(9):
        x = 18 + k * 8
        s += T('M%d 49Q%d %d %d %d Q%d %d %d 49' % (x, x + 3, 38 + (k % 3) * 2, x + 6, 46 - (k % 2) * 3, x + 9, 52, x + 14), .6)
    s += O('M34 46Q40 30 52 36Q64 30 68 46') + T('M38 42Q48 33 58 40M42 46Q52 38 62 46M40 38Q50 32 60 36', .45)
    s += O('M70 36a7 7 0 0 1 13 6a7 7 0 0 1 -13 -6', .9) + T('M76 34V44M72 38L81 42', .4)
    for (cx, cy) in [(30, 44), (84, 48)]: s += T('M%d %dq3 -3 6 0q-3 3 -6 0' % (cx, cy), .4)
    s += O('M58 34L90 4', 1.0) + O('M64 38L96 10', 1.0) + T('M70 28L88 8', .3)
    s += T('M24 28q-4 -6 0 -12q4 -6 0 -12M40 24q-4 -6 0 -12M52 20q-4 -5 0 -10', .55)
    return s
add('khaosoi', 'Khao soi', khaosoi())

# ---------- Luang Prabang / Nong Khiaw ----------
def slowboat():
    s = O('M2 76H96L84 90H16Z') + T('M6 80H92M10 84H88', .4)
    for x in range(12, 90, 8): s += T('M%d 76L%d 90' % (x, x - 1), .3)
    s += O('M12 76V54H82V76', 1.0) + O('M8 54H86', 1.1) + O('M12 54L18 46H76L82 54', 1.0)
    s += tiles(18, 76, 47, 53, 2, 2.3, .4)
    for x in (24, 38, 52, 66): s += O('M%d 58H%d V70H%d Z' % (x, x + 8, x), .8) + T('M%d 64H%d M%d 58V70' % (x, x + 8, x + 4), .35)
    s += T('M12 72H82', .5) + O('M86 76V58', .9) + O('M86 58L98 62L86 66Z', .8)
    s += O('M90 70L94 66', .6)
    for x in (22, 40, 58, 76): s += T('M%d 46V50' % x, .4)
    s += O('M2 40Q14 20 28 30Q40 16 54 28Q70 18 82 34', .9) if False else ''
    s += T('M0 96Q12 92 24 96T48 96T72 96T96 96M6 99Q18 96 30 99T54 99T78 99', .45)
    s += O('M0 34Q12 18 26 28Q38 14 52 26Q66 16 80 30Q92 22 100 30', 1.0)
    s += clump(14, 28, 10, 5, 7, .7) + clump(46, 24, 11, 5, 7, .7) + clump(78, 28, 11, 5, 7, .7)
    return s
add('slowboat', 'Slow boat on the Mekong', slowboat())

def namou():
    s = O('M0 98V18Q6 6 20 12L38 40L44 98', 1.2) + O('M56 98L62 36L80 6Q94 4 100 26V98', 1.2)
    s += rocks([(6, 30), (14, 52), (24, 44), (10, 76), (32, 70), (36, 52), (70, 30), (88, 42), (78, 60), (90, 76), (68, 78)], 44, 5)
    s += T('M8 24Q14 38 10 54M18 20Q24 36 20 52M70 22Q76 36 72 52M86 14Q92 28 88 44', .45)
    s += clump(14, 12, 9, 3.6, 7, .8) + clump(80, 8, 8, 3.2, 7, .8) + clump(40, 44, 5, 2.6, 6, .7) + clump(60, 40, 5, 2.6, 6, .7)
    s += O('M26 80H74', 1.0) + O('M26 76H74', .9) + T('M26 78H74', .3)
    for x in (30, 38, 46, 54, 62, 70): s += T('M%d 76V98' % x, .6)
    s += T('M26 76L22 98M74 76L78 98', .6) + T('M32 86L68 86', .35)
    s += O('M44 92Q52 99 62 92', .9) + T('M46 92H60M50 95H58', .4)
    s += ripples(0, 100, 94, 100, 3) + T('M8 90l6 0M86 90l6 0', .4)
    return s
add('namou', 'Nam Ou cliffs, Nong Khiaw', namou())

# ---------- Sapa ----------
def terraces():
    s = ''
    for k in range(7):
        y = 92 - k * 13
        s += O('M0 %d Q24 %d 52 %d T100 %d' % (y, y - 22 + (k % 2) * 5, y - 12, y - 28), 1.0)
        s += T('M0 %d Q24 %d 52 %d T100 %d' % (y + 3, y - 18 + (k % 2) * 5, y - 8, y - 24), .4)
        for j in range(8):
            x = 6 + j * 12 + (k % 2) * 5
            yy = y - 8 - 8 * math.sin(x / 100 * math.pi * 1.2) + (k % 2) * 2
            s += T('M%.1f %.1fl0 -3M%.1f %.1fl-1.5 -2.5M%.1f %.1fl1.5 -2.5' % (x, yy + 2, x, yy + 2, x, yy + 2), .35)
    s += O('M66 38L75 29L84 38Z', 1.0) + T('M69 38V44H81V38M75 29V38', .6) + tiles(68, 82, 33, 37, 2, 1.5, .3)
    s += O('M22 64L27 55L32 64Z', .9) + T('M24 64V70H30V64', .5)
    s += T('M40 52q3 -3 6 0q3 -3 6 0', .4) + T('M10 20q4 -3 8 0q4 -3 8 0M64 10q4 -3 8 0', .45)
    s += clump(12, 58, 6, 3, 7, .7) + clump(88, 70, 6, 3, 7, .7)
    return s
add('terraces', 'Rice terraces, Sapa', terraces())

def hmong():
    s = O('M8 8H92V92H8Z') + O('M13 13H87V87H13Z', .6) + O('M17 17H83V83H17Z', .8)
    for k in range(13): s += T('M%d 11l2 -2l2 2M%d 91l2 -2l2 2' % (17 + k * 5, 17 + k * 5), .5)
    for k in range(13): s += T('M11 %dl-2 2l2 2M91 %dl2 2l-2 2' % (17 + k * 5, 17 + k * 5), .5)
    s += O('M50 22L78 50L50 78L22 50Z', 1.0) + O('M50 28L72 50L50 72L28 50Z', .6) + O('M50 36L64 50L50 64L36 50Z', .9) + O('M50 43L57 50L50 57L43 50Z', .8)
    s += C(50, 50, 2, .6) + T('M50 22V78M22 50H78', .4)
    for (x, y) in [(26, 26), (74, 26), (26, 74), (74, 74)]:
        s += O('M%d %dl8 0l0 8l-8 0z' % (x - 4, y - 4), .7) + T('M%d %dl8 8M%d %dl8 -8' % (x - 4, y - 4, x - 4, y + 4), .4) + C(x, y, 1.2, .5)
    s += T('M22 38l8 0M22 42l8 0M70 38l8 0M70 42l8 0M22 58l8 0M22 62l8 0M70 58l8 0M70 62l8 0', .5)
    s += T('M38 22l4 4l4 -4l4 4l4 -4l4 4l4 -4M38 78l4 -4l4 4l4 -4l4 4l4 -4l4 4', .55)
    s += T('M22 38l4 4M22 62l4 -4M78 38l-4 4M78 62l-4 -4', .45)
    for k in range(5): s += T('M%d 92v5M%d 92v5' % (22 + k * 14, 22 + k * 14), .5) if False else ''
    s += T('M16 92V98M26 92V98M36 92V98M46 92V98M56 92V98M66 92V98M76 92V98M86 92V98', .5)
    return s
add('hmong', 'Hmong embroidered pattern', hmong())

def fansipan():
    s = O('M0 94L30 50L42 60L62 10L100 94', 1.2)
    s += O('M62 10L68 36L58 46L66 64L56 76', .6) + T('M62 10L70 32M66 24L74 36M72 46L66 58', .4)
    s += rocks([(70, 40), (80, 60), (86, 78), (64, 56), (50, 70), (30, 66), (20, 84), (76, 80), (46, 58), (38, 76)], 42, 5)
    s += T('M52 70Q58 60 54 50M44 62Q48 56 44 52M34 72Q38 64 34 58M24 78Q28 72 22 66', .45)
    s += O('M0 40Q8 32 20 36Q28 26 42 32Q52 26 62 36Q70 30 78 36Q82 40 74 42H0Z', .9) + T('M4 44Q20 40 34 44T66 44', .45)
    s += O('M82 30Q90 24 98 32Q92 34 88 34', .7) + T('M84 36Q92 38 98 36', .4)
    s += T('M66 8L92 40', .7) + O('M78 24h7v5h-7z', .7) + T('M66 8L63 5', .5)
    for x in (10, 22, 90): s += clump(x, 92, 6, 3, 6, .7)
    s += T('M2 98H98M10 96q6 -3 12 0', .45)
    return s
add('fansipan', 'Fansipan in cloud', fansipan())

# ---------- Ha Giang ----------
def switchback():
    s = O('M0 98L24 56Q30 46 34 40L46 12L52 8L60 20L100 98', 1.2) + O('M24 56L44 64L52 54', .5)
    road = 'M12 94Q62 84 70 76Q22 70 62 60Q36 54 56 46Q44 40 52 33Q47 27 50 20'
    s += '<path d="%s" stroke-width="3.6" opacity=".28"/>' % road
    s += '<path d="%s" stroke-width="1.1"/>' % road.replace('M12 94', 'M12 94')
    s += '<path d="%s" stroke-width=".6" stroke-dasharray="3 2.6" transform="translate(1.6 1.4)"/>' % road
    s += rocks([(70, 50), (80, 66), (88, 80), (34, 70), (22, 86), (62, 66), (44, 48), (50, 82), (40, 90)], 40, 5)
    s += T('M52 8L58 24M46 12L50 28M60 20L66 38', .45)
    s += clump(14, 80, 6, 3, 6, .7) + clump(84, 88, 6, 3, 6, .7) + clump(76, 60, 5, 2.5, 6, .7)
    s += C(72, 76, 3.4, .9) + O('M69 76l-3 -6', .8) + T('M74 74l4 -2M74 78l4 2', .4)
    s += O('M14 94h6v-5h-6z', .6) + T('M14 89l3 -3l3 3', .5)
    s += T('M30 20q6 -6 12 -2M70 10q4 -4 10 -2', .45)
    s += T('M2 98H98', .45)
    return s
add('switch', 'Ha Giang loop switchbacks', switchback())

def buckwheat():
    s = ''
    for (x0, xt, yt) in [(28, 28, 26), (52, 54, 14), (76, 80, 30)]:
        s += O('M%d 98Q%d 60 %d %d' % (x0 + 2, x0 - 2, xt, yt + 8), 1.0) + T('M%d 98Q%d 60 %d %d' % (x0 + 4, x0, xt + 2, yt + 8), .4)
        for j in range(3):
            cx = xt + (-6 + j * 6); cy = yt + 4 - (j % 2) * 4
            s += T('M%d %dQ%d %d %d %d' % (xt, yt + 8, xt + (j - 1) * 3, yt + 2, cx, cy), .5)
            for a in range(0, 360, 72):
                r = math.radians(a + j * 20);
                s += O('M%.1f %.1fq%.1f %.1f %.1f %.1fq%.1f %.1f %.1f %.1f' % (cx, cy, math.cos(r - .5) * 3.2, math.sin(r - .5) * 3.2, math.cos(r) * 4.2, math.sin(r) * 4.2, math.cos(r + .5) * 3.2, math.sin(r + .5) * 3.2, 0, 0), .6)
            s += C(cx, cy, .9, .4)
    for (x, y, sd, ang) in [(30, 80, -1, -150), (53, 70, 1, -30), (76, 78, 1, -35), (30, 62, 1, -35), (53, 52, -1, -145), (76, 58, -1, -150)]:
        s += leaf(x, y, ang, 14, 5.5)
    s += T('M16 98H92M20 94l6 -3M84 94l6 -3', .45)
    return s
add('buckwheat', 'Buckwheat flowers', buckwheat())

# ---------- Hanoi suit / flight ----------
def jacket():
    s = O('M50 3Q54 3 54 9V14', 1.0) + T('M44 14Q50 8 56 14', .5)
    s += O('M30 22L10 36L16 40L22 38L20 88H80L78 38L84 40L90 36L70 22Q60 17 50 17Q40 17 30 22Z', 1.2)
    s += O('M22 38Q26 60 24 88', .7) + O('M78 38Q74 60 76 88', .7)
    s += O('M30 22L50 56L70 22', 1.0) + O('M30 22L44 28L36 44L50 58', 1.1) + O('M70 22L56 28L64 44L50 58', 1.1)
    s += T('M33 25L45 31L38 44M67 25L55 31L62 44', .4)
    s += T('M50 58V88M47 58V88', .5) + C(50, 70, 2.1, .9) + C(50, 80, 2.1, .9)
    s += T('M48.6 69l2.8 2M48.6 71l2.8 -2M48.6 79l2.8 2M48.6 81l2.8 -2', .3)
    s += O('M26 66H40V73H26Z', .9) + O('M60 66H74V73H60Z', .9) + T('M26 68H40M60 68H74', .4)
    s += O('M31 46H39', .6) + C(36.5, 48, .8, .4) + T('M25 34Q28 46 24 60M75 34Q72 46 76 60', .4)
    s += T('M22 86H78M24 83H46M54 83H76', .4)
    s += T('M14 40l6 2M86 40l-6 2', .45)
    return s
add('jacket', 'Tailored jacket', jacket())

def plane():
    s = O('M50 2Q57 2 57 18V40L97 60V71L57 59V80L69 89V96L50 91L31 96V89L43 80V59L3 71V60L43 40V18Q43 2 50 2Z', 1.2)
    s += T('M50 6V88', .45) + T('M46 12V34M54 12V34', .4)
    for k in range(5): s += T('M%d 8Q%d 12 %d 8' % (46, 50, 54), .3) if False else ''
    s += O('M48 6Q50 3 52 6', .6) + T('M47 12H53', .4)
    for (cx, cy) in [(24, 64), (76, 64)]:
        s += E(cx, cy, 3.8, 6, .9) + T('M%d %dV%d' % (cx, cy - 6, cy + 6), .35) + E(cx, cy - 8, 3.2, 1.6, .5)
    s += T('M10 62L42 46M90 62L58 46M10 66L42 52M90 66L58 52', .4)
    for k in range(6): s += T('M%d %dl3 .6M%d %dl-3 .6' % (22 + k * 4, 62 - k * 1.6 + 2, 78 - k * 4, 62 - k * 1.6 + 2), .25)
    s += T('M40 84H60M44 87H56', .4)
    s += T('M2 98H20M80 98H98', .3)
    return s
add('plane', 'Aeroplane', plane())
