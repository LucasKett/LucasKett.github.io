import re, os, shutil, sys, urllib.parse as U
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
import sketches as SKM
SRC=HERE+'/master.html'
OUT=os.path.join(HERE,'..')
IMG=HERE+'/img'
s=open(SRC).read()

# ---------- extract CSS, hat symbol ----------
css=re.search(r'<style>(.*?)</style>',s,re.S).group(1)
i=s.find('<g id="hat"')
depth=0; j=i
for m in re.finditer(r'<g\b|</g>',s[i:]):
    depth+= 1 if m.group(0)=='<g' else -1
    if depth==0: j=i+m.end(); break
hat=s[i:j]
print('hat',len(hat))

# ---------- helpers ----------
def gq(q): return 'https://www.google.com/search?q='+U.quote_plus(q)
def mq(q): return 'https://www.google.com/maps/search/?api=1&amp;query='+U.quote_plus(q)
def gbp(t):
    t=re.sub(r'(?:US)?[\$€฿]\s?[\d,\.]+(?:\s?[–-]\s?[\d,\.]+)?\s*\((£[^)]*)\)',r'\1',t)
    t=re.sub(r'[\d,]+–[\d,]+ kip \((£[^)]*)\)',r'\1',t)
    return t
def L(txt):
    txt=gbp(txt)
    def r(m):
        a=m.group(1); q=m.group(2) or a
        return '<a href="%s">%s</a>'%(gq(q).replace('&','&amp;'),a)
    return re.sub(r'\[\[([^\]|]+)(?:\|([^\]]+))?\]\]',r,txt)
def M(q): return '<a href="%s">Map</a>'%mq(q)

# ---------- chapters ----------
C=[]
def ch(**k): C.append(k)

ch(t='Hanoi',sub='capital city of lakes and a thousand-year-old Old Quarter',d='22 – 27 December',frm='2026-12-22',to='2026-12-27',
 you='Hanoi (about eight million people) is a city arranged around a lake, its Old Quarter streets each once named for the trade sold in them.',
 nxt='Ninh Binh, 27 Dec: limousine bus 1 h 10 to 2 h, $7–10 (£5–8).',
 beds=[('Hanoi Backpackers Hostel & Rooftop Bar','party hostel by the lake, dorms from about $7 (£5)','Hanoi Backpackers Hostel and Rooftop Bar Hanoi')],
 wx='Cool and drizzly, December to January; bring a layer.',
 legs=['<b>27 Dec</b> Hanoi → Ninh Binh: limousine bus 1 h 10 to 2 h, $7–10 (£5–8); soft-seat train £4–6. Reviews of [[12go]] bookings are mixed (drop-off swaps, delays).'],
 see=['[[Temple of Literature|Temple of Literature Hanoi]] (Vietnam’s first university, 1070)','[[Hỏa Lò Prison|Hoa Lo Prison Hanoi]] (colonial jail turned museum)','[[Hoàn Kiếm Lake|Hoan Kiem Lake Hanoi]] (the old heart of the city, best on foot after dark)','26 Dec: [[tailor measurements|made to measure suit tailor Hanoi]] if the suit happens here (my guess; Hoi An is the alternative).'],
 eat='[[bún chả|bun cha Hanoi]] (grilled pork, noodles), [[phở|pho Hanoi]], [[cà phê trứng|egg coffee Hanoi]] (egg-yolk coffee)',
 join=('24–25 December','Christmas with strangers','Pick a social Old Quarter hostel and join its Christmas crawl or dinner; [[Mad Monkey Hanoi]], [[Hanoi Backpackers Hostel]] and [[Old Quarter View|Old Quarter View Hostel Hanoi]] are the usual party picks.','Evidence: travel guides only; no first-hand 2025–26 accounts found.'))

ch(t='Ninh Binh',sub='a river valley of limestone towers and rowed caves',d='27 – 29 December',frm='2026-12-27',to='2026-12-29',
 you='Ninh Binh (around 160,000 people) was the capital of Vietnam for a few decades around the year 1000, and the countryside south of it is a drowned karst landscape of rice paddies and rock spires.',
 nxt='Hue, 29 Dec: overnight sleeper bus 11–12 h, €24–25 (£21).',
 beds=[('The Luna Tam Coc Hostel','rated 8.8 from 148 reviews, £11 for 2 nights, Booking.com','The Luna Tam Coc Hostel Ninh Binh'),('Trang An Freedom Hood','fallback, £10 for 2 nights','Trang An Freedom Hood Ninh Binh')],
 wx='Cool and misty; a low sky over the rocks.',
 legs=['<b>27 Dec</b> Hanoi → Ninh Binh: limousine bus 1 h 10 to 2 h, $7–10 (£5–8).','<b>29 Dec</b> Ninh Binh → Hue: sleeper bus ([[HK Buslines]] or [[G8|G8 sleeper bus Vietnam]]) about 11–12 h overnight, €24–25 (£21). The train takes about 11.5 h from US$21 (£16); skip the £70+ cabin trains.'],
 see=['[[Tam Coc|Tam Coc boat ride]] (rowed through three low caves between paddies)','[[Hang Mua|Hang Mua viewpoint]] (about 500 stone steps to a ridge over the valley)'],
 eat='[[dê núi|dê núi Ninh Binh]] (mountain goat, the local pride), [[cơm cháy|com chay Ninh Binh]] (crisp scorched rice)')

ch(t='Hue & Hoi An',sub='an imperial citadel, then a town of silk and lanterns',d='29 December – 6 January',frm='2026-12-29',to='2027-01-06',
 you='Hue (about 650,000 people) was the Nguyen emperors’ capital until 1945; Hoi An (around 120,000) was a major spice and ceramics port, and its merchant houses survive almost intact.',
 nxt='Da Lat, 6 Jan: overnight sleeper bus 13–17 h, $15–23 (£12–17).',
 beds=[('Amy Hostel Hue','£8 for 2 nights, Booking.com (no rating shown)','Amy Hostel Hue'),('Bonjour Hostel','Hue fallback, £7','Bonjour Hostel Hue'),('Dom Hostel and Bar','Hoi An, runs pub crawls, £11 for 2 nights','Dom Hostel and Bar Hoi An'),('Two Horses Hostel','Hoi An fallback, £12','Two Horses Hostel Hoi An')],
 wx='Rainy and cool in Hue; mild with showers in Hoi An.',
 legs=['<b>29 Dec</b> Ninh Binh → Hue: sleeper bus about 11–12 h, €24–25 (£21).','<b>31 Dec</b> Hue → Hoi An: bus 3–3.5 h through the tunnel, $8–11 (£6–8). The Hai Van Pass needs a private car or tour; trains stop at Da Nang.','<b>6 Jan</b> Hoi An → Da Lat: sleeper bus 13–17 h, $15–23 (£12–17). Fallback: flight Da Nang → Da Lat about 1 h 05, from about $40 (£30).'],
 see=['[[Imperial Citadel|Imperial City Hue]] (walled palace compound)','[[Khải Định tomb|Khai Dinh Tomb]] (mosaic-lined tomb outside Hue)','[[Old Town lanterns|Hoi An Ancient Town lanterns]] (the yellow lane by the river after dark)','[[An Bang Beach]] (a short bike ride from town)','[[Suit tailoring|tailor suit Hoi An]] only if it is not done in Hanoi: navy or mid-blue linen look, half-lined with a bold lining (the Hoi An location is my guess).'],
 eat='[[bún bò Huế|bun bo Hue]] (spicy beef noodle soup), [[bánh bèo|banh beo Hue]] (steamed rice saucers), [[cao lầu|cao lau Hoi An]] (Hoi An’s own noodles), [[bánh mì Hội An|banh mi Hoi An]]',
 join=('31 December','New Year’s Eve in Hoi An','Dom Hostel runs pub crawls and the old town fills for the night. No dated listing found; New Year’s Eve here is my guess.','Evidence: hostel listing only.'))

