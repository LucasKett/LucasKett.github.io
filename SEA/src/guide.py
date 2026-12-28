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
 (1, '1558', 'Burmese rule', 'Toungoo armies take the city; Lanna becomes a Burmese vassal for two centuries.', 'swords'),
 (2, '1774', 'Liberated', 'Kawila, with King Taksin’s Siamese army, drives the Burmese out in December.', 'flag'),
 (2, '1776–97', 'The empty city', 'Burmese counter-attacks leave Chiang Mai abandoned for about twenty years; Kawila resettles it in 1796&ndash;97 with people from Lampang.', 'tree'),
 (2, '1899', 'Part of Siam', 'Lanna loses its last autonomy and becomes a province of Siam; the last prince of Chiang Mai died in 1939 and the title lapsed.', 'seal'),
 (3, '1921–22', 'The railway', 'The Bangkok line reaches the city through the Khun Tan tunnel; the station opens in 1921–22.', 'train'),
 (3, '1964', 'A university', 'Chiang Mai University opens, the first government university outside Bangkok.', 'book'),
 (3, '2026–27', 'World Heritage bid', 'The dossier went to UNESCO on 1 February 2026; the committee is expected to decide in mid-2027.', 'star'),
]
CM_LORE = ('Chiang Mai means “new city”. King Mengrai founded it in 1296 as capital of Lanna (“a million rice fields”), the northern Tai kingdom that rivalled Sukhothai, '
           'on a plain long settled by the Lawa, below Doi Suthep, the mountain they held sacred. What survives of the brick walls and the square moat still frames the old city, '
           'and many of its great temples date from the 1300s and 1400s. Burma held it, with breaks, from 1558 to 1774; the city then lay almost empty for two decades before it was resettled, '
           'and in 1899 Lanna was folded into Siam. Muay Thai, the “art of eight limbs” descended from battlefield fighting, is a national sport and Chiang Mai’s camps are famous for it.')

TL = {7: (CM_ERAS, CM_EVENTS)}
LOREX = {7: CM_LORE}

# ---------- What to do pages ----------
# (name, search query, bracket description, time needed, why, practical, evidence note, thin?)
WTD = {}
WTD[7] = dict(
 sub='What to do · ranked on independent reports',
 intro='A base for outings more than a city of sights. Hill views tend to be clearer early in February and the smoke builds through the month, so the IQAir app the evening before is worth a look.',
 fort=('The fortnight', 'Muay Thai', [
   ('Santai Muay Thai', 'Santai Muay Thai Gym Chiang Mai', 'San Kamphaeng, about 15 min out', 'Two sessions a day Monday to Saturday, Sunday rest. Beginner-friendly and busy, with about 30 a session. Sells packages with a bed.'),
   ('Lanna Muay Thai', 'Lanna Muay Thai Chiang Mai', 'Saraphi, founded 1966', 'The first gym in Thailand run by a foreigner; a women-only session on Saturdays.'),
   ('Hongthong Muay Thai', 'Hongthong Muay Thai Gym Chiang Mai', 'a well-regarded gym', 'About £7 a session.'),
   ('Sit Thailand', 'Sit Thailand Muay Thai Chiang Mai', 'praised for its coach', 'The coaching is rated highly.'),
  ],
  'Sessions run £7–14 each; a month of training only is about £180–340. Renting a bike on arrival and trying a few gyms on the first day before committing is a common approach.',
  'Evidence: forum reviews from 2023–25. Prices come from older listings, so confirm them by message.'),
 ranked=[
  ('Doi Inthanon', 'Doi Inthanon National Park', 'Thailand’s highest peak, 2,565 m', 'Full day',
   'Cloud forest and cool air at the top, twin royal pagodas, the Kew Mae Pan nature trail and big waterfalls on the way up.',
   'About 90 km, 1.5–2 h each way. Park fee £7. A scooter is £6–10 plus about £6–7 of fuel; shared songthaews reach only a few of the falls.',
   'Evidence: strong, the top day trip in nearly every independent guide. Summit views can go flat in smoke.', 'Doi Inthanon National Park', False),
  ('Doi Suthep by the Monk’s Trail', 'Doi Suthep Monk’s Trail Wat Pha Lat', 'gilded mountain temple, 1383', 'Half day',
   'Walk up from Wat Pha Lat, a moss-covered jungle monastery, to the gold-spired temple with the whole city below.',
   'The trail is about 45 min from the Pha Lat end. A shared red songthaew to the temple is about £1; 309 steps from the car park.',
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
   'Orange bus from Chang Phueak terminal, about £1, the cheapest full day on the list.',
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
   'Minivans leave Kad Farang four times a day, about £3–4.',
   'Evidence: thin; no first-hand reports found.', 'Mae Kampong Chiang Mai', True),
 ],
 dated=('Dated', 'Chiang Mai Flower Festival', 'Chiang Mai Flower Festival 2027', 'the 50th, free',
   'Expected 5–7 Feb 2027 (2026’s ran 13–15 Feb). The parade is Saturday 6 Feb: flower floats leave Nawarat Bridge about 07:30–08:00 and wind through Tha Phae Gate to Nong Buak Haad Park, where gardens and plant stalls stay open late.',
   'Evidence: strong on the format; several 2027 guides give these dates, but they are confirmed only a few weeks before.', 'Nong Buak Haad Park Chiang Mai'),
 eat=[
  ('khao soi', 'Khao Soi Khun Yai', 'Khao Soi Khun Yai Chiang Mai', 'a small shack by the old city’s north wall; lunchtime only; the most-recommended bowl'),
  ('khao soi', 'Khao Soi Mae Sai', 'Khao Soi Mae Sai Chiang Mai', 'Michelin-listed stall on Ratchaphruek Road, bowls about £1–2'),
  ('khao soi', 'Khao Soi Lamduan Fa Ham', 'Khao Soi Lamduan Fa Ham Chiang Mai', 'decades-old, daytime'),
  ('khao soi', 'Khao Soi Islam', 'Khao Soi Islam Chiang Mai', 'handmade noodles beside the Chinese-Muslim mosque'),
  ('pork leg', 'Chang Phuak Gate stalls', 'Chang Phuak Gate night food Chiang Mai', 'north-gate street food in the evening; best known for the “cowboy hat” pork leg on rice'),
  ('breakfast', 'Warorot Market', 'Warorot Market Chiang Mai', 'the oldest market; northern breakfast dishes and sai oua, best early (06:00–09:00)'),
  ('walking streets', 'Sunday Walking Street', 'Sunday Walking Street Chiang Mai Ratchadamnoen', 'Ratchadamnoen Road from late afternoon; the Saturday one on Wualai Road is smaller and quieter; a full graze is £3–7'),
 ],
 eatnote='Most dishes are £1–2. Restaurants right around Tha Phae Gate charge about double.',
 skip='Left off: the Night Safari (first on Trip.com’s list), “elephant sanctuary” day tours, and cabaret or dragon shows. They top the commercial lists, but I found no independent first-hand backing.',
)

def _ev(t, thin):
    return ''

def wtd_body(d):
    """the ranked 'what to do' content that sits in a chapter's Plan tab"""
    h = '<p class="about">%s</p>' % d['intro']
    if d.get('fort'):
        ft, fq, gyms, cost, fev = d['fort']
        h += '<h3 class="sh2">%s</h3><div class="fort">' % ft
        for nm, q, ds, tx in gyms:
            h += '<div class="it"><b>%s</b> <span>(%s)</span> %s <span class="mp">%s</span><p>%s</p></div>' % (L('[[%s|%s]]' % (nm, q)), ds, '', M(q), tx)
        h += '<p class="cost">%s</p>%s</div>' % (cost, _ev(fev, True))
    h += '<h3 class="sh2">%s</h3><ol class="rank">' % ('The rest' if d.get('fort') else 'What to do')
    for k, (nm, q, ds, wh, why, how, ev, mq_, thin) in enumerate(d['ranked'], 1):
        h += ('<li><div class="b"><div class="hd"><b>%s</b> <span>(%s)</span></div><p class="w">%s</p>'
              '<div class="mt">%s <span class="mp">%s</span></div>%s</div></li>') % (L('[[%s|%s]]' % (nm, q)), ds, why, how, M(mq_), _ev(ev, thin))
    h += '</ol>'
    if d.get('dated'):
        lab, nm, q, ds, tx, ev, mq_ = d['dated']
        h += '<h3 class="sh2">%s</h3><div class="fort"><div class="it"><b>%s</b> <span>(%s)</span> <span class="mp">%s</span><p>%s</p></div>%s</div>' % (lab, L('[[%s|%s]]' % (nm, q)), ds, M(mq_), tx, _ev(ev, False))
    if d.get('events'):
        h += '<h3 class="sh2">On while you are here</h3><div class="fort">'
        for wn, nm, q, tx, mq_ in d['events']:
            h += '<div class="it"><b>%s</b> <span>(%s)</span> <span class="mp">%s</span><p>%s</p></div>' % (L('[[%s|%s]]' % (nm, q)), wn, M(mq_), tx)
        h += '</div>'
    h += '<h3 class="sh2">Where to eat</h3><div class="eats">'
    for kind, nm, q, tx in d['eat']:
        h += '<div class="it"><i>%s</i> <b>%s</b> <span>%s</span> <span class="mp">%s</span></div>' % (kind, L('[[%s|%s]]' % (nm, q)), tx, M(q))
    h += ('<p class="cost">%s</p>' % d['eatnote'] if d.get('eatnote') else '') + '</div>'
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


