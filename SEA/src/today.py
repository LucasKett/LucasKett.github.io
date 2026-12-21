"""The Today page: a first page after the cover that follows the date on the device.
Everything it shows is built here from the chapter data; book.js (the block at the end) picks the day."""
import re, json, datetime

MON = {'Dec': 12, 'Jan': 1, 'Feb': 2, 'Mar': 3}

# where he sleeps from each date: (from, label, lat, lon, chapter)
STOPS = [
    ('2026-12-21', 'Hanoi', 21.03, 105.85, 0),
    ('2026-12-27', 'Ninh Binh', 20.25, 105.98, 1),
    ('2026-12-29', 'Hue', 16.46, 107.59, 2),
    ('2026-12-31', 'Hoi An', 15.88, 108.33, 2),
    ('2027-01-06', 'Da Lat', 11.94, 108.44, 3),
    ('2027-01-11', 'Saigon', 10.78, 106.70, 4),
    ('2027-01-19', 'Phnom Penh', 11.56, 104.92, 5),
    ('2027-01-21', 'Siem Reap', 13.36, 103.86, 5),
    ('2027-01-26', 'Don Det', 13.99, 105.91, 6),
    ('2027-02-01', 'Chiang Mai', 18.79, 98.99, 7),
    ('2027-02-19', 'Luang Prabang', 19.89, 102.13, 8),
    ('2027-02-21', 'Nong Khiaw', 20.57, 102.61, 8),
    ('2027-02-28', 'Dien Bien Phu', 21.39, 103.02, 9),
    ('2027-03-01', 'Sapa', 22.34, 103.84, 9),
    ('2027-03-06', 'Ha Giang', 22.82, 104.98, 10),
    ('2027-03-09', 'Hanoi', 21.03, 105.85, 11),
    ('2027-03-13', 'Singapore', 1.35, 103.82, 11),
]
FIRST, LAST = '2026-12-21', '2027-03-13'

# several stops share one chapter's list; these words say which stop an item belongs to
KEYS = {
    'Hue': ['hue', 'imperial', 'tomb', 'thien mu', 'dmz', 'vinh moc'],
    'Hoi An': ['hoi an', 'my son', 'cham', 'tailor', 'tra que', 'paddy', 'an bang'],
    'Phnom Penh': ['phnom penh', 'tuol sleng', 'killing', 'russian market', 'royal palace'],
    'Siem Reap': ['siem reap', 'angkor', 'bayon', 'ta prohm', 'banteay', 'beng mealea', 'tonle sap', 'preah khan', 'kulen'],
    'Luang Prabang': ['luang prabang', 'kuang si', 'pak ou', 'phousi', 'xieng thong', 'alms', 'taec'],
    'Nong Khiaw': ['nong khiaw', 'pha daeng', 'muang ngoi', 'nam ou'],
    'Dien Bien Phu': ['dien bien', 'a1 hill', 'de castries', 'bunker'],
    'Sapa': ['sapa', 'fansipan', 'muong hoa', 'ta van', 'giang ta chai', 'lao chai', 'homestay'],
}

# dated things on in a town: (date, stop, name, search, text, map search)
EVENTS = [
    ('2026-12-24', 'Hanoi', 'Christmas Eve at St Joseph’s Cathedral', 'St Joseph Cathedral Hanoi Christmas Eve',
     'The whole city turns up on Nha Chung street for the bells, carols and lights round the neo-Gothic cathedral. Free; Hang Ma street, a few minutes’ walk away, is hung with decorations.',
     'St Joseph Cathedral Hanoi'),
    ('2026-12-26', 'Hanoi', 'The Boxing Day Rave', 'The Boxing Day Rave Hidden Tay Ho Hanoi',
     'All-night at Hidden in Tay Ho, 21:00 to 06:00: psytrance, house, techno, drum and bass, UKG and dubstep; about £7.',
     'Hidden Tay Ho 51a Ng. 52 Tô Ngọc Vân Hanoi'),
]
NIGHTLY = {
    'Hanoi': [('Binh Minh Jazz Club', 'Binh Minh Jazz Club Hanoi', 'live jazz every night from 21:00, about £3–4', 'Binh Minh Jazz Club Hanoi')],
}


def attach(GD):
    """Hanoi's chapter lists what is on while he is there."""
    GD.WTD[0]['events'] = [('%d %s' % (int(e[0][8:]), 'Dec'), e[2], e[3], e[4], e[5]) for e in EVENTS if e[1] == 'Hanoi'] \
        + [('every night', n[0], n[1], n[2], n[3]) for n in NIGHTLY['Hanoi']]