ch(t='Da Lat',sub='a cool hill town of pines, French villas and canyons',d='6 – 11 January',frm='2027-01-06',to='2027-01-11',
 you='Da Lat (about 260,000 people) sits at 1,500 metres and was founded by the French as a hill station; it is Vietnam’s flower-and-coffee town and its adventure capital.',
 nxt='Saigon, 11 Jan: bus 7–8 h, $11–17 (£9–13).',
 beds=[('Mooka’s Home (Backpackers)','rated 9.5 from 863 reviews, £12 for 2 nights, Booking.com','Mooka’s Home Backpackers Da Lat'),('Dalat Peace Backpackers','fallback, £6 for 2 nights','Dalat Peace Backpackers')],
 wx='Dry and cool; chilly nights at altitude.',
 legs=['<b>6 Jan</b> Hoi An → Da Lat: sleeper bus 13–17 h, $15–23 (£12–17).','<b>11 Jan</b> Da Lat → Saigon: [[Thanh Buoi|Thanh Buoi bus]] or [[Futa|Futa Bus Lines]] bus 7–8 h, $11–17 (£9–13).'],
 see=['[[Datanla canyoning|Datanla canyoning]] (abseiling and jumping through a waterfall gorge)','[[Crazy House|Crazy House Da Lat]] (a fantasy guesthouse that looks grown, not built)'],
 eat='[[bánh tráng nướng|banh trang nuong Da Lat]] (rice-paper “pizza” grilled on charcoal), [[nem nướng|nem nuong Da Lat]] (grilled pork rolls)')

ch(t='Saigon & Mekong',sub='a motorbike metropolis, then the river delta',d='11 – 19 January',frm='2027-01-11',to='2027-01-19',
 you='Saigon, formally Ho Chi Minh City (about nine million people), is Vietnam’s commercial engine; south of it the Mekong splits into a web of canals and orchards.',
 nxt='Phnom Penh, 19 Jan: minibus from Chau Doc 7–8 h, $20–33 (£15–25).',
 beds=[('9 Hostel and Bar','£11 for 2 nights, Booking.com (no rating shown)','9 Hostel and Bar Saigon'),('Vy Da Central Market Hostel','fallback, £11','Vy Da Central Market Hostel Saigon')],
 wx='Hot and dry.',
 legs=['<b>11 Jan</b> Da Lat → Saigon: bus 7–8 h, $11–17 (£9–13).','Saigon → Can Tho (Mekong river city): [[Futa|Futa Bus Lines]] bus 3.5–4 h, $7–8 (£5–6).','Can Tho → Chau Doc (border town on the river): bus about 3 h, $5–10 (£4–8).','<b>19 Jan</b> Chau Doc → Phnom Penh: minibus 7–8 h, $20–33 (£15–25); the ferry is $49–51 (£37–38), 5 h, one a day. Skipping the delta, Saigon → Phnom Penh direct is [[Giant Ibis]] 6–7 h, $18–28 (£14–21).'],
 see=['[[War Remnants Museum|War Remnants Museum]]','[[Cu Chi tunnels]] (the wartime underground village, half a day out)','[[Chợ Lớn|Cholon Saigon]] (the Chinatown quarter with its old temples)','[[Cai Rang floating market|Cai Rang floating market]] (Can Tho, wholesale boats at dawn)','[[Bến Tre canals|Ben Tre canals]] (coconut country by sampan)','The split of days between Saigon and the delta is my guess.'],
 eat='[[bánh mì|banh mi Saigon]], [[hủ tiếu|hu tieu Saigon]] (pork and noodle soup, the southern breakfast)',
 join=('a night out','Techno in Saigon','Obs and Arcan are the clubs worth looking at for underground techno; no dated event found for these weeks.','Evidence: none dated; check [[Obs|Obs Saigon club]] and [[Arcan|Arcan Saigon club]] nearer the time.'))

ch(t='Phnom Penh & Angkor',sub='a riverside capital, then the greatest temple city',d='19 – 26 January',frm='2027-01-19',to='2027-01-26',
 you='Phnom Penh (about two million people) sits where the Mekong and Tonle Sap meet, and carries the Khmer Rouge years openly; Siem Reap (around 250,000) is the gateway to Angkor, built by the Khmer kings from the 9th century.',
 nxt='Don Det, 26 Jan: direct minivan 8–11 h, $21–25 (£16–19).',
 beds=[('Bliss & Beats Hostel','rated 8.1 from 1,203 reviews, £10 for 2 nights, Booking.com','Bliss and Beats Hostel Phnom Penh'),('The Place Hostel','Phnom Penh fallback, £12','THE PLACE Hostel Phnom Penh'),('Lub d Siem Reap','rated 9.4 from 1,131 reviews, £15 for 3 nights','Lub d Siem Reap'),('White Rabbit Hostel','Siem Reap fallback, 8.6 from 842 reviews, £12','White Rabbit Hostel Siem Reap')],
 wx='Dry season: hot afternoons, bright mornings.',
 legs=['<b>19 Jan</b> Chau Doc → Phnom Penh: minibus 7–8 h, $20–33 (£15–25).','<b>21 Jan</b> Phnom Penh → Siem Reap: [[Giant Ibis]] about 6 h, $16–21 (£12–16).','<b>26 Jan</b> Siem Reap → Don Det: direct minivan 8–11 h, $21–25 (£16–19).','Angkor pass: 3-day $62 (£47), usable on any three days within ten; 1-day $37 (£28). Buy from the official [[angkorenterprise.gov.kh|Angkor Enterprise ticket site]].'],
 see=['[[Tuol Sleng|Tuol Sleng Genocide Museum]] (a school turned prison; sombre and essential)','[[Royal Palace|Royal Palace Phnom Penh]] (silver-floored pagoda and throne hall)','[[Angkor Wat|Angkor Wat sunrise]] (sunrise over the main causeway)','[[Bayon|Bayon temple]] (200 stone faces), [[Ta Prohm]] (temple strangled by roots)','[[Beng Mealea]] (jungle ruin, half-collapsed), [[Banteay Srei]] (small pink-sandstone carvings)'],
 eat='[[fish amok|fish amok Cambodia]] (coconut fish steamed in banana leaf), [[num banh chok|num banh chok Siem Reap]] (Khmer noodles, a morning dish)')