# ================= Hue and Hoi An =================
LOREX[2] = ('Hue was the capital of unified Vietnam under the Nguyen emperors from 1802 to 1945. Nguyen Anh retook the city from the Tay Son in 1802, rebuilt the citadel and ruled as Gia Long. '
  'The emperors’ tombs lie in the hills along the Perfume River, from Minh Mang’s orderly parkland, finished in 1843, to Khai Dinh’s flamboyant mix of Eastern and Western styles. '
  'The French renamed Phu Xuan as Hue in 1899, Bao Dai abdicated in 1945, and in 1968 the Battle of Hue, one of the longest and bloodiest of the Vietnam War, left the citadel badly damaged. '
  'Down the coast, Hoi An was a small trading port from the 15th to the 19th century, visited by Chinese and Japanese merchants. 1,107 timber buildings and the original street plan survive inside a 30-hectare UNESCO zone, and since 2025 it has been a ward of Da Nang.')
TL[2] = ([('Lords and rebels', '1306&ndash;1802'), ('The emperors', '1802&ndash;1945'), ('War and since', '1945 on'), ('Hoi An', '15th century on')], [
 (0, '1306', 'A wedding dowry', 'Champa cedes Thuan Hoa, the land around Hue, to Dai Viet as the price of a marriage.', 'coin'),
 (0, '1687', 'Phu Xuan', 'The future Hue becomes a provincial capital.', 'wall'),
 (0, '1738–75', 'Capital of the south', 'Phu Xuan is the capital of the Nguyen lords’ realm of Dang Trong until the Trinh lords capture it in 1775.', 'crown'),
 (0, '1786', 'The Tay Son', 'The rebels, risen in 1771, occupy the city and make it their capital.', 'swords'),
 (1, '1802', 'Gia Long', 'Nguyen Anh retakes Phu Xuan, rebuilds the citadel entirely and rules as Gia Long, from the capital of unified Vietnam.', 'crown'),
 (1, '1820', 'Gia Long’s tomb', 'The oldest and loneliest of the royal tombs is finished.', 'tree'),
 (1, '1843', 'Minh Mang’s tomb', 'The orderly, parklike tomb of an emperor whose realm reached into Cambodia and Laos is completed.', 'mount'),
 (1, '1899', 'Hue', 'Under French rule the city is officially renamed from Phu Xuan to Hue.', 'seal'),
 (1, '1916–25', 'Khai Dinh', 'The penultimate emperor, widely seen as a French puppet, builds a flamboyant tomb in mixed styles that takes 11 years.', 'star'),
 (1, '1945', 'Abdication', 'Emperor Bao Dai abdicates, ending the imperial court in Hue.', 'flag'),
 (2, '1968', 'The Battle of Hue', 'During the Tet Offensive, one of the longest and bloodiest battles of the war. The citadel is badly damaged, and an estimated 2,800 to 6,000 civilians and prisoners are killed in the massacre.', 'fire'),
 (2, '1993', 'World Heritage', 'The Complex of Hue Monuments, citadel and tombs together, joins the UNESCO list.', 'star'),
 (2, '2025', 'A city of its own', 'Hue becomes one of Vietnam’s centrally governed cities.', 'seal'),
 (3, '15th–19th c.', 'A trading port', 'Chinese and Japanese merchants make Hoi An a small-scale port; the Japanese community at its peak numbers more than 1,000.', 'boat'),
 (3, '1593', 'The Japanese bridge', 'The Japanese community builds the covered bridge, dated to 1593 in the usual account; some give the present structure as 18th century.', 'wall'),
 (3, '1999', 'World Heritage', 'The old town is inscribed: 1,107 timber buildings in 30 hectares.', 'star'),
 (3, '2025', 'A ward of Da Nang', 'The city of Hoi An is dissolved and its Old Town quarter becomes a ward of Da Nang.', 'seal'),
])
WTD[2] = dict(
 sub='What to do · ranked on independent reports',
 intro='The list covers Hue and Hoi An together.',
 ranked=[
  ('Imperial City', 'Hue Imperial City', 'Hue: the walled palace of the Nguyen emperors', 'Half day',
   'A Forbidden City in miniature beside the Perfume River, with gates, halls and gardens, and large ruined areas left from the 1968 battle.',
   'Go when it opens at 08:00: tour groups arrive from mid-morning and the heat builds in the courtyards. An audio guide helps with the ruins.',
   'Evidence: strong, every roundup puts it first; the opening time comes from one guide.', 'Hue Imperial City', False),
  ('Minh Mang’s tomb', 'Minh Mang tomb Hue', 'Hue: a parkland tomb, finished 1843', 'Part of a tomb day',
   'Orderly courtyards, pavilions and lakes among trees, on the west bank of the river about 12 km out. Often named the favourite of the tombs.',
   'Tombs need wheels, and most are 10 km or more from the centre. A hotel scooter is about £4.50 a day (150,000 dong), enough to ride them all.',
   'Evidence: strong; several blogs and one first-hand account.', 'Minh Mang Tomb Hue', False),
  ('Khai Dinh’s tomb', 'Khai Dinh tomb Hue', 'Hue: a hilltop tomb in mixed Eastern and Western style', '30–45 minutes',
   'The most eccentric of the tombs, with a golden sarcophagus under a dragon-relief ceiling. It splits opinion, and it is crowded with tour groups.',
   'Follow the road a little further after you leave and look back at it. It sits on the same loop as Minh Mang’s, and the two are opposite in style, which is why both are here.',
   'Evidence: strong that it is striking, mixed on whether it is pleasant.', 'Khai Dinh Tomb Hue', False),
  ('Tu Duc’s tomb', 'Tu Duc tomb Hue', 'Hue: a romantic tomb among lakes and pavilions', '1–2 hours',
   'The greenest of the tombs, built by an emperor who loved poetry, with pavilions on Luu Khiem Lake.',
   'The same kind of sight as Minh Mang’s, so it is the first to drop on a short stay.',
   'Evidence: strong; the national tourist board and several blogs name it.', 'Tu Duc Tomb Hue', False),
  ('Thien Mu Pagoda', 'Thien Mu Pagoda Hue', 'Hue: a riverside pagoda', '1–2 hours',
   'Named beside the Imperial City in most lists, with dragon boats moored below it.',
   '',
   'Evidence: thin; it is named in guides but I found no first-hand report.', 'Thien Mu Pagoda Hue', True),
  ('Thieu Tri’s tomb', 'Thieu Tri tomb Hue', 'Hue: a quiet tomb, often empty', '1 hour',
   'Overshadowed by the tombs either side of it in time, so you will probably have it to yourself. Gia Long’s, finished in 1820, is the oldest and most atmospheric, but remote.',
   'Only worth the distance if the three above feel too crowded.',
   'Evidence: thin; both come from the national tourist board’s own guide.', 'Thieu Tri Tomb Hue', True),
  ('Old Town, with a few houses', 'Hoi An Ancient Town old houses', 'Hoi An: a merchant port of timber buildings', 'A morning or two',
   'Walk it, and buy the ticket (120,000 dong, about £3.50) for the few houses worth entering: Tan Ky and Phung Hung, and the Cantonese Assembly Hall. After dark it is shoulder to shoulder, worst around the Japanese Bridge.',
   'If you see both assembly halls, skip the Fujian one: they share a style. Go early.',
   'Evidence: strong for the town; the house picks come from two blogs.', 'Hoi An Ancient Town', False),
  ('Bike ride through the paddies', 'Hoi An countryside bike ride rice fields', 'Hoi An: flat paddies ten minutes from town', 'Half a day',
   'Hotels lend bicycles, and within ten minutes you are out of the tourist centre among rice paddies, water buffalo and farmers in conical hats.',
   'Free if your guesthouse lends bikes; mornings are best.',
   'Evidence: strong; none of the blogs covers January conditions, so mud and rain are unknown.', 'Hoi An rice fields', False),
  ('A tailor', 'Yaly Couture Hoi An tailor', 'Hoi An: the tailoring town', 'Two or three fittings',
   'A made-to-measure suit is about £68, with one to three fittings and 24–48 hours’ turnaround. Yaly Couture and A Dong Silk are the usual picks; stalls on the tourist streets draw complaints about fit.',
   'Hoi An is the tailoring town and the suit is made here. Start in the first days of the stay so there is room for the fittings.',
   'Evidence: thin; one roundup for prices and names, and I found no first-hand reviews.', 'Yaly Couture Hoi An', True),
  ('Bach Ma National Park', 'Bach Ma National Park Hue', 'Hue: a cloud-forest mountain, 1,448 m', 'Full day',
   'A cloud-forest park between Hue and Da Nang: a boulder-and-stream trail past the Five Lakes, and a path up to the summit tower. Best from February to August.',
   'About an hour and a half by road; the mountain road is tight and misty in places.',
   'Evidence: thin; tour listings only, no first-hand report found, and the January fit is unchecked.', 'Bach Ma National Park', True),
  ('Ho Thuy Tien water park', 'Ho Thuy Tien abandoned water park Hue', 'Hue: a dragon-headed water park, shut since 2006', 'Half a day',
   'A water park centred on a dragon’s head rising from a lake, abandoned since 2006. Free to enter; locals at the gate offer a bike and water for about £1.50.',
   'About 7–8 km from the centre. Weekends fill with local teenagers; a weekday is quieter.',
   'Evidence: moderate; a few first-hand accounts. Easy and fairly well known rather than hidden.', 'Ho Thuy Tien Hue', False),
  ('My Son', 'My Son Sanctuary Hoi An', 'Hoi An: ruined Cham temples, bombed in the war', 'Half day',
   'The complex was bombed in the Vietnam War, leaving only ruins, and it is the same kind of sight as Angkor later on, so it ranks below the rest.',
   '',
   'Evidence: thin; two blogs and no first-hand report.', 'My Son Sanctuary', True),
  ('Cham Islands', 'Cham Islands day trip Hoi An', 'Hoi An: an island group off the coast', 'Full day',
   'A worthwhile day trip by boat.',
   'Boats depend on sea conditions in winter, so ask before paying.',
   'Evidence: thin; two roundups, nothing on winter conditions.', 'Cham Islands Hoi An', True),
 ],
 eat=[
  ('bun bo Hue', 'Quan Cam', 'Quan Cam Bun Bo Hue Hue', 'Hue: a local shop serving several kinds of bun bo Hue, open about 06:00–19:00'),
  ('bun bo Hue', 'Bun Bo Hue Sen', 'Bun Bo Hue Sen 69 Vo Thi Sau Hue', 'Hue: 69 Vo Thi Sau, open about 06:00–23:00'),
  ('pancakes', 'Banh khoai and nem lui stalls', 'Banh khoai nem lui Hue', 'Hue: turmeric pancakes fried to order and lemongrass pork skewers; if a stall has a queue, join it'),
  ('clam rice', 'Com hen at Dong Ba Market', 'Com hen Dong Ba Market Hue', 'Hue: rice with river clams from the market stalls'),
  ('dessert', 'Che Hem', 'Che Hem Hung Vuong Hue', 'Hue: lotus-seed dessert on Hung Vuong street, a favourite dessert shop'),
  ('banh mi', 'Banh Mi Phuong', 'Banh Mi Phuong Hoi An', 'Hoi An: the famous sandwich, about £0.80–0.90 with a queue; Madam Khanh, “the Banh Mi Queen”, is spicier'),
  ('cao lau', 'Quan Cao Lau Thanh', 'Quan Cao Lau Thanh Hoi An', 'Hoi An: a few streets north of the Old Town, open 07:00–19:00, recommended by locals; it serves only cao lau'),
  ('market', 'Central Market food hall', 'Central Market Hoi An food hall', 'Hoi An: cao lau, mi quang and sandwiches from stalls, sandwiches £0.30–0.75, though some stalls quote foreigners double'),
  ('chicken rice', 'Com ga', 'Com ga Hoi An', 'Hoi An: chicken rice, one of the three dishes to come for, with banh mi and cao lau'),
 ],
 eatnote='Street food runs about £0.75–3 a dish and a sit-down meal roughly £3–6.',
 skip='Left off: Hoi An’s night market (one blog says not to bother), and sunset boat cruises packed with tour groups; the same guide says go at 07:00 instead, about £10 a boat for up to six.',
)

