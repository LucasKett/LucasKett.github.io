# -*- coding: utf-8 -*-
"""Per-place 'What to do' pages and history timelines for the Southeast Asia journal.
Data is written as plain strings; [[Name|search query]] becomes a Google search link (via L)."""
import re

L = M = gq = None
def init(_L, _M, _gq):
    global L, M, gq
    L, M, gq = _L, _M, _gq

# ---------- ink glyphs for the timelines (24x24, drawn with a pen stroke) ----------
GL = {
 'crown':  'M4 17 5 8 9 12 12 6 15 12 19 8 20 17Z M4 20H20',
 'swords': 'M5 5 19 19M19 5 5 19M4 8 8 4M20 8 16 4M4 16 8 20M20 16 16 20',
 'wall':   'M3 19V9H6V6H9V9H12V6H15V9H18V6H21V19Z M10 19V14H14V19',
 'bolt':   'M13 3 6 14H11L10 21 18 9H13Z',
 'elephant':'M6 11C6 8 8 6.5 11 6.5H15.5C18.5 6.5 20.5 8.5 20.5 12V19H18V16H13.5V19H11V16H8.5V19H6.5V14 M6 10.5C3.5 10.5 3 14.5 4.2 18 M9 9.5 9.01 9.5',
 'chedi':  'M12 3V7M9 8H15M8 11C8 9 16 9 16 11L18 18H6Z M4 20H20',
 'quake':  'M3 12H8L10 7 13 17 15 12H21M5 20H19',
 'flag':   'M6 21V4M6 5H18L15 9 18 13H6',
 'seal':   'M7 3H15L19 7V21H7Z M15 3V7H19 M10 12H16M10 16H16',
 'train':  'M6 5H18V16H6Z M6 11H18 M9 19 7 21M15 19 17 21 M3 22H21',
 'book':   'M4 5C8 4 10 5 12 7 14 5 16 4 20 5V19C16 18 14 19 12 21 10 19 8 18 4 19Z M12 7V21',
 'star':   'M12 3 14.5 9 21 9.5 16 14 17.6 20.5 12 17 6.4 20.5 8 14 3 9.5 9.5 9Z',
 'boat':   'M3 14H21L18 19H6Z M12 14V4L18 13 M12 7 7 13',
 'mount':  'M2 20 9 7 13 14 16 10 22 20Z',
 'tree':   'M3 19V12L6 10V13L9 8V19 M14 19V14L17 11L21 15V19 M2 19H22',
 'coin':   'M12 4a8 8 0 1 0 .01 0Z M9 12H15M12 9V15',
 'fire':   'M12 3C13 7 17 9 17 14A5 5 0 0 1 7 14C7 11 9 10 9 7 11 8 11 5 12 3Z',
}
def glyph(k):
    return '<svg viewBox="0 0 24 24" fill="none" stroke="#3b3734" stroke-width="1.35" stroke-linecap="round" stroke-linejoin="round"><path d="%s"/></svg>' % GL[k]

ERA_COL = ['#6f7d53', '#8a2d1a', '#a8742a', '#46525c']   # sage, rust, ochre, slate: muted, to sit on aged paper

def timeline(eras, events):
    """eras: [(label, span)], events: [(era_index, year, title, text, glyph)] in date order."""
    out = ['<div class="hist" aria-label="Timeline"><ol>']
    n = 0; cur = -1
    for e, yr, ti, tx, g in events:
        if e != cur:
            cur = e
            out.append('<li class="era" style="--ec:%s;--i:%d"><span>%s</span><em>%s</em></li>' % (ERA_COL[e % 4], n, eras[e][0], eras[e][1])); n += 1
        out.append('<li style="--ec:%s;--i:%d"><span class="y">%s</span><i class="nd">%s</i><div class="t"><b>%s</b><span>%s</span></div></li>'
                   % (ERA_COL[e % 4], n, yr.replace('–', '&ndash;'), glyph(g), ti, L(tx))); n += 1
    out.append('</ol></div>')
    return ''.join(out)