ch(t='Southern Laos',sub='four thousand islands and a coffee plateau',d='26 January – 1 February',frm='2027-01-26',to='2027-02-01',
 you='Don Det is one of the Si Phan Don (“four thousand islands”), a hammock-and-bicycle stretch of the Mekong near the Cambodian border; Pakse (about 90,000 people) is the market town below the Bolaven Plateau.',
 nxt='Chiang Mai, 1–2 Feb: night bus to Vientiane 12 h, $22 (£16.50), then bus 13.5 h, ฿1,290 (£29).',
 beds=[('Crazy Gecko Dondet','rated 8.3 from 187 reviews, guesthouse, £37 for 2 nights, Booking.com','Crazy Gecko Don Det'),('KhounSap Guesthouse','fallback, £15 for 2 nights; only 3 reviews, thin evidence','KhounSap Guesthouse Don Det'),('KL’s Coffee & Hostel','Pakse, £7 for 2 nights, Booking.com (no rating shown)','KL’s Coffee and Hostel Pakse'),('Pakse Green Adventure Hostel Two','Pakse alternative, £8','Pakse Green Adventure Hostel Two')],
 wx='Dry and hot; cooler by the river at night.',
 legs=['<b>26 Jan</b> Siem Reap → Don Det: direct minivan 8–11 h, $21–25 (£16–19). To Pakse instead: about $30 (£23), 10 h.','Don Det → Pakse: about 2.5 h, $11 (£8).','<b>31 Jan</b> Pakse → Vientiane: night bus about 12 h, $22 (£16.50). Flying is about 1 h; price not found.','<b>1 Feb</b> Vientiane → Chiang Mai: bus via Nong Khai (border town) about 13.5 h, ฿1,287–1,293 (£29), arriving 2 Feb. The flight from ฿4,052 (£93) is not worth it.'],
 see=['[[Don Det|Don Det Laos]] by bicycle (lanes, rice paddies, the [[old French railway bridge|Don Det Don Khon railway bridge]]) and the sunset from the island’s western shore','[[Bolaven Plateau|Bolaven Plateau]] (waterfalls and coffee farms, a day out of Pakse)'],
 eat='[[laap|laap Laos]] (minced meat salad, the national dish), [[grilled Mekong fish|grilled Mekong fish Don Det]]')

ch(t='Chiang Mai',sub='a walled northern capital, and two weeks of Muay Thai',d='1 – 19 February',frm='2027-02-01',to='2027-02-19',
 you='Chiang Mai (roughly 130,000 in the city proper) was founded in 1296 as capital of the Lanna kingdom; its moat and walls still frame the old city, and its gyms train fighters from everywhere.',
 nxt='Luang Prabang, 19 Feb: two-day slow boat, about £55–65 (my estimate).',
 beds=[('Green Sleep Hostel','£25 for 3 nights, Booking.com (no rating shown)','Green Sleep Hostel Chiang Mai'),('Thunder Bird Hostel','alternative, £24 for 3 nights','Thunder Bird Hostel Chiang Mai')],
 wx='Dry; hot afternoons, and burning-season haze, so check the air-quality index.',
 legs=['<b>1 Feb</b> Vientiane → Chiang Mai: bus about 13.5 h, ฿1,290 (£29), arriving 2 Feb.','<b>19 Feb</b> Chiang Mai → Chiang Khong → slow boat to Luang Prabang, two days with a night in Pak Beng (river village). The only price found is Expedia’s two-day transfer from Chiang Rai at £64; doing it yourself via Chiang Khong is probably cheaper (my guess). Lao visa on arrival about $40 (£30).'],
 see=['[[Muay Thai camp|Muay Thai camp Chiang Mai]] for about two weeks, roughly 3–17 Feb: single sessions run ฿300–600 (£7–14), and month stays are 20–40% cheaper. Many camps include a bed. Camps to compare: [[Lanna Muay Thai]] and [[Santai Muay Thai]] (names from memory, not checked).','[[Flower Festival|Chiang Mai Flower Festival]] (floats and parades in the old city, about 5–7 Feb; dates approximate)'],
 eat='[[khao soi|khao soi Chiang Mai]] (coconut curry noodles), [[sai oua|sai oua Chiang Mai]] (herby northern sausage)',
 join=('about 5–7 February','Flower Festival','A weekend of floral floats and street stalls through the old city; dates are approximate.','Evidence: annual tradition, 2027 dates not confirmed.'))

ch(t='Slow Boat & Nong Khiaw',sub='two days down the Mekong, then a river valley with no road noise',d='19 – 28 February',frm='2027-02-19',to='2027-02-28',
 you='Luang Prabang (about 56,000 people) is a UNESCO-listed old royal capital with gilded temples; Nong Khiaw is a village at the foot of limestone cliffs on the Nam Ou, where the river road ends.',
 nxt='Dien Bien Phu, 28 Feb: bus about 12 h, ~$35 (£26); reports vary widely.',
 beds=[('Mad Monkey Luang Prabang','£13 for 1 night, Booking.com','Mad Monkey Luang Prabang'),('Luang Prabang Sunset Hostel','fallback, £7','Luang Prabang Sunset Hostel'),('Meexok','Nong Khiaw guesthouse, rated 8.6 from 587 reviews, £35 for 2 nights (private rooms about £18 a night)','Meexok Nong Khiaw'),('Alounthong Guesthouse','fallback, rated 9.7 from only 19 reviews, £37 for 2 nights','Alounthong Guesthouse Nong Khiaw')],
 wx='Cool mornings, smoky afternoons in the burning season.',
 legs=['<b>19 Feb</b> Chiang Mai → Luang Prabang: slow boat, two days, about £55–65 (my estimate).','<b>21 Feb</b> Luang Prabang → Nong Khiaw: minivan 3–4 h, $10–13 (£8–10), often 1.5–2 h late.','Nong Khiaw → Muang Ngoi (car-free riverside village): boat 1–1.5 h, 25,000–70,000 kip (£1–3); sources disagree.','<b>28 Feb</b> Nong Khiaw → Dien Bien Phu: bus about 12 h, around $35 (£26). Reports run from 11 to 22 h with bad roads in early 2026, and whether there is an overnight break is unverified; thin evidence.'],
 see=['[[Kuang Si Falls]] (turquoise tiered pools near Luang Prabang)','[[Pha Daeng|Pha Daeng Peak]] (steep viewpoint above Nong Khiaw)','[[Kayaking the Nam Ou|Nam Ou kayaking Nong Khiaw]], and the [[Muang Ngoi|Muang Ngoi Neua]] retreat'],
 eat='[[jeow bong|jeow bong Luang Prabang]] (chilli-buffalo-skin paste), [[kai pen|kai pen Nong Khiaw]] (fried Mekong river weed)')