# ================= Luang Prabang, Nong Khiaw and the slow boat =================
LOREX[8] = ('Luang Prabang sits where the Nam Khan meets the Mekong. It began as Muang Sua in 698 and became the capital of Lan Xang in 1353, when Fa Ngum founded the kingdom; in 1359 the Khmer king gave him the Phra Bang, a Buddha image he used to spread Theravada Buddhism. '
  'When Lan Xang fell apart in 1707 the town became capital of its own kingdom, and UNESCO designated it a World Heritage Site in 1995. Nong Khiaw, up the Nam Ou below limestone cliffs, is a river village')
TL[8] = ([('Muang Sua and Lan Xang', '698&ndash;1707'), ('A royal kingdom', '1707 on'), ('Today', '1995 on')], [
 (0, '698', 'Muang Sua', 'The settlement that becomes Luang Prabang is established.', 'wall'),
 (0, '1185–91', 'Khmer suzerainty', 'Under Jayavarman VII the Khmer hold the town.', 'swords'),
 (0, '1353', 'Capital of Lan Xang', 'Xieng Dong Xieng Thong becomes the capital as Fa Ngum founds Lan Xang; he reigns until 1373.', 'crown'),
 (0, '1359', 'The Phra Bang', 'The Khmer king gives Fa Ngum the Buddha image, which he uses to spread Theravada Buddhism.', 'chedi'),
 (0, '1478–80', 'Vietnamese occupation', 'Forces of Le Thanh Tong’s expedition occupy the town.', 'swords'),
 (1, '1707', 'A kingdom of its own', 'Lan Xang falls apart and Luang Prabang becomes capital of the Kingdom of Luang Phrabang.', 'crown'),
 (1, '1945', 'A turbulent year', 'A nationalist group declares Laos independent on 9 March, two Japanese battalions occupy the city on 7 April, and Free French forces enter on 25 August.', 'flag'),
 (1, '1953–54', 'Held', 'Viet Minh and Pathet Lao forces try to take the city, and French forces stop them.', 'swords'),
 (2, '1995', 'World Heritage', 'Designated a UNESCO World Heritage Site.', 'star'),
])
WTD[8] = dict(
 sub='What to do · ranked on independent reports',
 intro='Two or three nights is enough in Luang Prabang and in Nong Khiaw with Muang Ngoi, so the nine days can flex.',
 ranked=[
  ('Kuang Si Falls', 'Kuang Si Falls Luang Prabang', 'Luang Prabang: tiered turquoise falls, about 21 km out', 'Half day',
   'A multi-tiered cascade of turquoise pools to swim in, with a bear rescue sanctuary at the start of the trail. It is dozens of falls, each bigger than the last.',
   'Entry 20,000 kip (about £0.80), open about 08:00–17:30; a shared van is about 35,000 kip (£1.40). Go in the morning, when swimmers are few; Tat Sae is the quieter alternative.',
   'Evidence: strong, named in nearly every list.', 'Kuang Si Falls', False),
  ('Pha Daeng peak', 'Pha Daeng viewpoint Nong Khiaw', 'Nong Khiaw: a karst valley viewpoint above the mist', 'Dawn, 1–1.5 h up',
   'A steep climb for sunrise above the sea of fog that fills the valley on cool mornings. The panorama is described as unforgettable, and a hiking app rates the route 4.9 from nearly 480 hikers.',
   'Bring a torch for the dark start. The trail begins near the temple of Ban Sop Houn, and tent camping has recently been added.',
   'Evidence: strong; Hostelworld, Lonely Planet and trail-app ratings agree.', 'Pha Daeng Peak Viewpoint', False),
  ('Tham Pha Thok caves', 'Tham Pha Thok Nong Khiaw caves', 'Nong Khiaw: caves where villagers hid from the bombing', '1–2 hours',
   'Caves where villagers and the Pathet Lao sheltered from the bombing: a wooden stairway to a first cave, then a 300 m dark passage to a second. Over 300 people lived here for eight years.',
   'About 2 km east of town. Bring your own torch; entry is about £0.35.',
   'Evidence: moderate; Lonely Planet and several guides agree, the fee comes from one site.', 'Tham Pha Thok Nong Khiaw', False),
  ('Muang Ngoi Neua', 'Muang Ngoi Neua Laos', 'Nong Khiaw: a car-free village upriver', '1–2 days',
   'No road reaches it; walks lead to caves and villages, and it is quieter than Nong Khiaw.',
   'A public boat leaves Nong Khiaw at 11:00 and 14:00 and takes about an hour; the return from Muang Ngoi leaves at 09:00.',
   'Evidence: moderate; two guides, with the schedule from one source.', 'Muang Ngoi Neua', False),
  ('Morning alms', 'Luang Prabang morning alms giving ceremony', 'Luang Prabang: monks collect offerings at dawn', 'An hour at dawn',
   'The town’s best-known sight. Watch quietly and respectfully, and take part only on local guidance.',
   'The morning market follows it, so breakfast is covered.',
   'Evidence: strong that it is the signature sight.', 'Luang Prabang morning alms', False),
  ('Mount Phousi', 'Mount Phousi Luang Prabang', 'Luang Prabang: a hill and temple above the old town', 'An hour',
   'A short steep climb of 355 steps to a small temple and a panorama of the town, rivers and hills.',
   '',
   '', 'Mount Phousi Luang Prabang', False),
  ('UXO Lao Visitor Centre', 'UXO Laos Visitor Centre Luang Prabang', 'Luang Prabang: the story of the bombing of Laos', 'An hour',
   'A small exhibition with real bombs on display, survivors’ stories and a documentary. Laos is the most heavily bombed country per head in history.',
   'Free, with donations welcome. Open Monday to Friday, and closed over lunch.',
   'Evidence: strong; guides, a UN release and the tourism board agree, hours differ slightly.', 'UXO Laos Visitor Centre Luang Prabang', False),
  ('Pak Ou Caves', 'Pak Ou Caves Luang Prabang', 'Luang Prabang: Buddha-filled caves at the river junction', 'Half to full day',
   'Thousands of Buddha images in two limestone caves where the Nam Ou meets the Mekong, with 200-plus steps to the dark upper cave.',
   'About two hours by boat each way. You will just have spent two days on the Mekong by slow boat, so this is the repeat kind of sight and the easiest to drop.',
   'Evidence: moderate; many guides, but the boat time is from one account.', 'Pak Ou Caves', False),
  ('Wat Xieng Thong', 'Wat Xieng Thong Luang Prabang', 'Luang Prabang: the town’s great royal temple', 'An hour',
   'The temple to see; the town has many, so one is enough. The Royal Palace Museum, on Ounheun Road, is the building usually paired with it.',
   '',
   'Evidence: moderate; list-based, with no first-hand accounts.', 'Wat Xieng Thong', False),
  ('Traditional Arts and Ethnology Centre', 'Traditional Arts and Ethnology Centre Luang Prabang', 'Luang Prabang: a museum of the region’s peoples', '1–2 hours',
   'A history and culture stop.',
   '',
   'Evidence: thin; one list only.', 'Traditional Arts and Ethnology Centre Luang Prabang', True),
 ],
 eat=[
  ('market', 'Morning market', 'Luang Prabang morning market', 'Luang Prabang: a local-food wander after the alms'),
  ('market', 'Night market', 'Luang Prabang night market food', 'Luang Prabang: food stalls and handicrafts in the evening'),
  ('bakery', 'La Batienne', 'La Batienne Luang Prabang', 'Luang Prabang: a bakery in a nice setting; Joma is called wildly overrated by some'),
  ('river fish', 'Guesthouse kitchens in Nong Khiaw', 'Nong Khiaw laap river fish sticky rice', 'Nong Khiaw: laap and river fish with sticky rice; a meal is about £2–4'),
 ],
 eatnote='',
 skip='Left off: packaged day tours that bundle the falls, the caves and a whisky village. They top the commercial lists, and I found no independent first-hand reports for them.',
)