def build(C, GD, L, auto, M, hop, pnf, baked, plates):
    def iso(day, mon):
        return '%d-%02d-%02d' % (2026 if mon == 12 else 2027, mon, int(day))

    # ---- journeys, by date
    lg = {}
    for c in C:
        for x in c['legs']:
            m = re.match(r'<b>(\d+) (\w+)</b>\s*([^:]+?→[^:]+?):', x)
            if not m or m.group(2) not in MON:
                continue
            d = iso(m.group(1), MON[m.group(2)])
            route = re.sub(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]', r'\1', m.group(3))
            route = re.sub(r'\s*\(.*?\)', '', route)
            p = [q.strip() for q in route.split('→')]
            title = p[0] + ' → ' + re.sub(r'^slow boat to ', '', p[-1])
            if (d, title) not in lg or c['frm'] == d:
                lg[(d, title)] = hop(x)
    legs = sorted([[d, t, h] for (d, t), h in lg.items()])
    tl = {d: t for d, t, h in legs}

    # ---- what to do, by stop
    it, pl, ea, you, wx = {}, {}, {}, {}, {}
    for (frm, lab, la, lo, ci) in STOPS:
        if lab in it:
            continue
        c = C[ci]
        you[lab] = L(auto(c['you']))
        wx[lab] = c['wx']
        w = GD.WTD.get(ci) or GD.WTD[0]
        ranked = w['ranked']
        keys = KEYS.get(lab)
        if keys:
            other = [k for l2, v in KEYS.items() if l2 != lab and any(s[1] == l2 and s[4] == ci for s in STOPS) for k in v]
            sel = [r for r in ranked if any(k in (r[0] + ' ' + r[1] + ' ' + r[7]).lower() for k in keys)
                   or not any(k in (r[0] + ' ' + r[1] + ' ' + r[7]).lower() for k in other)]
            if len(sel) >= 2:
                ranked = sel
        it[lab], pl[lab] = [], []
        for (nm, q, ds, wh, why, how, ev, mq, thin) in ranked:
            link = L('[[%s|%s]]' % (nm, q))
            it[lab].append('<div class="fort"><div class="it"><b>%s</b> <span>(%s)</span> <span class="mp">%s</span><p>%s</p><p>%s</p></div></div>' % (link, ds, M(mq), why, how))
            pl[lab].append('<div class="it"><b>%s</b> <span>(%s)</span> <span class="mp">%s</span><p>%s</p></div>' % (link, ds, M(mq), how))
        ea[lab] = ['<div class="it"><i>%s</i> <b>%s</b> <span>%s</span> <span class="mp">%s</span></div>' % (k, L('[[%s|%s]]' % (n, q)), t, M(q)) for (k, n, q, t) in w['eat']]
    it['Singapore'] = ['<div class="fort"><div class="it">%s</div></div>' % L(auto(C[11]['see'][-1]))]
    pl['Singapore'], ea['Singapore'] = [], []
    you['Singapore'] = 'Singapore: a long layover, long enough to leave the airport.'
    wx['Singapore'] = 'Warm and humid, with showers.'

    ev = [[d, st, '<div class="fort"><div class="it"><b>%s</b> <span class="mp">%s</span><p>%s</p></div></div>' % (L('[[%s|%s]]' % (n, q)), M(mq), t)] for (d, st, n, q, t, mq) in EVENTS]
    nl = {st: ['<div class="fort"><div class="it"><b>%s</b> <span>(%s)</span> <span class="mp">%s</span></div></div>' % (L('[[%s|%s]]' % (n, q)), t, M(mq)) for (n, q, t, mq) in v] for st, v in NIGHTLY.items()}

    stops = [[f, l, la, lo, ci, 'p%d' % pnf(ci)] for (f, l, la, lo, ci) in STOPS]
    TD = dict(first=FIRST, last=LAST, stops=stops, tl=tl, it=it, pl=pl, ea=ea, you=you, wx=wx, ev=ev, nl=nl)
    data = json.dumps(TD, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

    # ---- the page itself; the date on the device decides what fills it (book.js), the build date fills it first
    day = max(FIRST, min(LAST, baked))
    s = [x for x in STOPS if x[0] <= day][-1]
    dn = (datetime.date.fromisoformat(day) - datetime.date.fromisoformat(s[0])).days
    tn = [h for (d, st, h) in ev if d == day and st == s[1]] + nl.get(s[1], [])
    first = '<p class="wxl2" id="td-wx">%s</p><h3 class="sh2">Today&rsquo;s pick</h3>%s' % (wx[s[1]], it[s[1]][dn % len(it[s[1]])] if it.get(s[1]) else '')
    first += ('<h3 class="sh2">Tonight</h3>' + ''.join(tn)) if tn else ''
    first += '<h3 class="sh2">You are here</h3><p class="about">%s</p>' % you[s[1]]
    page = ('<div class="pg" id="p4"><section class="leaf"><div class="in"><div class="frame ch2" id="tdv">'
            '<div class="run"><span>Southeast Asia</span><span>Today</span></div>'
            '<h2 class="ch-title" id="td-t">Today</h2><div class="ch-sub" id="td-s">%s &middot; day %d</div>'
            '<div id="td-pl">%s</div><div id="td-b" class="wtd">%s</div></div></div></section></div>\n') % (s[1], dn + 1, plates(s[4]), first)
    return page, data


CSS = """
.plates.yh{position:relative;margin-top:28px}.plates .yah{position:absolute;left:0;top:-22px;font:600 13px/1 var(--hand,serif);letter-spacing:.1em;font-variant:small-caps;color:#6b5236}
#tdv .ch-sub{margin-bottom:2px}
#tdv .wxl2{margin:6px 0 0;font:italic 15px/1.35 var(--hand,serif);color:#6b5236}
#tdv .nx{margin:3px 0 0;font:italic 14px/1.3 var(--hand,serif);color:#6b5236}
#tdv .fort .it p+p{margin-top:3px}
#tdv details.after{margin-top:14px}
#tdv .sh2+.hop{border-top:0;padding-top:4px}
"""