ch(t='Dien Bien Phu & Sapa',sub='a battlefield valley, then terraces in the cloud',d='28 February – 6 March',frm='2027-02-28',to='2027-03-06',
 you='Dien Bien Phu is where Vietnamese forces defeated the French in 1954, ending colonial rule; Sapa (about 36,000 people) is a Hmong and Dao hill town above terraced valleys on the edge of the Hoang Lien range.',
 nxt='Ha Giang, 6 Mar: evening bus 6 h, $9–13 (£7–10).',
 beds=[('Sapa Backpacker Hostel','£20 for 2 nights, Booking.com (no rating shown)','Sapa Backpacker Hostel'),('SAPA HUB hostel','fallback, £11 for 2 nights','SAPA HUB hostel Sapa')],
 wx='Cold and misty, often hovering near freezing at night.',
 legs=['<b>28 Feb</b> Nong Khiaw → Dien Bien Phu: bus about 12 h, around $35 (£26); evidence thin.','<b>1 Mar</b> Dien Bien Phu → Sapa: overnight sleeper bus about 9 h (e.g. 17:30 to 02:30), $13–19 (£10–14). No bed in Dien Bien Phu is planned; the sleeper is the bed.','<b>6 Mar</b> Sapa → Ha Giang: bus about 6 h, $9–13 (£7–10), evening departures (about 17:00 to 23:00).'],
 see=['[[Dien Bien Phu battlefield museum|Dien Bien Phu battlefield museum]] and [[A1 Hill|A1 Hill Dien Bien Phu]] (the fortress trenches)','[[Lao Chai to Ta Van trek|Lao Chai Ta Van trek]] (a day through villages and terraces)','[[Fansipan|Fansipan Sapa]] is optional (the cable car to Indochina’s highest peak)'],
 eat='[[black-chicken hotpot|black chicken hotpot Sapa]] (mountain-farmed hen in herbal broth), [[thắng cố|thang co Sapa]] (Hmong horse-meat stew, an acquired taste), [[buckwheat cakes|buckwheat cake Sapa]]')

ch(t='Ha Giang',sub='the far-north loop, passenger only',d='6 – 9 March',frm='2027-03-06',to='2027-03-09',
 you='Ha Giang is Vietnam’s northernmost province, a limestone plateau of switchback passes and Hmong villages along the Chinese border; the loop through it is three days of mountain road.',
 nxt='Hanoi, 9 Mar: night sleeper bus about 6 h, $10–15 (£8–11).',
 beds=[('Ha Giang Loop Hostel & Tours','£6 for 1 night, Booking.com','Ha Giang Loop Hostel and Tours')],
 wx='Cool and misty.',
 legs=['<b>6 Mar</b> Sapa → Ha Giang: bus about 6 h, $9–13 (£7–10), arriving about 23:00.','<b>9 Mar</b> Ha Giang → Hanoi: night sleeper bus about 6 h, $10–15 (£8–11), arriving 04:00–06:00 on 10 Mar.'],
 see=['The 3-day, 2-night [[Ha Giang Loop]] as a passenger on an [[easy rider|Ha Giang easy rider]] (a local driver on his own bike): about $215–290 (£160–215). Self-drive is out. Choose a small operator with recent first-hand reviews; I have not researched operators.','Safety: a 19-year-old British tourist died on an easy-rider tour in April 2026, so the choice of driver matters.'],
 eat='Local buckwheat flower honey and thang co in the markets; evidence for specific places not researched.')

ch(t='Hanoi & Australia',sub='the long way round, then a Singapore layover',d='9 – 13 March',frm='2027-03-09',to='2027-03-13',
 you='Back in Hanoi for three nights before the last jump; the night bus from Ha Giang lands before dawn on 10 March, so the first morning is a slow one.',
 nxt='Australia, 13 Mar: Scoot via Singapore, about £157–166 (city to be re-checked).',
 beds=[('Hanoi Backpackers Hostel & Rooftop Bar','same hostel as December','Hanoi Backpackers Hostel and Rooftop Bar Hanoi')],
 wx='Cool and drizzly; clearing slowly toward spring.',
 legs=['<b>9 Mar</b> Ha Giang → Hanoi: night sleeper bus about 6 h, $10–15 (£8–11), arriving 04:00–06:00 on 10 Mar.','<b>13 Mar</b> Hanoi → Singapore → Australia: Scoot about £157–166, with a layover of 17 h 45 to 20 h 45 in Singapore (Australian city not confirmed; prices from an earlier search, to be re-checked).'],
 see=['Collect the suit, if it was cut in December.','[[Singapore]] layover: long enough to leave the airport (my guess is the city is worth the time; not researched).'],
 eat='Return to the December list: [[bún chả|bun cha Hanoi]], [[phở|pho Hanoi]], [[cà phê trứng|egg coffee Hanoi]].')

assert len(C)==12

# ---------- specimens ----------
SP=[('bwing','Birdwing butterfly',158),('leaf','Leaf insect',118),('herc','Hercules beetle',140),('fly','Dragonfly',150)]
IMGW={'bwing':(340,185),'leaf':(300,288),'herc':(320,170),'fly':(460,373)}
def spec(k,side,w,rot,flip,m,dx,dy):
    nm,alt=[(a,b) for a,b,_ in SP if a==k][0]
    wd,ht=IMGW[k]
    w=int(w*.8)
    sty='width:%dpx;rotate:%ddeg;margin:%s;--dx:%dpx;--dy:%dpx'%(w,rot,m,dx,dy)
    fl='transform:scaleX(-1);' if flip else ''
    return '<figure class="mg %s" style="%s"><div class="sp i-%s" role="img" aria-label="%s" style="%saspect-ratio:%d/%d"></div></figure>'%(side,sty,k,alt,fl,wd,ht)

# patterns for chapters 2..12: (fact_spec, beds_spec, join_spec)
PAT=[
 [('leaf','r',112,8,0,'-6px -10px 2px 10px',16,-8),('bwing','l',130,-8,1,'4px 10px 0 -10px',-14,10),None],
 [('herc','r',146,-6,0,'-8px -12px 2px 10px',16,-8),('fly','l',116,6,0,'4px 10px 0 -8px',-14,8),None],
 [('bwing','r',150,6,1,'-8px -12px 2px 10px',18,-8),('leaf','r',104,-9,1,'6px -8px 0 8px',14,10),('herc','l',120,5,1,'-4px 10px 0 -8px',-16,8)],
 [('fly','r',126,-8,0,'-8px -10px 2px 10px',16,-8),('herc','l',132,-5,1,'4px 10px 0 -8px',-16,10),None],
 [('leaf','r',116,10,0,'-6px -10px 2px 10px',16,-8),('bwing','r',140,-7,0,'6px -10px 0 10px',16,10),('fly','l',112,6,1,'-4px 10px 0 -8px',-14,8)],
 [('herc','r',150,7,1,'-8px -12px 2px 10px',18,-8),('leaf','l',108,-6,0,'4px 10px 0 -8px',-14,10),None],
 [('bwing','r',144,-6,0,'-8px -12px 2px 10px',16,-8),('fly','r',120,8,1,'6px -8px 0 8px',14,10),None],
 [('fly','r',130,7,0,'-8px -10px 2px 10px',16,-8),('herc','l',128,-6,0,'4px 10px 0 -8px',-14,10),('leaf','r',100,9,0,'-4px -10px 0 8px',14,8)],
 [('leaf','r',118,-9,1,'-6px -10px 2px 10px',16,-8),('bwing','l',134,6,1,'4px 10px 0 -8px',-14,10),None],
 [('herc','r',144,6,0,'-8px -12px 2px 10px',16,-8),('bwing','r',136,-7,1,'6px -8px 0 8px',14,10),None],
 [('fly','r',126,-7,1,'-8px -10px 2px 10px',16,-8),('leaf','l',104,7,0,'4px 10px 0 -8px',-14,10),None],
]
FIRST=[('bwing','r',158,-7,0,'-8px -12px 2px 10px',18,-10),('leaf','r',118,9,0,'6px -8px 0 8px',14,10),('herc','l',140,-5,0,'-4px 10px 0 -8px',-16,8)]
PATS=[FIRST]+PAT