# ================= Hanoi =================
TL[0] = ([('Citadel to capital', '3rd c. BC&ndash;1397'), ('Rule from abroad', '1397&ndash;1831'), ('French Hanoi', '1873&ndash;1945'), ('Capital again', '1945 on')], [
 (0, '3rd c. BC', 'Co Loa', 'A citadel is built in the area that later becomes Hanoi.', 'wall'),
 (0, '866', 'Dai La', 'The Tang general Gao Pian retakes the city and renames it Dai La.', 'swords'),
 (0, '1010', 'Thang Long', 'Ly Thai To makes it his capital and names it Thang Long, the Ascending Dragon.', 'crown'),
 (0, '1070', 'A first university', 'The Temple of Literature is built in honour of Confucius and his disciples.', 'book'),
 (1, '1397', 'Dong Do', 'The capital moves to Thanh Hoa and Thang Long becomes the Eastern Capital.', 'flag'),
 (1, '1408', 'The Ming', 'The Ming occupy Dai Viet and rename the city Dongguan.', 'swords'),
 (1, '1428', 'Dong Kinh', 'Le Loi renames the city Dong Kinh, the Eastern Capital.', 'crown'),
 (1, '1831', 'Ha Noi', 'Minh Mang gives it the name it still has: the city within the rivers.', 'seal'),
 (2, '1873', 'The French arrive', 'They occupy Hanoi, and in 1888 take it over as a concession.', 'flag'),
 (2, '1902', 'Indochina’s capital', 'Hanoi becomes the capital of French Indochina.', 'seal'),
 (3, '1945', 'Independence', 'On 2 September Ho Chi Minh proclaims independence and Hanoi becomes the capital of the Democratic Republic.', 'star'),
 (3, '1954', 'The French leave', 'On 10 October the army of the Democratic Republic takes over the city under the Geneva terms.', 'flag'),
 (3, '1976', 'Capital of one country', 'On 2 July Hanoi becomes the capital of the unified Socialist Republic.', 'star'),
 (3, '2008', 'Much bigger', 'Ha Tay, Me Linh and part of Hoa Binh are merged into the city.', 'seal'),
])
WTD[0] = dict(
 intro='Hanoi is the one place on this leg you pass through twice; this is the first visit, 21 to 28 December. The Old Quarter alone fills a day or two.',
 ranked=[
  ('Old Quarter and Hoan Kiem Lake', 'Hanoi Old Quarter Hoan Kiem Lake', 'a maze of trade streets around the lake', 'A day or two',
   'Every guide starts here: hundreds of interlocking alleys, one trade to a street, and the lake as the calm centre. Walk with no plan and let it pull you around.',
   'Go round the lake early, before the scooters and the crowds.',
   '', 'Hanoi Old Quarter', False),
  ('Temple of Literature', 'Temple of Literature Hanoi', 'Vietnam’s first university, 1070', '1–2 hours',
   'Courtyards and gardens built to honour Confucius, often called the country’s first university. It is the calmest large place in the centre.',
   'Open 08:00–17:00 from November to March, at 58 Quoc Tu Giam; the ticket is about £0.90.',
   '', 'Temple of Literature Hanoi', False),
  ('Hoa Lo Prison', 'Hoa Lo Prison Museum Hanoi', 'a French colonial jail, later the “Hanoi Hilton”', '1–2 hours',
   'Built by the French to hold Vietnamese revolutionaries, later used for American prisoners of war. Hoa Lo means “stove”.',
   'It is the one place that covers both the French and the American war from the Vietnamese side.',
   '', 'Hoa Lo Prison Hanoi', False),
  ('Vietnam Museum of Ethnology', 'Vietnam Museum of Ethnology Hanoi', 'the country’s 54 peoples, with houses outdoors', 'Half a day',
   'Reviewers who say pick one museum in Hanoi pick this. Indoor displays on everyday life, and full-size stilt houses and a longhouse in the garden.',
   'It sets up the north: the groups you meet around Sapa and Ha Giang are in here. It is out of the centre, so take a Grab.',
   '', 'Vietnam Museum of Ethnology', False),
  ('Ho Chi Minh complex', 'Ho Chi Minh Mausoleum complex Hanoi', 'Ba Dinh Square: mausoleum, stilt house, One Pillar Pagoda', 'A morning',
   'The embalmed leader lies in a marble mausoleum modelled on Lenin’s. The stilt house, the presidential palace grounds and the One Pillar Pagoda sit in the same gardens.',
   'The mausoleum is open mornings and closed on Mondays and Fridays; it is sometimes shut for maintenance, so ask at your hostel. Entry is free, and the stilt house and pagoda are about £0.75 each.',
   '', 'Ho Chi Minh Mausoleum', False),
  ('Long Bien Bridge', 'Long Bien Bridge Hanoi', 'a French-built iron rail bridge over the Red River', '1 hour',
   'A long rusting span still carrying trains, with the river and its sandbanks below. A good place for photographs at dawn or dusk.',
   '',
   '', 'Long Bien Bridge', False),
  ('Water puppets', 'Thang Long Water Puppet Theatre Hanoi', 'a performance of folk legends on a pool', '1 hour',
   'Puppets dance on water in the story of the sword and the golden tortoise of Hoan Kiem Lake. It is the most touristy thing on the list, so it is last.',
   '',
   '', 'Thang Long Water Puppet Theatre', False),
 ],
 eat=[
  ('bun cha', 'Bun cha Huong Lien', 'Bun cha Huong Lien Hanoi', 'grilled pork patties with noodles and herbs, Hanoi’s lunch dish'),
  ('beef noodle soup', 'Pho bo', 'pho bo Hanoi Old Quarter', 'beef noodle soup, the northern clear-broth version; any busy street stall'),
  ('egg coffee', 'Cafe Giang', 'Cafe Giang egg coffee Hanoi', 'cà phê trứng, coffee under whipped egg yolk, from the cafe that started it'),
  ('beer', 'Ta Hien bia hoi corner', 'Ta Hien Street Hanoi', 'fresh draught beer at the cheapest prices in the city, on plastic stools'),
  ('banh mi', 'Banh mi stalls', 'banh mi Hanoi Hang Ca', 'a sandwich for a few pence; follow the queue'),
 ],
 eatnote='',
)