# ---------- Chiang Mai ----------
CM_ERAS = [("Mengrai's Lanna", '1262&ndash;1558'), ('Under Burma', '1558&ndash;1774'), ('Kawila and Siam', '1774&ndash;1899'), ('Modern city', '1899 on')]
CM_EVENTS = [
 (0, '1262', 'Chiang Rai', 'King Mengrai, ruler of the northern Tai, founds Chiang Rai as his capital.', 'crown'),
 (0, '1292', 'Haripunchai falls', 'He takes the Mon city of Lamphun, adding its rich farmland to his kingdom.', 'swords'),
 (0, '1296', 'The new city', 'Chiang Mai (“new city”) is founded as capital, after about five years at nearby Wiang Kum Kam on the Ping; the sacred mountain Doi Suthep helped decide the site.', 'wall'),
 (0, '1311', 'Mengrai dies', 'Tradition says lightning struck him down in the old city.', 'bolt'),
 (0, '1383', 'Doi Suthep', 'By legend a white elephant carrying a relic climbed the mountain, trumpeted three times and died there; the temple was raised on the spot.', 'elephant'),
 (0, '1441–87', 'Tilokkarat', 'The longest reign of any Lanna king, and the kingdom’s cultural high point.', 'crown'),
 (0, '1468', 'The Emerald Buddha', 'Installed in the east niche of Wat Chedi Luang, then 82 m tall.', 'chedi'),
 (0, '1545', 'The earthquake', 'The top 30 m of Chedi Luang collapses; the ruin was partly rebuilt in the 1990s with UNESCO and Japanese money.', 'quake'),
 (0, '1551', 'To Luang Prabang', 'The Emerald Buddha is carried off to Luang Prabang, a stop later on this route.', 'boat'),
 (1, '1558', 'Burmese rule', 'Toungoo armies take the city (some sources say 1556); Lanna becomes a Burmese vassal for two centuries.', 'swords'),
 (2, '1774', 'Liberated', 'Kawila, with King Taksin’s Siamese army, drives the Burmese out in December.', 'flag'),
 (2, '1776–97', 'The empty city', 'Burmese counter-attacks leave Chiang Mai abandoned for about twenty years; Kawila resettles it in 1796&ndash;97 with people from Lampang.', 'tree'),
 (2, '1899', 'Part of Siam', 'Lanna loses its last autonomy and becomes a province of Siam; the last prince of Chiang Mai died in 1939 and the title lapsed.', 'seal'),
 (3, '1921–22', 'The railway', 'The Bangkok line reaches the city through the Khun Tan tunnel; the station is dated 1 January 1922 (some sources say 1921).', 'train'),
 (3, '1964', 'A university', 'Chiang Mai University opens, the first government university outside Bangkok.', 'book'),
 (3, '2026–27', 'World Heritage bid', 'The dossier went to UNESCO on 1 February 2026; the committee is expected to decide in mid-2027.', 'star'),
]
CM_LORE = ('Chiang Mai means “new city”. King Mengrai founded it in 1296 as capital of Lanna (“a million rice fields”), the northern Tai kingdom that rivalled Sukhothai, '
           'on a plain long settled by the Lawa, below Doi Suthep, the mountain they held sacred. What survives of the brick walls and the square moat still frames the old city, '
           'and many of its great temples date from the 1300s and 1400s. Burma held it, with breaks, from 1558 to 1774; the city then lay almost empty for two decades before it was resettled, '
           'and in 1899 Lanna was folded into Siam. Muay Thai, the “art of eight limbs” descended from battlefield fighting, is a national sport and Chiang Mai’s camps are famous for it.')