PN=lambda i:i+4
NP=15
def tabs(cur):
    names=[('p1','Cover'),('p2','Route'),('p3','Map'),('p4','Today')]
    out=''
    for h,n in names:
        a=' aria-current="page"' if h==cur else ''
        out+='<a href="#%s"%s>%s</a>'%(h,a,n)
    return '<nav class="turn tabs">%s</nav>'%out

AUTO=[('Old Quarter','Hanoi Old Quarter'),('Nguyen emperors','Nguyen dynasty Hue'),('Mekong','Mekong Delta'),('Khmer Rouge','Khmer Rouge Cambodia'),('Tonle Sap','Tonle Sap lake'),('Angkor','Angkor Wat'),('Si Phan Don','Si Phan Don Laos'),('Lanna kingdom','Lanna kingdom'),('Hoang Lien range','Hoang Lien Son range'),('Scoot','Scoot airline'),('Expedia','Expedia'),('Pak Beng','Pak Beng Laos'),('Nong Khai','Nong Khai Thailand'),('Chau Doc','Chau Doc Vietnam'),('Can Tho','Can Tho Vietnam'),('Muang Ngoi','Muang Ngoi Neua'),('Chiang Khong','Chiang Khong Thailand'),('Hmong','Hmong people'),('Nam Ou','Nam Ou river'),('Tam Coc','Tam Coc Ninh Binh')]
def auto(t):
    for ph,q in AUTO:
        m=re.search(r'(?<![\w\[|])'+re.escape(ph)+r'(?![\w]*[^\[<]*\]\])(?![^<]*>)',t)
        if not m: continue
        # skip if inside an existing [[..]] span
        pre=t[:m.start()]
        if pre.count('[[')>pre.count(']]'): continue
        t=t[:m.start()]+'[[%s|%s]]'%(ph,q)+t[m.end():]
    return t
POS=[('r',116,4,'-4px -6px 4px 10px',16,-8),('l',104,-4,'4px 10px 2px -6px',-14,8),('r',92,3,'2px -4px 2px 10px',14,6)]
def SKR(i,j):
    keys=SKM.BY[i]
    if j>=len(keys): return ''
    side,w,rot,m,dx,dy=POS[j]
    if i%2 and j==0: side,m,dx='l','-4px 10px 4px -6px',-16
    if keys[j] in SKM.REAL: w=int(w*1.45); rot=0; m='-4px -6px 22px 10px'
    return SKM.render(i,keys[j],side,w,rot,m,dx,dy,j)
def chapter(i,c):
    p=PATS[i]; pn=PN(i)
    roman=['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII'][i]
    h='<div class="pg" id="p%d" data-from="%s" data-to="%s"><section class="leaf"><div class="in"><div class="frame">'%(pn,c['frm'],c['to'])
    h+='<div class="run"><span>Southeast Asia</span><span>Chapter %s</span></div>'%roman
    h+='<h2 class="ch-title">%s</h2><div class="ch-sub">%s &middot; %s</div>'%(c['t'].replace('&','&amp;'),c['d'].replace(' – ',' &ndash; ').replace('–','&ndash;'),c['sub'])
    h+='<div class="fact">%s%s</div>'%(SKR(i,0),L(auto(c['you'])))
    h+='<div class="row"><b>Weather</b><div>%s</div></div>'%c['wx']
    h+='<div class="sec">'+SKR(i,1)+'<div class="sh">To see</div><ul class="sights">'+''.join('<li>%s</li>'%L(x) for x in c['see'])+'</ul></div>'
    h+='<div class="sec">'+SKR(i,2)+'<div class="sh">To eat</div><p class="pe">%s</p></div>'%L(c['eat'])
    if c.get('join'):
        tag,tt,body,ev=c['join']
        h+='<div class="join"><div class="tag">To join &middot; %s</div><h3>%s</h3>%s<p>%s</p><p><em>%s</em></p></div>'%(tag.replace('–','&ndash;'),tt.replace('’','&rsquo;'),spec(*p[2]) if p[2] else '',L(body),L(ev))
    bh=''
    for k,(nm,note,q) in enumerate(c['beds']):
        note=gbp(note).replace(', Booking.com','').replace(' (no rating shown)','').replace('; only 3 reviews, thin evidence',' (3 reviews only)')
        bh+='<div><a href="%s">%s</a> &middot; %s &middot; %s</div>'%(gq(q+' hostel'),nm.replace('&','&amp;'),note.replace('&','&amp;'),M(q))
    gt='<ul>'+''.join('<li>%s</li>'%L(auto(x)) for x in c['legs'])+'</ul>'
    h+='<details class="after"><summary>Getting there</summary><div class="plan">%s</div></details>'%gt
    h+='<details class="after"><summary>Beds</summary><div class="plan bd">%s</div></details>'%bh
    h+='</div></div>'+tabs('p4')+'</section></div>\n'
    return h

# ---------- route page ----------
ROM=['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII']
ctry=['vn','vn','vn','vn','vn','kh','la','th','la','vn','vn','vn']
cname=['Vietnam','Vietnam','Vietnam','Vietnam','Vietnam','Cambodia','Laos','Thailand','Laos','Vietnam','Vietnam','Vietnam']
rd=['22–27 Dec','27–29 Dec','29 Dec–6 Jan','6–11 Jan','11–19 Jan','19–26 Jan','26 Jan–1 Feb','1–19 Feb','19–28 Feb','28 Feb–6 Mar','6–9 Mar','9–13 Mar']
rn=['Hanoi','Ninh Binh','Hue &amp; Hoi An','Da Lat','Saigon &amp; Mekong','Phnom Penh &amp; Angkor','Southern Laos','Chiang Mai','Slow Boat, Nong Khiaw','Dien Bien Phu, Sapa','Ha Giang','Hanoi, then Australia']
rdays=[5,2,8,5,8,7,6,18,9,6,3,4]
mh=[30,30,37,30,37,32,30,83,41,30,30,30]
li=''
for i in range(12):
    side='r' if i%2==0 else 'l'
    on=''
    li+='<li class="%s %s%s" style="min-height:%dpx"><span class="dt">%s</span><i class="nd"></i><span class="nm"><a href="#p%d"><b class="rn">%s</b> %s</a><small>%s &middot; %d days</small></span></li>\n'%(side,ctry[i],on,mh[i],rd[i].replace('–','&ndash;'),PN(i),ROM[i],rn[i],cname[i],rdays[i])
route='''<div class="pg" id="p2"><section class="leaf"><div class="in"><div class="frame">
<div class="run"><span>Southeast Asia</span><span>Route</span></div><h2 class="ch-title">The Route</h2>
<ol class="tl">
%s</ol></div></div>%s</section></div>
'''%(li,tabs('p2'))