# ================= Phong Nha =================
TL[1] = ([('Rock and war', '400 million years&ndash;1972'), ('A park is made', '1986 on')], [
 (0, '1972', 'Route 20', 'Eight young volunteers on the Ho Chi Minh Trail are trapped when a bomb seals their cave on 14 November.', 'fire'),
 (1, '1986', 'Nature reserve', 'Phong Nha&ndash;Ke Bang is declared a nature reserve on 9 August; it becomes a national park in 2001.', 'tree'),
 (1, '2003', 'World Heritage', 'UNESCO lists the park, whose karst is the oldest major karst area in Asia.', 'star'),
 (1, '2005', 'Paradise Cave', 'The cave is found; its full 31 km is announced in 2010, the year it opens to visitors.', 'mount'),
 (1, '2009', 'Son Doong', 'British cavers led by Howard and Deb Limbert survey it over 10&ndash;14 April and it becomes known worldwide.', 'bolt'),
])
WTD[1] = dict(
 intro='Two full days. One goes to Paradise Cave and a scooter loop, the other to the war site on Route 20 and a boat into Phong Nha Cave. High water can stop the boats and Dark Cave at this time of year.',
 ranked=[
  ('Paradise Cave', 'Paradise Cave Phong Nha', 'a lit boardwalk through a 31 km cave', '2–3 hours',
   'Found in 2005 and open to visitors since 2010, it runs about 31 km under the park, and a boardwalk of roughly a kilometre takes you through the lit chambers of stalactites. It is the cave most likely to stay open in wet weather.',
   'About £7.50, plus £0.60 for the buggy over the first kilometre. A steep climb of about 25 minutes leads to the mouth. It is about 25 km from town, so go by scooter or with a hostel run.',
   '', 'Paradise Cave Phong Nha', False),
  ('Ho Chi Minh Road ride', 'Ho Chi Minh Road Phong Nha motorbike', 'empty asphalt through jungle and karst', 'Half to full day',
   'Near-empty roads with nothing to queue for. The old Ho Chi Minh Road runs west for 60–100 km of free viewpoints, and a loop out to Paradise Cave and back by the Botanic Garden strings several sights into one day.',
   'Scooters about £3.60–6 a day; hostel bicycles are often free. Fill up in town, as stations are few on the road, be back before dark, and take care at the river crossing after rain.',
   '', 'Ho Chi Minh Road Phong Nha', False),
  ('Eight Ladies’ Cave', 'Eight Ladies Cave Quang Binh Route 20', 'a Ho Chi Minh Trail memorial', '1 hour',
   'On Route 20, part of the Ho Chi Minh Trail’s supply network, eight young volunteers were trapped here by a bomb in November 1972. A small memorial temple stands at the cave, and it is this stop’s war sight.',
   'Free, open about 07:00–17:00, roughly 20–30 km out on Route 20, so it sits easily on the scooter day.',
   '', 'Eight Ladies Cave Quang Binh', True),
  ('Phong Nha Cave boat', 'Phong Nha Cave boat tour', 'a boat into a river cave', '2 hours',
   'The park’s classic: a boat pushes about a kilometre into the cave mouth, then there are 15–20 minutes on foot inside. When the river is high the boats stop, so this is the sight most likely to be off the list.',
   'Entry about £4.50 plus about £16.50 for a boat that takes up to 12, so split it with others from the hostel. The dock is in town.',
   '', 'Phong Nha Cave Son Trach', True),
  ('Duck farm in a bomb crater', 'Duck Tang Farm Phong Nha', 'ducks, a buffalo ride and a bomb-crater pond', '2 hours',
   'A family farm where you feed the ducks, try to stay on a water buffalo and fish in a pond that is a Vietnam War bomb crater. It smells of ducks, and the visit includes a meal.',
   'Easiest booked through the hostel.',
   '', 'The Duck Tang Farm Quang Binh', True),
  ('Dark Cave', 'Dark Cave Phong Nha zipline', 'zipline, kayak and mud bath', '3 hours',
   'A zipline into the cave mouth, then swimming, kayaking and a mud bath in the dark. Cold and busy in winter, and it can close when the water is high.',
   'About £13.50 for the full package, about 5 km from town.',
   '', 'Dark Cave Phong Nha', True),
  ('Botanic Garden and Gio Waterfall', 'Phong Nha Botanic Garden Gio waterfall', 'a jungle trail past a waterfall', '1.5 hours',
   'Less a garden than a jungle trail. The short walk to the waterfalls is the part to do; the long loop is nothing special.',
   'About £1.20, around 12 km from town. The road is narrow and steep in places, with a river crossing after rain.',
   '', 'Phong Nha Botanic Garden', False),
  ('Guided expeditions', 'Tu Lan Hang En Son Doong tour', 'Tu Lan, Hang En and Son Doong', '1 to 6 days',
   'The park’s great caves open only to guided treks. Tu Lan is a one-day trek and swim at about £54, Hang En takes two days at about £350–425, and Son Doong, whose chamber runs over 5 km, books about a year ahead at roughly £2,300.',
   'All guided; book through a licensed operator.',
   '', 'Phong Nha Ke Bang National Park', True),
 ],
 eat=[
  ('banh xeo', 'Phong Nha Vegan', 'Phong Nha Vegan Restaurant', 'vegan banh xeo (crisp pancakes with herbs) and local dishes in a small family place a short cycle from the centre; cheap'),
  ('family dinner', 'Homestay dinner', 'Phong Nha homestay family dinner banh xeo', 'banh xeo, mi Quang and fresh spring rolls cooked by your hosts, about £0.90–2.40 a plate'),
  ('noodles', 'Bamboo Chopsticks', 'Bamboo Chopsticks Phong Nha', 'family-run, open 07:00–22:30, with noodles, curries and caramel tofu, about £4–8 a meal'),
  ('chicken', 'The Pub with Cold Beer', 'The Pub with Cold Beer Bong Lai Valley', 'a rural pub in Bong Lai Valley where you catch your own chicken; a novelty, best on a bike loop'),
 ],
 eatnote='',
)

# ================= Da Lat =================
TL[3] = ([('A hill station is found', '1893&ndash;1916'), ('Summer capital', '1927&ndash;1949'), ('Since 1975', '1975 on')], [
 (0, '1893', 'Yersin', 'Alexandre Yersin finds the Lam Vien plateau and the French begin to ask for a highland resort.', 'mount'),
 (0, '1898–99', 'A road and a site', 'A road-building expedition runs; Etienne Tardif proposes the site of today’s town.', 'flag'),
 (0, '1907', 'The first hotel', 'The first hotel is built.', 'coin'),
 (0, '1916', 'A town', 'The Hue court announces the establishment of Da Lat.', 'seal'),
 (1, '1927', 'Lycée Yersin', 'The school opens, and by the 1930s French plans to make Da Lat a summer or federal capital of Indochina are being argued.', 'book'),
 (1, '1933–38', 'Bao Dai’s villa', 'The Third Mansion is built for the family of the last emperor; Governor Jean Decoux’s summer house dates from 1933.', 'crown'),
 (1, '1938', 'The station', 'Da Lat Railway Station is built, and still stands; it was declared a national monument in 2001.', 'train'),
 (1, '1949', 'Bao Dai buys a mansion', 'The emperor buys the First Mansion.', 'coin'),
 (2, '1975', 'Presidents’ summer houses end', 'The mansions had been used as summer residences by South Vietnam’s presidents until 1975.', 'flag'),
 (2, '1990', 'The Crazy House', 'The Hang Nga guesthouse, a tree-shaped fantasy of concrete, opens.', 'tree'),
])
WTD[3] = dict(
 intro='Two or three days: one for the town and the Crazy House, one for canyoning, and one for the countryside. The best of it is outside the centre, so group things by area.',
 ranked=[
  ('Canyoning', 'Dalat canyoning Datanla', 'abseiling and jumping down a waterfall gorge', 'A day',
   'Called the single best thing to do in Da Lat: abseils, cliff jumps and swims through a forested canyon. It usually costs about £22–35 with lunch and gear.',
   'There have been accidents with cheap outfits, so choose an operator on recent reviews, not on price.',
   '', 'Datanla Waterfall Dalat', False),
  ('Langbiang Mountain', 'Langbiang mountain hike Dalat', 'the highest peak around Da Lat', 'Half a day',
   'A hike to the top for views over grassy hills, fields and still lakes in the valley below.',
   '',
   '', 'Langbiang Mountain Dalat', False),
  ('Pongour Waterfall', 'Pongour Waterfall Dalat', 'a wide waterfall out in the countryside', 'Half a day',
   'One travel site says that if you only see one waterfall, it should be this one, ahead of the closer ones. It needs a ride out of town.',
   '',
   '', 'Pongour Waterfall', False),
  ('Cloud-hunting at Hon Bo', 'Hon Bo peak cloud hunting Da Lat', 'Da Lat: a pre-dawn climb above the clouds', 'Dawn',
   'Start climbing by about 4am to reach a ridge for sunrise over a sea of cloud. Hon Bo is the roughest of the main cloud hills; Da Phu is the wild one for camping, with no fee and no facilities.',
   '',
   'Evidence: thin; two or three blog roundups, no recent first-hand report.', 'Hon Bo Peak Da Lat', True),
  ('Crazy House', 'Crazy House Dalat Hang Nga', 'a fantasy building shaped like a tree', 'About an hour',
   'A maze of tunnels, stairs and organic rooms begun by the architect Dang Viet Nga, who trained in Russia. Everyone puts it on the list, and a few pounds covers it.',
   'Best early or late: the corridors are narrow and tour groups arrive mid-morning.',
   '', 'Crazy House Dalat', False),
  ('Bao Dai’s villa', 'Bao Dai Summer Palace Dalat', 'the last emperor’s 1930s villa', '1 hour',
   'A 1930s villa built for Emperor Bao Dai’s family, kept furnished. It adds the colonial side of Da Lat’s story, rather than another imperial palace like Hue’s.',
   '',
   '', 'Bao Dai Summer Palace Dalat', False),
  ('Da Lat Railway Station', 'Da Lat Railway Station', 'an art deco station from 1938', '30 minutes',
   'A short look at a station that is a national monument.',
   '',
   '', 'Da Lat Railway Station', True),
  ('Linh Phuoc Pagoda', 'Linh Phuoc Pagoda Dalat', 'a pagoda covered in mosaic', '1 hour',
   'Named in roundups. Pagodas are the repeat sight of this trip, so it ranks last.',
   '',
   '', 'Linh Phuoc Pagoda Dalat', True),
 ],
 eat=[
  ('grilled rice paper', 'Banh trang nuong', 'Dì Đinh bánh tráng nướng Dalat', 'the “Dalat pizza”, grilled rice paper with egg and toppings, about £0.50–0.75; the night market has dozens of stalls and Di Dinh is named'),
  ('mini pancakes', 'Banh can Co Thuong', 'Bánh căn Cô Thương Dalat', 'small rice cakes cooked in clay moulds, a breakfast dish; the Tang Bat Ho morning street has several'),
  ('chicken rice rolls', 'Banh uot long ga', 'bánh ướt lòng gà Dalat', 'wet rice pancake with chicken, rarely found outside Da Lat, about £0.75–1.20, mid-morning'),
  ('grilled pork', 'Nem nuong Hanh Tam', 'Hạnh Tâm Bún và Nem Nướng Đà Lạt', 'lemongrass pork skewers with a peanut sauce'),
  ('soy milk', 'Hot soy milk', 'sữa đậu nành nóng Dalat', 'warm soy milk from the night-market stalls for about £0.30–0.60'),
 ],
 eatnote='',
)