# ---------- What to do pages ----------
# (name, search query, bracket description, time needed, why, practical, evidence note, thin?)
WTD = {}
WTD[7] = dict(
 sub='What to do · ranked on independent reports',
 intro='A base for outings more than a city of sights. Ordered by how strongly independent guides and forum posts back each one, with the strength of the evidence noted. Hill views tend to be clearer early in February and the smoke builds through the month, so the IQAir app the evening before is worth a look.',
 fort=('The fortnight', 'Muay Thai', [
   ('Santai Muay Thai', 'Santai Muay Thai Gym Chiang Mai', 'San Kamphaeng, about 15 min out', 'Two sessions a day Monday to Saturday, Sunday rest. Beginner-friendly in forum reviews, and busy: about 30 a session in one January 2023 report. Sells packages with a bed.'),
   ('Lanna Muay Thai', 'Lanna Muay Thai Chiang Mai', 'Saraphi, founded 1966', 'The first gym in Thailand run by a foreigner; a women-only session on Saturdays.'),
   ('Hongthong Muay Thai', 'Hongthong Muay Thai Gym Chiang Mai', 'a gym often named on r/MuayThai', 'Named among one poster’s top gyms in an r/MuayThai Q&amp;A (2024); about £7 a session on an older listing.'),
   ('Sit Thailand', 'Sit Thailand Muay Thai Chiang Mai', 'praised for its coach', 'A forum reviewer’s two-week stay rates the coaching highly.'),
  ],
  'Sessions run £7–14 each; a month of training only is about £180–340. A reviewer on the 8limbs forum suggests renting a bike on arrival and dropping into several gyms on the first day before committing.',
  'Evidence: forum reviews from 2023–25. Prices come from older listings, so confirm them by message.'),
 ranked=[
  ('Doi Inthanon', 'Doi Inthanon National Park', 'Thailand’s highest peak, 2,565 m', 'Full day',
   'Cloud forest and cool air at the top, twin royal pagodas, the Kew Mae Pan nature trail and big waterfalls on the way up.',
   'About 90 km, 1.5–2 h each way. Park fee £7. A scooter is £6–10 plus about £6–7 of fuel; shared songthaews reach only a few of the falls.',
   'Evidence: strong, the top day trip in nearly every independent guide. Summit views can go flat in smoke.', 'Doi Inthanon National Park', False),
  ('Doi Suthep by the Monk’s Trail', 'Doi Suthep Monk’s Trail Wat Pha Lat', 'gilded mountain temple, 1383', 'Half day',
   'Walk up from Wat Pha Lat, a moss-covered jungle monastery, to the gold-spired temple with the whole city below.',
   'The trail is about 45 min from the Pha Lat end (one blog’s figure). A shared red songthaew to the temple is about £1; 309 steps from the car park.',
   'Evidence: strong for the temple and Pha Lat; the walking time is from one source.', 'Wat Pha Lat Chiang Mai', False),
  ('Wat Chedi Luang', 'Wat Chedi Luang Chiang Mai', 'a vast ruined brick stupa in the old city', '1–2 hours',
   'Raised to 82 m in the 1400s; the 1545 earthquake took the top 30 m. The Emerald Buddha sat in its east niche from 1468 to 1551, and a black jade copy sits there now.',
   'Inside the moat, walkable from anywhere in the old city. The other old-city temples (Phra Singh, Chiang Man) are the same kind of sight, so one is enough.',
   'Evidence: strong; named in the UNESCO nomination documents.', 'Wat Chedi Luang Chiang Mai', False),
  ('Bua Tong, the Sticky Falls', 'Bua Tong Sticky Waterfall Chiang Mai', 'limestone cascades you climb barefoot', 'Half day',
   'The mineral rock grips the soles, so you walk straight up the falls. Spring-fed, so it runs all year.',
   'About 60 km north, 1–1.5 h. Free, open about 08:00–16:30. A scooter rents for £3–6 plus fuel; a songthaew charter is £18–34 return.',
   'Evidence: strong, many first-hand accounts. It overlaps with Inthanon’s waterfalls, but this is the one you climb.', 'Bua Tong Waterfall Chiang Mai', False),
  ('Chiang Dao', 'Tham Chiang Dao cave Chiang Mai', 'a cave temple under a limestone peak', 'Full day',
   'Shrine-filled limestone passages at the foot of Doi Chiang Dao, whose summit is a serious hike.',
   'Orange bus from Chang Phueak terminal, about £1 (one 2026 guide’s fare), the cheapest full day on the list.',
   'Evidence: thin; the fare and details come from one current guide and an older blog.', 'Tham Chiang Dao', True),
  ('Lamphun', 'Lamphun Wat Phra That Hariphunchai', 'the old Mon city of Haripunchai', 'Half day',
   'The city Mengrai took in 1292, four years before founding Chiang Mai: a quiet town south of the city that ties straight into the history.',
   'South along the Northern Line or by road; the temple is Wat Phra That Hariphunchai.',
   'Evidence: thin; one guide’s summary, no first-hand reports found.', 'Wat Phra That Hariphunchai Lamphun', True),
  ('Wat Umong', 'Wat Umong Chiang Mai', 'a forest monastery named for its tunnels', '1–2 hours',
   'Umong means tunnel; about 15 acres of forest at the foot of Doi Suthep, with few tourists. Free.',
   'Just south of Chiang Mai University. It is the same kind of place as Wat Pha Lat’s jungle monastery, so one of the two is enough.',
   'Evidence: strong that it is worth it; opening hours conflict between sources.', 'Wat Umong Chiang Mai', False),
  ('Mae Kampong', 'Mae Kampong village Chiang Mai', 'a cool hill village with falls and coffee', 'Half to full day',
   'A hill village 50 km north-east with waterfalls, ravines and coffee. Hill villages come round again in Laos and Ha Giang, so this is the easiest to drop.',
   'Minivans leave Kad Farang four times a day, about £3–4 (one source).',
   'Evidence: thin; no first-hand reports found.', 'Mae Kampong Chiang Mai', True),
 ],
 dated=('Dated', 'Chiang Mai Flower Festival', 'Chiang Mai Flower Festival 2027', 'the 50th, free',
   'Expected 5–7 Feb 2027 (2026’s ran 13–15 Feb). The parade is Saturday 6 Feb: flower floats leave Nawarat Bridge about 07:30–08:00 and wind through Tha Phae Gate to Nong Buak Haad Park, where gardens and plant stalls stay open late.',
   'Evidence: strong on the format; several 2027 guides give these dates, but they are confirmed only a few weeks before.', 'Nong Buak Haad Park Chiang Mai'),
 eat=[
  ('khao soi', 'Khao Soi Khun Yai', 'Khao Soi Khun Yai Chiang Mai', 'a small shack by the old city’s north wall; lunchtime only; the most-recommended bowl in a Reddit-based 2026 roundup'),
  ('khao soi', 'Khao Soi Mae Sai', 'Khao Soi Mae Sai Chiang Mai', 'Michelin-listed stall on Ratchaphruek Road, bowls about £1–2'),
  ('khao soi', 'Khao Soi Lamduan Fa Ham', 'Khao Soi Lamduan Fa Ham Chiang Mai', 'decades-old, daytime'),
  ('khao soi', 'Khao Soi Islam', 'Khao Soi Islam Chiang Mai', 'handmade noodles beside the Chinese-Muslim mosque'),
  ('pork leg', 'Chang Phuak Gate stalls', 'Chang Phuak Gate night food Chiang Mai', 'north-gate street food in the evening; best known for the “cowboy hat” pork leg on rice'),
  ('breakfast', 'Warorot Market', 'Warorot Market Chiang Mai', 'the oldest market; northern breakfast dishes and sai oua, best early (06:00–09:00)'),
  ('walking streets', 'Sunday Walking Street', 'Sunday Walking Street Chiang Mai Ratchadamnoen', 'Ratchadamnoen Road from late afternoon; the Saturday one on Wualai Road is smaller and quieter; a full graze is £3–7'),
 ],
 eatnote='Most dishes are £1–2. Restaurants right around Tha Phae Gate charge about double (one source). Evidence: guides and a Reddit-based roundup, so rankings are opinion, not measurement.',
 skip='Left off: the Night Safari (first on Trip.com’s list), “elephant sanctuary” day tours, and cabaret or dragon shows. They top the commercial lists, but I found no independent first-hand backing.',
)