# ---------- cover ----------
cover='''<div class="pg" id="p1"><section class="leaf fit"><div class="in">
<a class="frame title" href="#p2" aria-label="Open the book">
<div class="small">The Fifth Leg</div><h1>SOUTHEAST<br>ASIA</h1>
<div class="sub">The Land of the Conical Hat<br>and the Slow Boat</div><hr class="rule">
<svg class="eng" viewBox="0 0 600 310" fill="none" stroke="#3b3734" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
<g transform="translate(20,30)"><use href="#hat"/></g><image x="300" y="14" width="270" height="219" style="mix-blend-mode:multiply" href="IMGFLY"/>
<g fill="#5d554e" stroke="none" font-size="19" font-style="italic"><text x="120" y="282">Fig. 1.</text><text x="400" y="282">Fig. 2.</text></g>
</svg><hr class="rule">
<div class="sub" style="font-size:16px">A Narrative of Travel, with Studies of<br>Temple, Mountain and Muay Thai</div>
<div class="by" style="margin-top:14px">By Lucas</div>
<div class="dates">Hanoi, 22 December 2026 &mdash; 13 March 2027</div>
</a></div></section></div>
'''

# ---------- map ----------
K=23.5; LON0=97.6; LAT0=23.9
W=int(12.7*K); H=int(15.4*K)
def P(lon,lat): return ((lon-LON0)*K,(LAT0-lat)*K)
def pts(l): return ' '.join('%.1f,%.1f'%P(*p) for p in l)
coast=[(107.9,21.5),(106.9,20.7),(106.0,19.7),(105.8,18.7),(106.8,17.6),(107.75,16.55),(108.3,16.05),(109.05,15.1),(109.35,13.9),(109.3,12.3),(109.2,11.4),(108.1,10.8),(107.1,10.3),(106.7,9.8),(105.4,9.0),(104.85,8.6),(104.8,9.6),(104.5,10.4),(103.6,10.6),(103.1,11.5),(102.5,12.2),(101.5,12.6),(100.9,13.4),(100.5,13.5),(100.1,13.1),(99.9,12.4),(99.4,11.0),(98.7,10.0),(98.5,9.0)]
poly=[(97.0,24.0),(110.5,24.0),(110.5,22.0)]+coast+[(97.0,8.5)]
def cr(pl,t=.5):
    q=[P(*x) for x in pl]
    d='M%.1f %.1f'%q[0]
    for i in range(len(q)-1):
        p0=q[i-1] if i>0 else q[i]; p1=q[i]; p2=q[i+1]; p3=q[i+2] if i+2<len(q) else q[i+1]
        c1=(p1[0]+(p2[0]-p0[0])*t/3, p1[1]+(p2[1]-p0[1])*t/3)
        c2=(p2[0]-(p3[0]-p1[0])*t/3, p2[1]-(p3[1]-p1[1])*t/3)
        d+=' C%.1f %.1f %.1f %.1f %.1f %.1f'%(c1+c2+p2)
    return d
borders=[
 [(102.1,22.4),(103.0,21.5),(104.0,20.3),(104.8,19.2),(105.6,18.0),(106.5,17.0),(107.3,16.3),(107.5,15.2),(107.6,14.5),(107.5,13.5),(107.5,12.0),(106.8,11.5),(106.0,11.2),(105.2,10.8),(104.5,10.4)],
 [(107.6,14.5),(106.5,14.4),(105.9,14.1),(105.1,14.2),(104.6,14.4),(103.5,14.3),(102.9,14.2),(102.5,12.3)],
 [(100.1,20.4),(100.4,19.5),(101.1,17.9),(102.6,17.9),(103.9,18.3),(104.8,17.3),(105.1,16.2),(105.6,15.7),(105.5,14.4)],
 [(100.1,20.4),(101.2,21.0),(102.1,22.4)]]
route_order=['Hanoi','Ninh Binh','Hue','Hoi An','Da Lat','Saigon','Can Tho','Chau Doc','Phnom Penh','Siem Reap','Don Det','Pakse','Vientiane','Chiang Mai','Chiang Khong','Luang Prabang','Nong Khiaw','Dien Bien Phu','Sapa','Ha Giang','Hanoi']
G={'Hanoi':(105.85,21.03),'Ninh Binh':(105.97,20.25),'Hue':(107.59,16.46),'Hoi An':(108.34,15.88),'Da Lat':(108.44,11.94),'Saigon':(106.70,10.78),'Can Tho':(105.78,10.04),'Chau Doc':(105.12,10.70),'Phnom Penh':(104.92,11.56),'Siem Reap':(103.86,13.36),'Don Det':(105.93,13.98),'Pakse':(105.78,15.12),'Vientiane':(102.6,17.97),'Chiang Mai':(98.99,18.79),'Chiang Khong':(100.4,20.27),'Luang Prabang':(102.14,19.89),'Nong Khiaw':(102.61,20.57),'Dien Bien Phu':(103.02,21.39),'Sapa':(103.84,22.34),'Ha Giang':(104.98,22.82)}
CP={'Hanoi':3,'Ninh Binh':4,'Hue':5,'Hoi An':5,'Da Lat':6,'Saigon':7,'Can Tho':7,'Chau Doc':7,'Phnom Penh':8,'Siem Reap':8,'Don Det':9,'Pakse':9,'Vientiane':9,'Chiang Mai':10,'Chiang Khong':11,'Luang Prabang':11,'Nong Khiaw':11,'Dien Bien Phu':12,'Sapa':12,'Ha Giang':13}
CP={k:v+1 for k,v in CP.items()}
col={'vn':'#9a4b3c','kh':'#a07428','la':'#4d7a6e','th':'#58708a'}
svg='<svg class="mapsvg" viewBox="0 0 %d %d" role="img" aria-label="Sketch map of the route" fill="none" stroke-linecap="round" stroke-linejoin="round">'%(W,H)
svg+=('<defs><radialGradient id="vg" cx="50%%" cy="48%%" r="62%%"><stop offset=".55" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>'
 '<mask id="fade"><rect width="%d" height="%d" fill="url(#vg)"/></mask>'
 '<filter id="wob" x="-5%%" y="-5%%" width="110%%" height="110%%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3.2"/></filter></defs>')%(W,H)
cd=cr(coast,t=.9)
svg+='<g filter="url(#wob)">'
svg+='<g mask="url(#fade)"><polygon points="%s" fill="#f3c88f"/></g>'%pts(poly)
svg+='<path d="%s" stroke="#34302d" stroke-width="1.3" opacity=".85"/>'%cd
for dx,o in [(4,.45),(8,.28),(12,.16)]:
    svg+='<path d="%s" transform="translate(%d 0)" stroke="#6b5236" stroke-width=".8" opacity="%s" stroke-dasharray="6 4"/>'%(cd,dx,o)
for bd in borders:
    svg+='<path d="%s" stroke="#6b5236" stroke-width="1" stroke-dasharray="1 4" opacity=".85"/>'%cr(bd)