# ================= Saigon and the Mekong =================
TL[4] = ([('Prey Nokor to Gia Dinh', 'c. 1145&ndash;1859'), ('French Saigon', '1862&ndash;1954'), ('Ho Chi Minh City', '1954 on')], [
 (0, 'c. 1145', 'Prey Nokor', 'The Cham settlement of Baigaur is renamed Prey Nokor after the Khmer empire conquers it.', 'wall'),
 (0, '1620', 'A royal marriage', 'Cambodia’s king gives Prey Nokor to the Nguyen lords.', 'coin'),
 (0, '1698', 'Gia Dinh', 'Nguyen Huu Canh sets up Vietnamese administration and the area is renamed Gia Dinh.', 'flag'),
 (0, '1790', 'The citadel', 'A Vauban-style citadel is built; the French destroy it in 1859 after the Battle of Ky Hoa.', 'swords'),
 (1, '1862', 'The Treaty of Saigon', 'The city is ceded to France and becomes capital of French Cochinchina, until 1949.', 'seal'),
 (1, '1887–1902', 'Capital of Indochina', 'Saigon serves as capital of French Indochina, and does so again from 1945 to 1954.', 'crown'),
 (1, '1949', 'A Vietnamese capital', 'On 14 June it becomes the capital of the State of Vietnam.', 'flag'),
 (2, '1954', 'South Vietnam', 'The Geneva partition leaves Saigon as the capital of South Vietnam.', 'swords'),
 (2, '30 Apr 1975', 'The fall of Saigon', 'The city is captured, ending the Vietnam War.', 'fire'),
 (2, '1976', 'A new name', 'It is renamed Ho Chi Minh City after reunification.', 'star'),
 (2, '2025', 'Much bigger', 'Binh Duong and Ba Ria–Vung Tau merge into the city.', 'seal'),
])
WTD[4] = dict(
 intro='Saigon first, then the delta by bus. The delta works best from two bases rather than rushed.',
 ranked=[
  ('War Remnants Museum', 'War Remnants Museum Ho Chi Minh City', 'Saigon: the American War from the Vietnamese side', '2 hours',
   'Named the city’s most powerful sight: photographs, captured aircraft outside, and the effects of Agent Orange. Expect disturbing images.',
   'Entry is about £2. Take the lower floor last: the exhibit on the global anti-war movement leaves you on a better note.',
   '', 'War Remnants Museum', False),
  ('Cu Chi tunnels', 'Cu Chi tunnels day trip from Saigon', 'Saigon: the Viet Cong’s underground village, 1.5 hours out', 'Half a day',
   'A network of tunnels and chambers you can crawl through, with the wartime story told on site. The most recommended day trip from the city.',
   'Tours run about £13–26 with transport. Most tours bundle it with something else, so check what you are buying.',
   '', 'Cu Chi tunnels', False),
  ('Cai Rang floating market', 'Cai Rang floating market Can Tho', 'Can Tho: wholesale boats at dawn', 'A morning',
   'Stay in Can Tho and go at about 05:30, when the market is busy with wholesalers rather than tourists. Boats loaded with produce jostle for trade.',
   'A guesthouse can book a four-person sampan for about £9 each if two share.',
   '', 'Cai Rang Floating Market', False),
  ('Ben Tre by bike and sampan', 'Ben Tre Mekong homestay cycling coconut', 'the delta: coconut groves and canals', 'A night or two',
   'A working homestay for under £19 a night with meals, cycling backroads through coconut palms and a sampan ride on small canals. The independent-travel guides rate it above the day-trip towns.',
   'Futa buses run from Saigon in about 2.5 hours for roughly £4.50.',
   '', 'Ben Tre Vietnam', False),
  ('Cholon', 'Cholon Chinatown Ho Chi Minh City Thien Hau Temple', 'Saigon: Chinatown, temples and the country’s largest market', 'Half a day',
   'Cholon means “big market”. Binh Tay Market is the largest in Vietnam and Thien Hau Temple honours the sea goddess Mazu.',
   '',
   '', 'Cholon Ho Chi Minh City', False),
  ('Independence Palace and the colonial centre', 'Independence Palace Ho Chi Minh City', 'Saigon: where the war ended in 1975', '2–3 hours',
   'A short walk covers the palace, the French cathedral and the post office. The palace is where the war ended on 30 April 1975.',
   'Entry is about £2. The book stalls behind the post office are a small find.',
   '', 'Independence Palace Ho Chi Minh City', False),
  ('Chau Doc and Sam Mountain', 'Sam Mountain Chau Doc sunset', 'Chau Doc: a border town on the river', 'An afternoon',
   'The last delta stop before the river boat to Phnom Penh. Sam Mountain at sunset is about £2.20 round trip by motorbike taxi, with floating fishing villages and a Cham Muslim village nearby.',
   'The boat to Phnom Penh leaves in the morning and takes about 5 hours.',
   '', 'Sam Mountain Chau Doc', True),
 ],
 eat=[
  ('rice and pork', 'Com tam', 'cơm tấm Sài Gòn', 'broken rice with grilled pork, a Saigon staple for a few pounds'),
  ('banh mi', 'Banh mi', 'bánh mì Sài Gòn Huynh Hoa', 'Saigon’s version is heavier on the filling than Hanoi’s'),
  ('fish noodle soup', 'Bun ca Chau Doc', 'bún cá Châu Đốc market', 'the local fish-and-turmeric noodle soup, best at the stalls outside Chau Doc market'),
  ('street food', 'De Tham street', 'Đề Thám Can Tho street food', 'Can Tho’s strip of restaurants and street stalls near the lake'),
  ('market', 'Ben Thanh Market', 'Ben Thanh Market food', 'Saigon’s covered market; eat at the food stalls and skip the souvenir ones'),
 ],
 eatnote='',
)