def _ev(t, thin):
    return '<div class="ev%s">%s</div>' % (' th' if thin else '', t)

def wtd_page(pid, roman, title, d, tabs_html):
    h = '<div class="pg" id="p%d"><section class="leaf"><div class="in"><div class="frame ch2 wtd tall">' % pid
    h += '<div class="run"><span>Southeast Asia</span><span>%s</span></div>' % roman
    h += '<h2 class="ch-title">%s</h2><div class="ch-sub">%s</div>' % (title, d['sub'])
    h += '<p class="about">%s</p>' % d['intro']
    # the main block of the stay
    ft, fq, gyms, cost, fev = d['fort']
    h += '<h3 class="sh2">%s</h3><div class="fort">' % ft
    for nm, q, ds, tx in gyms:
        h += '<div class="it"><b>%s</b> <span>(%s)</span> %s <span class="mp">%s</span><p>%s</p></div>' % (L('[[%s|%s]]' % (nm, q)), ds, '', M(q), tx)
    h += '<p class="cost">%s</p>%s</div>' % (cost, _ev(fev, True))
    # ranked
    h += '<h3 class="sh2">The rest, ranked</h3><ol class="rank">'
    for k, (nm, q, ds, wh, why, how, ev, mq_, thin) in enumerate(d['ranked'], 1):
        h += ('<li><span class="n">%d</span><div class="b"><div class="hd"><b>%s</b> <span>(%s)</span></div><p class="w">%s</p>'
              '<div class="mt"><i>%s</i> %s <span class="mp">%s</span></div>%s</div></li>') % (k, L('[[%s|%s]]' % (nm, q)), ds, why, wh, how, M(mq_), _ev(ev, thin))
    h += '</ol>'
    # dated
    lab, nm, q, ds, tx, ev, mq_ = d['dated']
    h += '<h3 class="sh2">%s</h3><div class="fort"><div class="it"><b>%s</b> <span>(%s)</span> <span class="mp">%s</span><p>%s</p></div>%s</div>' % (lab, L('[[%s|%s]]' % (nm, q)), ds, M(mq_), tx, _ev(ev, False))
    # food
    h += '<h3 class="sh2">Eat, cheaply</h3><div class="eats">'
    for kind, nm, q, tx in d['eat']:
        h += '<div class="it"><i>%s</i> <b>%s</b> <span>%s</span> <span class="mp">%s</span></div>' % (kind, L('[[%s|%s]]' % (nm, q)), tx, M(q))
    h += '<p class="cost">%s</p></div>' % d['eatnote']
    h += '<p class="skip">%s</p>' % d['skip']
    h += '</div></div>%s</section></div>\n' % tabs_html
    return h


def flat_frame(master_text):
    """The page frame art, with the top and bottom edges flattened, for very tall pages (the art is stretched to the page height, which exaggerates its wobble)."""
    import urllib.parse as U
    i = master_text.find('--frame:url("'); j = master_text.find('")', i)
    svg = U.unquote(master_text[i + len('--frame:url("'):j])
    def f(y):
        if y < 4: return 0.35 + (y - 1.5) * 0.18
        if y > 96: return 99.65 + (y - 98.9) * 0.18
        return y
    def fix(d):
        out = []; nums = []
        for t in re.findall(r'[A-Za-z]|-?\d*\.?\d+', d):
            if t.isalpha(): out.append(t)
            else:
                nums.append(float(t))
                if len(nums) == 2: out.append('%.2f %.2f' % (nums[0], f(nums[1]))); nums = []
        return ' '.join(out)
    svg = re.sub(r"d='([^']+)'", lambda m: "d='" + fix(m.group(1)) + "'", svg)
    return U.quote(svg, safe="/:=' ,.-+")