rr=cr([G[n] for n in route_order[:-1]],t=.6)
svg+='<path d="%s" stroke="#34302d" stroke-width="1.8" opacity=".9"/>'%rr
x0,y0=P(*G['Ha Giang']); x1,y1=P(*G['Hanoi'])
svg+='<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f" stroke="#34302d" stroke-width="1.6" stroke-dasharray="4 4" opacity=".8"/>'%(x0,y0,(x0+x1)/2+9,(y0+y1)/2,x1,y1)
svg+='</g>'
for nm,(lo,la),c,rot in [('LAOS',(105.7,17.6),'la',-70),('VIETNAM',(109.1,17.6),'vn',-78),('CAMBODIA',(106.0,12.7),'kh',0),('THAILAND',(100.0,15.0),'th',0)]:
    x,y=P(lo,la)
    svg+='<text x="%.0f" y="%.0f" font-size="10.5" letter-spacing="3" text-anchor="middle" fill="%s" opacity=".9" transform="rotate(%d %.0f %.0f)">%s</text>'%(x,y,col[c],rot,x,y,nm)
sx,sy=P(108.9,12.2)
svg+='<text x="%.0f" y="%.0f" font-size="9" font-style="italic" fill="#6b5236" opacity=".8" transform="rotate(-80 %.0f %.0f)" text-anchor="middle">South China Sea</text>'%(sx+14,sy,sx+14,sy)
gx,gy=P(101.7,10.0)
svg+='<text x="%.0f" y="%.0f" font-size="9" font-style="italic" fill="#6b5236" opacity=".8" text-anchor="middle">Gulf of Thailand</text>'%(gx,gy)
off={'Hanoi':(9,4,'start'),'Ninh Binh':(-9,5,'end'),'Hue':(-9,14,'end'),'Hoi An':(10,-4,'start'),'Da Lat':(-8,4,'end'),'Saigon':(9,5,'start'),'Can Tho':(2,15,'middle'),'Chau Doc':(9,-5,'start'),'Phnom Penh':(-8,4,'end'),'Siem Reap':(-8,4,'end'),'Don Det':(9,-6,'start'),'Pakse':(-8,3,'end'),'Vientiane':(8,5,'start'),'Chiang Mai':(0,15,'middle'),'Chiang Khong':(0,0,'end'),'Luang Prabang':(8,16,'start'),'Nong Khiaw':(-9,4,'end'),'Dien Bien Phu':(-8,-3,'end'),'Sapa':(-8,-5,'end'),'Ha Giang':(0,-10,'middle')}
big=('Hanoi','Hue','Da Lat','Saigon','Phnom Penh','Siem Reap','Pakse','Chiang Mai','Luang Prabang','Sapa','Ha Giang')
for n,(lo,la) in G.items():
    x,y=P(lo,la); dx,dy,an=off[n]; bg=n in big
    lab='' if n=='Chiang Khong' else n
    svg+='<a href="#p%d"><circle cx="%.1f" cy="%.1f" r="%s" fill="%s" stroke="#34302d" stroke-width="1.3"/><text x="%.1f" y="%.1f" font-size="%s" text-anchor="%s" fill="#34302d" stroke="#f0c48e" stroke-width="3.2" stroke-opacity=".9" paint-order="stroke" %s>%s</text></a>'%(CP[n],x,y,4.4 if bg else 3,'#34302d' if bg else '#fbd6a6',x+dx,y+dy,'11.5' if bg else '9',an,'font-style="italic"' if not bg else '',lab)
cx,cy=26,38
svg+='<g stroke="#34302d" stroke-width="1.2"><path d="M%d %d V%d M%d %d H%d"/></g><text x="%d" y="%d" font-size="10" text-anchor="middle" fill="#34302d">N</text>'%(cx,cy+14,cy-14,cx-9,cy,cx+9,cx,cy-19)
svg+='</svg>'
gm='https://www.google.com/maps/dir/'+'/'.join(U.quote_plus(n.replace('Don Det','Don Det, Laos').replace('Chau Doc','Chau Doc, Vietnam').replace('Hue','Hue, Vietnam')) for n in route_order if n not in ('Chiang Khong',))
mapp=("""<div class="pg" id="p3"><section class="leaf fit"><div class="in"><div class="frame">
<div class="run"><span>Southeast Asia</span><span>Map</span></div><h2 class="ch-title">The Map</h2>
<div style="flex:1;min-height:0;display:flex;align-items:center;justify-content:center;padding:2px 0">%s</div>
<a class="mapicon" href="%s" aria-label="Open the route in Google Maps"><svg viewBox="0 0 64 52" fill="none" stroke="#34302d" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 14L22 8L42 14L58 8V40L42 46L22 40L6 46Z" fill="#f3c88f"/><path d="M22 8V40M42 14V46" stroke-width="1"/><path d="M42 14L58 8V40L42 46Z" fill="url(#hd)" stroke="none"/><path d="M10 38Q20 26 30 32T44 20" stroke-width="1" stroke-dasharray="2 2.4"/><path d="M46 12a6 6 0 1 1 12 0c0 6-6 12-6 12s-6-6-6-12z" fill="#fbd6a6"/><circle cx="52" cy="12" r="2"/></svg></a>
</div></div>%s</section></div>
""")%(svg,gm.replace('&','&amp;'),tabs('p3'))

# ---------- assemble ----------
chs=''.join(chapter(i,c) for i,c in enumerate(C))
z=''.join('#p%d{z-index:%d}'%(n,16-n) for n in range(1,16))
extra_css='''
.sec{margin:14px 0 0}.sh{font-variant:small-caps;letter-spacing:.16em;font-size:13px;color:var(--soft);margin-bottom:2px}.sights{list-style:none;margin:0;padding:0}.sights li{padding:7px 0;background:var(--hl) no-repeat top left/100% 4px;font-size:16.5px}.sights li:first-child{background:none}.after{margin-top:12px}.after summary{font-size:13px;padding:7px 12px}.after .plan{font-size:15px}.after .plan li{margin:4px 0}
.rn{font-weight:400;font-variant:small-caps;letter-spacing:.06em;font-size:12px;color:var(--c)}

.pl{margin:10px 0 2px}.pl b{font-variant:small-caps;letter-spacing:.12em;font-size:13px;color:var(--soft)}
.pe{margin:0}.plan li{margin:3px 0}
.bd div{margin:0 0 3px}.bd>div{margin-bottom:5px}
.mapsvg{width:100%;height:auto;max-height:100%}.mapicon{display:block;width:54px;margin:6px auto 0}.mapicon svg{width:100%;height:auto}
.pg:target .in{transform-origin:left center;animation:tin .8s cubic-bezier(.3,.1,.25,1) backwards}@keyframes tin{from{transform:perspective(1600px) rotateY(-86deg);filter:brightness(.72)}to{transform:none;filter:none}}
'''
anim_old=re.search(r'  #p1\{z-index:9\}.*?\.pg\{view-timeline:--pg inline\}',css,re.S).group(0)
css=css.replace('scroll-behavior:smooth;','overscroll-behavior-x:contain;')
css2=css.replace(anim_old,'  '+z+'.pg{view-timeline:--pg inline}')