# ================= Phnom Penh and Angkor =================
TL[5] = ([('Angkor', 'c. 1113&ndash;1431'), ('Lost and found', '1432&ndash;1992')], [
 (0, 'c. 1113–50', 'Angkor Wat', 'Suryavarman II commissions a temple to Vishnu; construction is dated from 1122 to about 1150.', 'chedi'),
 (0, '1178', 'The Chams sack Angkor', 'Jayavarman VII then restores the empire and builds Angkor Thom and the Bayon, and encourages Buddhism.', 'swords'),
 (0, '1431', 'Ayutthaya', 'The conquest ends the Khmer empire, but Angkor Wat stays inhabited.', 'flag'),
 (1, '1432–34', 'Phnom Penh', 'It becomes the capital after the fall of Angkor; the sources give both years.', 'crown'),
 (1, '1505', 'Abandoned', 'The royal capital is left empty for 360 years.', 'wall'),
 (1, '1586', 'A friar explores', 'The Capuchin Antonio da Madalena visits the ruins.', 'book'),
 (1, '1860', 'Rediscovery', 'Henri Mouhot effectively rediscovers the temple; his work is published in 1864.', 'tree'),
 (1, '1865', 'A capital again', 'Phnom Penh is re-established.', 'crown'),
 (1, '17 Apr 1975', 'The Khmer Rouge', 'They take Phnom Penh and force the evacuation of the city; they are driven out in 1979 by the Vietnamese army.', 'fire'),
 (1, '1992', 'World Heritage', 'Angkor is inscribed, and listed as in danger until 2004.', 'star'),
])
WTD[5] = dict(
 intro='Phnom Penh takes two days at most; Angkor is the reason for the second half and wants three days. The sunrise crowd at Angkor Wat is hard to dodge.',
 ranked=[
  ('Angkor Wat', 'Angkor Wat sunrise', 'Siem Reap: the great temple of the Khmer empire', 'A morning',
   'The largest religious monument in the world and the centre of the pass. Sunrise is the classic start; one writer who tried to dodge the crowd concluded you cannot.',
   'It is also worth returning in the afternoon, when the light is better inside and the sunrise crowd has gone.',
   '', 'Angkor Wat', False),
  ('Tuol Sleng and the Killing Fields', 'Tuol Sleng Genocide Museum Choeung Ek Phnom Penh', 'Phnom Penh: the Khmer Rouge’s prison and one of its execution grounds', 'Half a day to a day',
   'A former school turned into the S-21 prison, then the memorial at Choeung Ek, about 12–17 km out. Heavy, and the most consistently recommended thing in the city.',
   'Entry is about £3.70 for Tuol Sleng and £4.50 for Choeung Ek. A tuk-tuk for the day is about £7.50–11, and the museum’s audio guide is well reviewed.',
   '', 'Tuol Sleng Genocide Museum', False),
  ('Bayon and Angkor Thom', 'Bayon temple Angkor Thom', 'Siem Reap: the temple of the stone faces', 'Half a day',
   'Jayavarman VII’s walled city, entered through gates lined with statues, with the Bayon at its centre: dozens of carved faces.',
   'It fits the “small circuit” with Angkor Wat and Ta Prohm.',
   '', 'Bayon Temple', False),
  ('Ta Prohm or Preah Khan', 'Ta Prohm Preah Khan Angkor', 'Siem Reap: temples held up by tree roots', 'A morning',
   'Ta Prohm is the one in the films, with trees growing through the walls. Preah Khan is a maze of corridors and vaults in the same style, with fewer people.',
   'See one of the two: the sight is the same kind.',
   '', 'Ta Prohm', False),
  ('Banteay Srei', 'Banteay Srei temple Siem Reap', 'Siem Reap: the pink sandstone temple', '1–2 hours',
   'Small, with some of the finest carving in the Khmer world. It lies beyond the main park, so it is quieter than the big temples.',
   'Go early to beat the crowd.',
   '', 'Banteay Srei', False),
  ('Beng Mealea', 'Beng Mealea temple Siem Reap', 'Siem Reap: a ruin the forest has swallowed', '2 hours',
   'A collapsed temple left as the jungle found it, said to be a prototype for Angkor Wat itself. It is outside the pass, about 40 minutes to an hour away, and costs about £3.70 on its own.',
   'It is the most adventurous of the outer temples, and combines with Banteay Srei.',
   '', 'Beng Mealea', False),
  ('Koh Ker', 'Koh Ker Prasat Thom Cambodia', 'Siem Reap: a 10th-century capital with a pyramid temple', 'Full day',
   'The Khmer capital from 921 to 944, UNESCO-listed since 2023, with a stepped pyramid temple and a new walkway to the top.',
   'It needs its own £11 ticket outside the Angkor pass. Beng Mealea is on the way, so the two make one day.',
   'Evidence: moderate on the site; the cost of getting there comes only from tour sellers.', 'Koh Ker Prasat Thom', False),
  ('Cambodia Landmine Museum', 'Cambodia Landmine Museum Siem Reap', 'Siem Reap: a small museum built by a former mine-clearer', 'Half a day with Banteay Srei',
   'A small, mostly open-air museum that grew from Aki Ra’s collection of defused mines; he cleared landmines by hand. Reopened in 2019 after a fire, and rarely crowded.',
   'About 28 km north of Siem Reap on the road to Banteay Srei, so the two pair well; entry is a few pounds at most.',
   'Evidence: moderate; several guides agree on the story, the price conflicts.', 'Cambodia Landmine Museum', False),
  ('Royal Palace and Silver Pagoda', 'Royal Palace Phnom Penh Silver Pagoda', 'Phnom Penh: gilded halls and the royal residence', '2 hours',
   'Manicured gardens and a golden throne hall that contrast with the dusty streets. The National Museum is next door.',
   'About £7.50. It is open 08:00–11:00 and 14:00–17:00, and you need knees and elbows covered.',
   '', 'Royal Palace Phnom Penh', False),
  ('Bokator class', 'Bokator class Phnom Penh Siem Reap', 'Cambodia: the ancient Khmer battlefield martial art', 'A class',
   'Cambodia’s ancient battlefield martial art, nearly lost under the Khmer Rouge and now being revived. Academies in Phnom Penh and Siem Reap have taught visitors.',
   'Older reports list a 30-hour course for about £90; message ahead to check classes still run. Close kin to the Muay Thai fortnight, so a one-off taster is plenty.',
   'Evidence: thin; old press articles only.', 'Bokator Phnom Penh', True),
  ('Tonle Sap floating village', 'Tonle Sap floating village Siem Reap', 'Siem Reap: a village on the lake', 'Half a day',
   'Named as a half-day extra from Siem Reap.',
   '',
   '', 'Tonle Sap floating village', True),
 ],
 eat=[
  ('market lunch', 'Russian Market', 'Russian Market Phnom Penh food', 'a lunch break between Tuol Sleng and the Killing Fields, by the market stalls'),
  ('national dish', 'Fish amok', 'fish amok Khmer', 'fish steamed in a banana leaf with coconut and spices, the dish to try'),
  ('noodle soup', 'Kuy teav', 'kuy teav Phnom Penh breakfast', 'the Khmer pork noodle soup eaten for breakfast'),
  ('bar and live music', 'Beatnik', 'Beatnik Siem Reap bar', 'a bar with live music, often jazz, spilling out on to the street'),
 ],
 eatnote='',
)

# ================= Southern Laos =================
TL[6] = ([('After Lan Xang', '18th century on'), ('Now', '2001 on')], [
 (0, '18th c.', 'Champasak', 'The kingdom of Champasak emerges as one of three principalities that succeeded Lan Xang.', 'crown'),
 (0, '1935', 'Pakse’s temples', 'Wat Luang and Wat Tham Fai are built in the town.', 'chedi'),
 (1, '14 Dec 2001', 'Wat Phou', 'The Khmer temple complex is inscribed as a UNESCO World Heritage Site, the second in Laos.', 'star'),
])
WTD[6] = dict(
 intro='Two bases: the islands for a few slow days, Pakse for the plateau. Pakse itself is unremarkable and mostly a hub, so the best things are all out of town.',
 ranked=[
  ('Bolaven Plateau loop', 'Bolaven Plateau loop Pakse', 'Pakse: waterfalls and coffee farms on a cool plateau', 'A day or two',
   'A loop of waterfalls like Tad Yeung and Tad Lo and coffee farms, called one of the best experiences in Laos. December to February is sunny and cool, even cold, on the plateau.',
   'Usually done by scooter, on a short loop or a long one. Best not rushed: you want time for the swims and the coffee farmers.',
   '', 'Bolaven Plateau', False),
  ('Li Phi falls on Don Khon', 'Li Phi Falls Don Khon', 'Don Khon: rapids on the island’s west edge', 'Half a day',
   'The main attraction of Don Khon: rugged falls where the Mekong pours through rock channels.',
   'The 20,000 kip toll for the bridge from Don Det, about £0.70, also gets you in to the waterfalls.',
   '', 'Li Phi Falls', False),
  ('Irrawaddy dolphins', 'Irrawaddy dolphins Si Phan Don Don Sanlat', 'south of Don Sanlat: a critically endangered pod', 'A morning',
   'The one pod in the islands lives just south of Don Sanlat, close to the Cambodian border. Dolphins usually show from December to May.',
   '',
   '', 'Irrawaddy dolphins Si Phan Don', False),
  ('Cycle Don Det and Don Khon', 'cycling Don Det Don Khon bridge rice fields', 'the two islands joined by a bridge', 'A day',
   'Bikes rent from guesthouses. Quiet lanes between rice fields, with few vehicles on either island.',
   '',
   '', 'Don Khon', False),
  ('A hammock day', 'Don Det hammock Mekong sunset', 'Don Det: slow riverside days', 'A day',
   'The honest answer from several guides: the islands are a great place to kick back and do nothing. A bungalow with a hammock and a Mekong sunset counts as the activity.',
   '',
   '', 'Don Det', False),
 ],
 eat=[
  ('coffee', 'Bolaven coffee', 'Bolaven Plateau coffee Pakse cafe', 'the plateau’s main crop; farms on the loop pour it'),
  ('Lao dish', 'Laap', 'laap Pakse', 'minced meat or fish salad with herbs and toasted rice, with sticky rice'),
  ('baguette', 'Khao jee', 'khao jee Laos baguette', 'the French-legacy baguette sandwich sold in the mornings'),
 ],
 eatnote='',
)

# ================= Dien Bien Phu and Sapa =================
TL[9] = ([('Dien Bien Phu', '1954'), ('Sapa', '1903&ndash;1920')], [
 (0, '13 Mar 1954', 'The battle begins', 'Viet Minh forces attack Beatrice, which is overrun by about 01:00 on 14 March; Gabrielle is abandoned the next morning.', 'swords'),
 (0, '30 Mar', 'Dominique and Eliane', 'Dominique 1 and 2 fall on 30 March and Eliane 1 is taken that night; the French retake it on 10 April.', 'fire'),
 (0, '1–6 May', 'The last strongholds', 'Dominique 3 is overrun on 1 May; Eliane 2, the hill now called A1, falls on 6 May after a mine blast.', 'mount'),
 (0, '7 May', 'Surrender', 'The last position, Lily, surrenders that night.', 'flag'),
 (0, '8 May', 'Geneva', 'The Geneva Conference opens the next day; its July agreement splits Vietnam at the 17th parallel.', 'seal'),
 (1, '1903', 'A name on a map', 'An Indochina Geographical Service expedition identifies the area.', 'mount'),
 (1, '1909', 'A sanatorium', 'The first sanatorium is built.', 'coin'),
 (1, '1912', 'A garrison', 'A military garrison is established, and a tourist office follows in 1917.', 'wall'),
 (1, '1918', 'Villas', 'French residents begin to build villas.', 'tree'),
 (1, '1920', 'The railway', 'The Hanoi–Lao Cai line is completed and Sa Pa becomes a summer retreat.', 'train'),
])
WTD[9] = dict(
 intro='Dien Bien Phu is a one-day stop on the way, and Sapa is where the days go. Everything for Dien Bien Phu sits within a few kilometres, so one day covers it.',
 ranked=[
  ('Muong Hoa Valley trek', 'Muong Hoa Valley trek Lao Chai Ta Van Sapa', 'Sapa: Y Linh Ho, Lao Chai and Ta Van through the terraces', 'A full day',
   'The classic: about 10 km down the valley past Black Hmong and Giay villages, with the river below the rice terraces. If you only do one thing in Sapa, it is this.',
   'Most people arrange a pickup from Ta Van at the end to skip the final ascent. It can be walked without a guide.',
   '', 'Muong Hoa Valley Sapa', False),
  ('Dien Bien Phu Victory Museum', 'Dien Bien Phu Victory Museum', 'Dien Bien Phu: the 1954 battle explained', '1–2 hours',
   'Start here, in the morning: the context makes the ground readable. The panoramic mural is the highlight, with good English captions.',
   'Do the museum first, then A1 Hill, the bunker and the cemetery on foot or by short ride.',
   '', 'Dien Bien Phu Victory Museum', False),
  ('A1 Hill', 'A1 Hill Dien Bien Phu', 'Dien Bien Phu: the fiercest strongpoint, Eliane 2', '1 hour',
   'Preserved trenches and the huge crater of a 960-kilogram underground mine that ended the fighting on this hill.',
   '',
   '', 'A1 Hill Dien Bien Phu', False),
  ('A night in a village homestay', 'Ta Van homestay Sapa', 'Sapa: a family home in Ta Van or Ban Ho', 'One night',
   'Described as one of the most memorable things in Sapa: a home run by a local ethnic family, with dinner and a bed in the valley.',
   'The trek ends in Ta Van, so a night there fits.',
   '', 'Ta Van Sapa', False),
  ('Ta Van to Giang Ta Chai', 'Giang Ta Chai waterfall Ta Van trek', 'Sapa: the quieter alternative through Red Dao land', '3–4 hours',
   'A less crowded version of the valley walk, passing a waterfall and a suspension bridge.',
   '',
   '', 'Giang Ta Chai Sapa', False),
  ('Fansipan', 'Fansipan Sapa', 'Sapa: Indochina’s highest peak', 'A day or two',
   'At 3,143 m, reached by cable car or by trek. Lonely Planet’s suggestion is to trek Pu Ta Leng or Bach Moc Luong Tu instead, in the same range, if you want a quieter mountain.',
   'The cable car makes it a view rather than a climb.',
   '', 'Fansipan', False),
  ('De Castries bunker and the cemetery', 'De Castries bunker Dien Bien Phu', 'Dien Bien Phu: the French command post, recreated', '1 hour',
   'Lonely Planet calls the bunker recreated, with little to see beyond a tank and a few relics. The Vietnamese cemetery opposite the museum is the more moving stop.',
   '',
   '', 'De Castries Bunker Dien Bien Phu', True),
  ('Sapa Culture Museum', 'Sapa Culture Museum', 'Sapa: Hmong and Dao heritage, free', '1 hour',
   'A small free museum that gives context for the villages you have walked through.',
   '',
   '', 'Sapa Culture Museum', True),
 ],
 eat=[
  ('hotpot', 'Black chicken hotpot', 'black chicken hotpot Sapa', 'mountain-farmed hen in an herbal broth'),
  ('stew', 'Thang co', 'thắng cố Sapa', 'Hmong horse-meat stew, an acquired taste'),
  ('cakes', 'Buckwheat cakes', 'buckwheat cake Sapa', 'a local snack from the town stalls'),
 ],
 eatnote='',
)

# ================= Ha Giang =================
TL[10] = ([('The Happiness Road', '1959&ndash;1965'), ('The loop', 'now')], [
 (0, '1959', 'Work begins', 'Youth volunteer brigades and local labourers start cutting the road above the Nho Que gorge, with hand tools.', 'mount'),
 (0, '1959–65', 'Sixteen peoples', 'More than 1,300 youth volunteers and more than 1,000 civilians, including Hmong, Tay, Dao, Nung, Pu Peo and Lo Lo people from 16 ethnic groups, build it; the cliff section alone takes nearly two years.', 'tree'),
 (0, '1965', 'Finished', 'The Happiness Road crests at about 1,500 m, and runs for about 20 km above the gorge.', 'flag'),
 (1, 'Now', 'The loop', 'A circuit of 350–400 km through Quan Ba, Yen Minh, Dong Van and Meo Vac, ridden in three or four days.', 'seal'),
])
WTD[10] = dict(
 intro='Passenger only, on an easy rider with a small operator chosen on recent reviews: about £160–215 for three days and two nights. A 19-year-old British tourist died on an easy-rider tour in April 2026, so the driver matters more than the price.',
 ranked=[
  ('Ma Pi Leng Pass', 'Ma Pi Leng Pass Ha Giang', 'a cliff road above the Nho Que gorge, the loop’s showpiece', 'Part of day 2',
   'Hairpins hugging sheer cliffs with a turquoise river far below. Every guide calls it the most magnificent stretch of the loop.',
   'It was cut by hand by volunteers in the 1960s. Allow 30–45 minutes at the main viewpoints.',
   '', 'Ma Pi Leng Pass', False),
  ('Nho Que River', 'Nho Que River boat Ha Giang Tu San Canyon', 'the gorge below Ma Pi Leng, from the water', 'A morning',
   'A boat or raft ride on the emerald river looks up at the pass from the bottom. Some trips add kayaking through Tu San Canyon.',
   '',
   '', 'Nho Que River', False),
  ('Quan Ba Heaven Gate', 'Quan Ba Heaven Gate Ha Giang', 'the first big viewpoint over the Twin Mountains', '30–45 minutes',
   'The entrance to the Dong Van Karst Plateau, with a view over the twin hills and the valleys.',
   'It comes early on day 1.',
   '', 'Quan Ba Heaven Gate', False),
  ('Dong Van Old Town', 'Dong Van Old Town Ha Giang', 'a stone-walled market town near the border', 'An evening',
   'Old quarter streets and cafés, and the usual overnight stop on the loop.',
   'The Sunday markets here and at Meo Vac are the busiest and most local.',
   '', 'Dong Van Old Town', False),
  ('Lung Cu Flag Tower', 'Lung Cu Flag Tower Ha Giang', 'the northernmost point of Vietnam', 'About 1 hour',
   'A flag point near the Chinese border, one of the big viewpoints included on the classic route.',
   '',
   '', 'Lung Cu Flag Tower', False),
  ('Tham Ma Pass', 'Tham Ma Pass Ha Giang', 'an S-shaped road between Yen Minh and Dong Van', '15 minutes',
   'A winding S of road, a quick photo stop on the way.',
   '',
   '', 'Tham Ma Pass Ha Giang', False),
  ('Hmong King’s Palace', 'Hmong King Palace Sa Phin Ha Giang', 'a stone mansion from the Vuong family', '1 hour',
   'Named among the famous stops on the classic route.',
   '',
   '', 'Hmong King Palace Sa Phin', True),
 ],
 eat=[
  ('breakfast', 'Pho', 'pho breakfast Ha Giang', 'the loop starts with a bowl before the ride'),
  ('honey', 'Buckwheat flower honey', 'buckwheat flower honey Ha Giang', 'a local product from the markets'),
 ],
 eatnote='',
)