css2=css2.replace('.tabs2 .t3{animation-range:250vw 350vw}','.tabs2 .t3{animation-range:250vw 1450vw;animation-name:actlong}')
css2=css2.replace('  @keyframes dockin','  @keyframes actlong{0%{background-color:var(--paper)}4%,96%{background-color:var(--paper2);color:#000}100%{background-color:var(--paper)}}\n  @keyframes dockin')
import base64
def b64(k): return 'data:image/webp;base64,'+base64.b64encode(open(IMG+'/%s.webp'%k,'rb').read()).decode()
extra_css+='.sk{mix-blend-mode:multiply}.sk svg{overflow:visible}'
css2+=extra_css
js=''
js+=r'''<script>(function(){try{
var bk=document.querySelector('.book'),busy=0;
if(!bk||!bk.animate||matchMedia('(prefers-reduced-motion:reduce)').matches)return;
var pgs=[].slice.call(bk.querySelectorAll('.pg'));
function jump(i){bk.scrollLeft=i*bk.clientWidth}
function ov(leaf){var o=document.createElement('div');o.style.cssText='position:fixed;inset:0;z-index:55;pointer-events:none;overflow:hidden';
var c=leaf.cloneNode(true);c.style.cssText='animation:none;transform-origin:left center;backface-visibility:hidden;will-change:transform';o.appendChild(c);document.body.appendChild(o);c.scrollTop=leaf.scrollTop;return [o,c]}
document.addEventListener('click',function(e){
var a=e.target.closest&&e.target.closest('a[href^="#p"]');if(!a)return;
var t=document.getElementById(a.getAttribute('href').slice(1));var ti=pgs.indexOf(t);if(ti<0)return;
e.preventDefault();var ci=Math.round(bk.scrollLeft/bk.clientWidth);if(ti===ci)return;
if(busy){jump(ti);return}
var P='perspective(1600px) ',D={duration:600,easing:'cubic-bezier(.45,.05,.4,1)',fill:'both'};busy=1;
if(ti>ci){var x=ov(pgs[ci].querySelector('.leaf'));jump(ti);
x[1].animate([{transform:P+'rotateY(0)',filter:'brightness(1)',opacity:1},{transform:P+'rotateY(-100deg)',filter:'brightness(.7)',opacity:1,offset:.85},{transform:P+'rotateY(-104deg)',filter:'brightness(.7)',opacity:0}],D).onfinish=function(){x[0].remove();busy=0}}
else{var y=ov(pgs[ti].querySelector('.leaf'));
y[1].animate([{transform:P+'rotateY(-104deg)',filter:'brightness(.7)',opacity:0},{transform:P+'rotateY(-100deg)',filter:'brightness(.7)',opacity:1,offset:.15},{transform:P+'rotateY(0)',filter:'brightness(1)',opacity:1}],D).onfinish=function(){jump(ti);requestAnimationFrame(function(){y[0].remove();busy=0})}}
});}catch(e){}})()</script>'''
html='''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Southeast Asia: Hanoi to Australia (book sample)</title>
<style>%s</style></head><body>
<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>%s
<pattern id="hd" width="2.6" height="2.6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V2.6" stroke="#3b3734" stroke-width=".42"/></pattern>
<pattern id="hx" width="2.6" height="2.6" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><path d="M0 0V2.6M0 0H2.6" stroke="#3b3734" stroke-width=".4"/></pattern>
<pattern id="hv" width="2.4" height="2.4" patternUnits="userSpaceOnUse"><path d="M0 0V2.4" stroke="#3b3734" stroke-width=".4"/></pattern>
<pattern id="hh" width="2.4" height="2.4" patternUnits="userSpaceOnUse"><path d="M0 0H2.4" stroke="#3b3734" stroke-width=".4"/></pattern>
<pattern id="hs" width="3" height="3" patternUnits="userSpaceOnUse"><circle cx="1.2" cy="1.2" r=".35" fill="#3b3734"/></pattern></defs></svg>
<main class="book">
<div class="dock"><nav class="tabs2"><a href="#p2" class="t1">Route</a><a href="#p3" class="t2">Map</a><a href="#p4" class="t3">Today</a></nav></div>
%s%s%s%s</main>%s</body></html>'''%(css2,hat,cover,route,mapp,chs,js)

# Bake "today" in at build time (works with no JavaScript; the page needs a rebuild each day to move on)
import datetime,re as _re
TODAY=os.environ.get('SEA_TODAY') or datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=7))).date().isoformat()
for m in _re.finditer(r'<div class="pg" id="(p\d+)" data-from="([^"]+)" data-to="([^"]+)">',html):
    if m.group(2)<=TODAY<m.group(3):
        pid=m.group(1)
        a=m.end(); b=html.find('</figure>',a)+9
        html=html[:b]+'<b>You are here.</b> '+html[b:]
        html=_re.sub(r'(<li class="[^"]*?)("[^>]*>(?:(?!</li>).)*?href="#%s")'%pid,r'\1 on\2',html,count=1,flags=_re.S)
        html=_re.sub(r'(<nav class="tabs2">.*?<a href=")#p4(" class="t3">)',r'\1#%s\2'%pid,html,count=1,flags=_re.S)
        html=html.replace('<a href="#p4">Today</a>','<a href="#%s">Today</a>'%pid)
        print('baked today',TODAY,'->',pid)
        break

# Optional aged-paper variant (test page): AGE=1 python3 build_sea.py, writes to AGE_OUT
if os.environ.get('AGE'):
    html=html.replace('--paper:#fbd6a6; --paper2:#f3c88f;','--paper:#e9cba7; --paper2:#dcbb94;').replace('--edge:rgba(150,80,20,.20)','--edge:rgba(110,66,28,.26)')
    noise="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='260' height='260'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='2' seed='4'/%3E%3CfeColorMatrix values='0 0 0 0 .32 0 0 0 0 .2 0 0 0 0 .09 0 0 0 .5 -.14'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E\")"
    fox="url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='420' height='420'%3E%3Cfilter id='f'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.06' numOctaves='3' seed='11'/%3E%3CfeColorMatrix values='0 0 0 0 .42 0 0 0 0 .25 0 0 0 0 .1 0 0 0 1.7 -.78'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23f)'/%3E%3C/svg%3E\")"
    old="background-image:radial-gradient(ellipse at 50% 45%,transparent 62%,rgba(150,80,20,.16)),linear-gradient(90deg,var(--edge),transparent 5%,transparent 95%,var(--edge))}"
    new=("background-image:"+fox+","+noise+",radial-gradient(ellipse at 22% 12%,rgba(120,70,25,.07),transparent 38%),radial-gradient(ellipse at 82% 88%,rgba(120,70,25,.08),transparent 42%),radial-gradient(ellipse at 50% 45%,transparent 52%,rgba(105,60,22,.30)),linear-gradient(90deg,var(--edge),transparent 6%,transparent 94%,var(--edge))}")
    assert old in html
    html=html.replace(old,new)
    OUT=os.environ['AGE']
os.makedirs(OUT,exist_ok=True)
html=html.replace('IMGFLY',b64('fly'))
open(OUT+'/index.html','w').write(html)
print('index.html',len(html))
