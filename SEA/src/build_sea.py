import re, os, shutil, sys, datetime, urllib.parse as U
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE)
import sketches as SKM
if os.environ.get('AGE'): SKM.PAPER=(233,203,167)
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
def M(q): return '<a class="mi" href="%s" aria-label="Map"><svg class="wi" viewBox="0 0 16 16" aria-hidden="true"><path d="M8 14.5s4.8-4.1 4.8-8.2a4.8 4.8 0 0 0-9.6 0c0 4.1 4.8 8.2 4.8 8.2z"/><circle cx="8" cy="6.3" r="1.7"/></svg></a>'%mq(q)
import guide as GD
GD.init(L,M,gq)

# ---------- chapters ----------
C=[]
def ch(**k): C.append(k)

ch(t='Hanoi',sub='capital city of lakes and a thousand-year-old Old Quarter',d='21 – 28 December',frm='2026-12-21',to='2026-12-28',
 you='Hanoi (about eight million people) is a city arranged around a lake, its Old Quarter streets each once named for the trade sold in them.',
 nxt='Phong Nha, 28 Dec: night sleeper bus about 10–11 h, about £12.',
 beds=[('Hanoi Backpackers Hostel & Rooftop Bar','party hostel by the lake, dorms from about $7 (£5)','Hanoi Backpackers Hostel and Rooftop Bar Hanoi')],
 wx='Cool and drizzly, December to January; bring a layer.',
 legs=['<b>20 Dec</b> Lao Cai → Hanoi: night sleeper bus about 5.5 h, arriving after midnight on 21 Dec near Hoan Kiem Lake.','<b>28 Dec</b> Hanoi → Phong Nha: night sleeper bus about 10–11 h, about £12, getting in between 03:00 and 05:00 on 29 Dec. Reviews of [[12go]] bookings are mixed (drop-off swaps, delays).'],
 see=['[[Temple of Literature|Temple of Literature Hanoi]] (Vietnam’s first university, 1070)','[[Hỏa Lò Prison|Hoa Lo Prison Hanoi]] (colonial jail turned museum)','[[Hoàn Kiếm Lake|Hoan Kiem Lake Hanoi]] (the old heart of the city, best on foot after dark)'],
 eat='[[bún chả|bun cha Hanoi]] (grilled pork, noodles), [[phở|pho Hanoi]], [[cà phê trứng|egg coffee Hanoi]] (egg-yolk coffee)',
 join=('24–25 December','Christmas with strangers','Pick a social Old Quarter hostel and join its Christmas crawl or dinner; [[Mad Monkey Hanoi]], [[Hanoi Backpackers Hostel]] and [[Old Quarter View|Old Quarter View Hostel Hanoi]] are the usual party picks.',''))

ch(t='Phong Nha',sub='a jungle national park of vast caves and karst',d='28 – 31 December',frm='2026-12-28',to='2026-12-31',
 you='Phong Nha is a one-street village on the Son River at the edge of a UNESCO national park, where limestone about 400 million years old hides some of the largest caves on earth.',
 nxt='Hue, 31 Dec: sleeper bus about 4 h, from about £6.60.',
 beds=[('Vu’s Homestay','pool, 24-hour reception that takes 3–4 am bus arrivals, Hostelworld','Vu’s Homestay Phong Nha'),('Easy Tiger Hostel','fallback and the social hub: pool bar, dorms about £3.60 a night, books by email','Easy Tiger Hostel Phong Nha')],
 wx='Cool, 15–22°C, with rain possible; high water can stop the cave boats.',
 legs=['<b>28 Dec</b> Hanoi → Phong Nha: night sleeper bus about 10–11 h, about £12, getting in between 03:00 and 05:00 on 29 Dec.','<b>31 Dec</b> Phong Nha → Hue: sleeper bus about 4 h from about £6.60, or a limousine van 3–4 h at about £11.'],
 see=['[[Paradise Cave|Paradise Cave Phong Nha]] (a lit boardwalk through a 31 km cave)','[[Eight Ladies’ Cave|Eight Ladies Cave Quang Binh]] (a Ho Chi Minh Trail memorial on Route 20)','[[Phong Nha Cave|Phong Nha Cave boat tour]] (a boat into the river cave)'],
 eat='[[bánh xèo|banh xeo Phong Nha]] (crisp rice pancake with herbs), [[mì Quảng|mi Quang Phong Nha]] (turmeric noodles), [[homestay dinner|Phong Nha homestay family dinner]]')

ch(t='Hue & Hoi An',sub='an imperial citadel, then a town of silk and lanterns',d='31 December – 6 January',frm='2026-12-31',to='2027-01-06',
 you='Hue (about 650,000 people) was the Nguyen emperors’ capital until 1945; Hoi An (around 120,000) was a major spice and ceramics port, and its merchant houses survive almost intact.',
 nxt='Da Lat, 6 Jan: overnight sleeper bus 13–17 h, $15–23 (£12–17).',
 beds=[('Amy Hostel Hue','£8 for 2 nights, Booking.com (no rating shown)','Amy Hostel Hue'),('Bonjour Hostel','Hue fallback, £7','Bonjour Hostel Hue'),('Dom Hostel and Bar','Hoi An, runs pub crawls, £11 for 2 nights','Dom Hostel and Bar Hoi An'),('Two Horses Hostel','Hoi An fallback, £12','Two Horses Hostel Hoi An')],
 wx='Rainy and cool in Hue; mild with showers in Hoi An.',
 legs=['<b>31 Dec</b> Phong Nha → Hue: sleeper bus about 4 h from about £6.60, or a limousine van 3–4 h at about £11.','<b>2 Jan</b> Hue → Hoi An: bus 3–3.5 h through the tunnel, $8–11 (£6–8). The Hai Van Pass needs a private car or tour; trains stop at Da Nang.','<b>6 Jan</b> Hoi An → Da Lat: sleeper bus 13–17 h, $15–23 (£12–17). Fallback: flight Da Nang → Da Lat about 1 h 05, from about $40 (£30).'],
 see=['[[Imperial Citadel|Imperial City Hue]] (walled palace compound)','[[Khải Định tomb|Khai Dinh Tomb]] (mosaic-lined tomb outside Hue)','[[Old Town lanterns|Hoi An Ancient Town lanterns]] (the yellow lane by the river after dark)','[[An Bang Beach]] (a short bike ride from town)','[[Suit tailoring|tailor suit Hoi An]] (the suit is made here: navy or mid-blue linen look, half-lined with a bold lining; start in the first days so there is time for fittings)'],
 eat='[[bún bò Huế|bun bo Hue]] (spicy beef noodle soup), [[bánh bèo|banh beo Hue]] (steamed rice saucers), [[cao lầu|cao lau Hoi An]] (Hoi An’s own noodles), [[bánh mì Hội An|banh mi Hoi An]]',
 join=('31 December','New Year’s Eve in Hue','Hue held its countdown concert on the Cultural and Sports Square last New Year’s Eve.',''))

ch(t='Da Lat',sub='a cool hill town of pines, French villas and canyons',d='6 – 11 January',frm='2027-01-06',to='2027-01-11',
 you='Da Lat (about 260,000 people) sits at 1,500 metres and was founded by the French as a hill station; it is Vietnam’s flower-and-coffee town and its adventure capital.',
 nxt='Saigon, 11 Jan: bus 7–8 h, $11–17 (£9–13).',
 beds=[('Mooka’s Home (Backpackers)','rated 9.5 from 863 reviews, £12 for 2 nights, Booking.com','Mooka’s Home Backpackers Da Lat'),('Dalat Peace Backpackers','fallback, £6 for 2 nights','Dalat Peace Backpackers')],
 wx='Dry and cool; chilly nights at altitude.',
 legs=['<b>6 Jan</b> Hoi An → Da Lat: sleeper bus 13–17 h, $15–23 (£12–17).','<b>11 Jan</b> Da Lat → Saigon: [[Thanh Buoi|Thanh Buoi bus]] or [[Futa|Futa Bus Lines]] bus 7–8 h, $11–17 (£9–13).'],
 see=['[[Datanla canyoning|Datanla canyoning]] (abseiling and jumping through a waterfall gorge)','[[Crazy House|Crazy House Da Lat]] (a fantasy guesthouse that looks grown, not built)'],
 eat='[[bánh tráng nướng|banh trang nuong Da Lat]] (rice-paper “pizza” grilled on charcoal), [[nem nướng|nem nuong Da Lat]] (grilled pork rolls)')

ch(t='Saigon & Mekong',sub='a motorbike metropolis, then the river delta',d='11 – 17 January',frm='2027-01-11',to='2027-01-17',
 you='Saigon, formally Ho Chi Minh City (about nine million people), is Vietnam’s commercial engine; south of it the Mekong splits into a web of canals and orchards.',
 nxt='Phnom Penh, 17 Jan: river boat from Chau Doc 5 h, $49–51 (£37–38).',
 beds=[('9 Hostel and Bar','£11 for 2 nights, Booking.com (no rating shown)','9 Hostel and Bar Saigon'),('Vy Da Central Market Hostel','fallback, £11','Vy Da Central Market Hostel Saigon')],
 wx='Hot and dry.',
 legs=['<b>11 Jan</b> Da Lat → Saigon: bus 7–8 h, $11–17 (£9–13).','<b>14 Jan</b> Saigon → Can Tho (Mekong river city): [[Futa|Futa Bus Lines]] bus 3.5–4 h, $7–8 (£5–6).','<b>16 Jan</b> Can Tho → Chau Doc (border town on the river): bus about 3 h, $5–10 (£4–8).','<b>17 Jan</b> Chau Doc → Phnom Penh: boat 5 h, one a day, $49–51 (£37–38); the minibus is 7–8 h, $20–33 (£15–25). Skipping the delta, Saigon → Phnom Penh direct is [[Giant Ibis]] 6–7 h, $18–28 (£14–21).'],
 see=['[[War Remnants Museum|War Remnants Museum]]','[[Cu Chi tunnels]] (the wartime underground village, half a day out)','[[Chợ Lớn|Cholon Saigon]] (the Chinatown quarter with its old temples)','[[Cai Rang floating market|Cai Rang floating market]] (Can Tho, wholesale boats at dawn)','[[Bến Tre canals|Ben Tre canals]] (coconut country by sampan)',''],
 eat='[[bánh mì|banh mi Saigon]], [[hủ tiếu|hu tieu Saigon]] (pork and noodle soup, the southern breakfast)',
 join=('a night out','Techno in Saigon','Obs and Arcan are the clubs worth looking at for underground techno; check [[Obs|Obs Saigon club]] and [[Arcan|Arcan Saigon club]] nearer the time.',''))

ch(t='Phnom Penh & Angkor',sub='a riverside capital, then the greatest temple city',d='17 – 24 January',frm='2027-01-17',to='2027-01-24',
 you='Phnom Penh (about two million people) sits where the Mekong and Tonle Sap meet, and carries the Khmer Rouge years openly; Siem Reap (around 250,000) is the gateway to Angkor, built by the Khmer kings from the 9th century.',
 nxt='Don Det, 24 Jan: direct minivan 8–11 h, $21–25 (£16–19).',
 beds=[('Bliss & Beats Hostel','rated 8.1 from 1,203 reviews, £10 for 2 nights, Booking.com','Bliss and Beats Hostel Phnom Penh'),('The Place Hostel','Phnom Penh fallback, £12','THE PLACE Hostel Phnom Penh'),('Lub d Siem Reap','rated 9.4 from 1,131 reviews, £15 for 3 nights','Lub d Siem Reap'),('White Rabbit Hostel','Siem Reap fallback, 8.6 from 842 reviews, £12','White Rabbit Hostel Siem Reap')],
 wx='Dry season: hot afternoons, bright mornings.',
 legs=['<b>17 Jan</b> Chau Doc → Phnom Penh: boat 5 h, one a day, $49–51 (£37–38); the minibus is 7–8 h, $20–33 (£15–25).','<b>19 Jan</b> Phnom Penh → Siem Reap: [[Giant Ibis]] about 6 h, $16–21 (£12–16).','<b>24 Jan</b> Siem Reap → Don Det: direct minivan 8–11 h, $21–25 (£16–19).','Angkor pass: 3-day $62 (£47), usable on any three days within ten; 1-day $37 (£28). Buy from the official [[angkorenterprise.gov.kh|Angkor Enterprise ticket site]].'],
 see=['[[Tuol Sleng|Tuol Sleng Genocide Museum]] (a school turned prison; sombre and essential)','[[Royal Palace|Royal Palace Phnom Penh]] (silver-floored pagoda and throne hall)','[[Angkor Wat|Angkor Wat sunrise]] (sunrise over the main causeway)','[[Bayon|Bayon temple]] (200 stone faces), [[Ta Prohm]] (temple strangled by roots)','[[Beng Mealea]] (jungle ruin, half-collapsed), [[Banteay Srei]] (small pink-sandstone carvings)'],
 eat='[[fish amok|fish amok Cambodia]] (coconut fish steamed in banana leaf), [[num banh chok|num banh chok Siem Reap]] (Khmer noodles, a morning dish)')

ch(t='Southern Laos',sub='four thousand islands and a coffee plateau',d='24 January – 1 February',frm='2027-01-24',to='2027-02-01',
 you='Don Det is one of the Si Phan Don (“four thousand islands”), a hammock-and-bicycle stretch of the Mekong near the Cambodian border; Pakse (about 90,000 people) is the market town below the Bolaven Plateau.',
 nxt='Chiang Mai, 1–2 Feb: night bus to Vientiane 12 h, $22 (£16.50), then bus 13.5 h, ฿1,290 (£29).',
 beds=[('Crazy Gecko Dondet','rated 8.3 from 187 reviews, guesthouse, £37 for 2 nights, Booking.com','Crazy Gecko Don Det'),('KhounSap Guesthouse','fallback, £15 for 2 nights; only 3 reviews, thin evidence','KhounSap Guesthouse Don Det'),('KL’s Coffee & Hostel','Pakse, £7 for 2 nights, Booking.com (no rating shown)','KL’s Coffee and Hostel Pakse'),('Pakse Green Adventure Hostel Two','Pakse alternative, £8','Pakse Green Adventure Hostel Two')],
 wx='Dry and hot; cooler by the river at night.',
 legs=['<b>24 Jan</b> Siem Reap → Don Det: direct minivan 8–11 h, $21–25 (£16–19). To Pakse instead: about $30 (£23), 10 h.','Don Det → Pakse: about 2.5 h, $11 (£8).','<b>31 Jan</b> Pakse → Vientiane: night bus about 12 h, $22 (£16.50). Flying is about 1 h.','<b>1 Feb</b> Vientiane → Chiang Mai: bus via Nong Khai (border town) about 13.5 h, ฿1,287–1,293 (£29), arriving 2 Feb. The flight from ฿4,052 (£93) is not worth it.'],
 see=['[[Don Det|Don Det Laos]] by bicycle (lanes, rice paddies, the [[old French railway bridge|Don Det Don Khon railway bridge]]) and the sunset from the island’s western shore','[[Bolaven Plateau|Bolaven Plateau]] (waterfalls and coffee farms, a day out of Pakse)'],
 eat='[[laap|laap Laos]] (minced meat salad, the national dish), [[grilled Mekong fish|grilled Mekong fish Don Det]]')

ch(t='Chiang Mai',sub='a walled northern capital, and two weeks of Muay Thai',d='1 – 19 February',frm='2027-02-01',to='2027-02-19',
 you='Chiang Mai (roughly 130,000 in the city proper) was founded in 1296 as capital of the Lanna kingdom; its moat and walls still frame the old city, and its gyms train fighters from everywhere.',
 nxt='Luang Prabang, 19 Feb: two-day slow boat, about £55–65 (my estimate).',
 beds=[('Green Sleep Hostel','£25 for 3 nights, Booking.com (no rating shown)','Green Sleep Hostel Chiang Mai'),('Thunder Bird Hostel','alternative, £24 for 3 nights','Thunder Bird Hostel Chiang Mai')],
 wx='Dry; hot afternoons, and burning-season haze, so check the air-quality index.',
 legs=['<b>1 Feb</b> Vientiane → Chiang Mai: bus about 13.5 h, ฿1,290 (£29), arriving 2 Feb.','<b>19 Feb</b> Chiang Mai → Chiang Khong → slow boat to Luang Prabang, two days with a night in Pak Beng (river village). A two-day transfer from Chiang Rai is about £64; doing it yourself via Chiang Khong is probably cheaper. Lao visa on arrival about $40 (£30).'],
 see=['[[Muay Thai camp|Muay Thai camp Chiang Mai]] for about two weeks, roughly 3–17 Feb: single sessions run ฿300–600 (£7–14), and month stays are 20–40% cheaper. Many camps include a bed. Camps to compare: [[Lanna Muay Thai]] and [[Santai Muay Thai]] (names from memory, not checked).','[[Flower Festival|Chiang Mai Flower Festival]] (floats and parades in the old city, about 5–7 Feb; dates approximate)'],
 eat='[[khao soi|khao soi Chiang Mai]] (coconut curry noodles), [[sai oua|sai oua Chiang Mai]] (herby northern sausage)',
 join=('about 5–7 February','Flower Festival','A weekend of floral floats and street stalls through the old city; dates are approximate.',''))

ch(t='Slow Boat & Nong Khiaw',sub='two days down the Mekong, then a river valley with no road noise',d='19 – 28 February',frm='2027-02-19',to='2027-02-28',
 you='Luang Prabang (about 56,000 people) is a UNESCO-listed old royal capital with gilded temples; Nong Khiaw is a village at the foot of limestone cliffs on the Nam Ou, where the river road ends.',
 nxt='Dien Bien Phu, 28 Feb: bus about 12 h, ~$35 (£26); reports vary widely.',
 beds=[('Mad Monkey Luang Prabang','£13 for 1 night, Booking.com','Mad Monkey Luang Prabang'),('Luang Prabang Sunset Hostel','fallback, £7','Luang Prabang Sunset Hostel'),('Meexok','Nong Khiaw guesthouse, rated 8.6 from 587 reviews, £35 for 2 nights (private rooms about £18 a night)','Meexok Nong Khiaw'),('Alounthong Guesthouse','fallback, rated 9.7 from only 19 reviews, £37 for 2 nights','Alounthong Guesthouse Nong Khiaw')],
 wx='Cool mornings, smoky afternoons in the burning season.',
 legs=['<b>19 Feb</b> Chiang Mai → Luang Prabang: slow boat, two days, about £55–65.','<b>21 Feb</b> Luang Prabang → Nong Khiaw: minivan 3–4 h, $10–13 (£8–10), often 1.5–2 h late.','Nong Khiaw → Muang Ngoi (car-free riverside village): boat 1–1.5 h, 25,000–70,000 kip (£1–3).','<b>28 Feb</b> Nong Khiaw → Dien Bien Phu: bus about 12 h, around $35 (£26). Reports run from 11 to 22 h with bad roads in early 2026, and whether there is an overnight break is unverified; thin evidence.'],
 see=['[[Kuang Si Falls]] (turquoise tiered pools near Luang Prabang)','[[Pha Daeng|Pha Daeng Peak]] (steep viewpoint above Nong Khiaw)','[[Kayaking the Nam Ou|Nam Ou kayaking Nong Khiaw]], and the [[Muang Ngoi|Muang Ngoi Neua]] retreat'],
 eat='[[jeow bong|jeow bong Luang Prabang]] (chilli-buffalo-skin paste), [[kai pen|kai pen Nong Khiaw]] (fried Mekong river weed)')

ch(t='Dien Bien Phu & Sapa',sub='a battlefield valley, then terraces in the cloud',d='28 February – 6 March',frm='2027-02-28',to='2027-03-06',
 you='Dien Bien Phu is where Vietnamese forces defeated the French in 1954, ending colonial rule; Sapa (about 36,000 people) is a Hmong and Dao hill town above terraced valleys on the edge of the Hoang Lien range.',
 nxt='Ha Giang, 6 Mar: evening bus 6 h, $9–13 (£7–10).',
 beds=[('Sapa Backpacker Hostel','£20 for 2 nights, Booking.com (no rating shown)','Sapa Backpacker Hostel'),('SAPA HUB hostel','fallback, £11 for 2 nights','SAPA HUB hostel Sapa')],
 wx='Cold and misty, often hovering near freezing at night.',
 legs=['<b>28 Feb</b> Nong Khiaw → Dien Bien Phu: bus about 12 h, around $35 (£26).','<b>1 Mar</b> Dien Bien Phu → Sapa: overnight sleeper bus about 9 h (e.g. 17:30 to 02:30), $13–19 (£10–14). No bed in Dien Bien Phu is planned; the sleeper is the bed.','<b>6 Mar</b> Sapa → Ha Giang: bus about 6 h, $9–13 (£7–10), evening departures (about 17:00 to 23:00).'],
 see=['[[Dien Bien Phu battlefield museum|Dien Bien Phu battlefield museum]] and [[A1 Hill|A1 Hill Dien Bien Phu]] (the fortress trenches)','[[Lao Chai to Ta Van trek|Lao Chai Ta Van trek]] (a day through villages and terraces)','[[Fansipan|Fansipan Sapa]] is optional (the cable car to Indochina’s highest peak)'],
 eat='[[black-chicken hotpot|black chicken hotpot Sapa]] (mountain-farmed hen in herbal broth), [[thắng cố|thang co Sapa]] (Hmong horse-meat stew, an acquired taste), [[buckwheat cakes|buckwheat cake Sapa]]')

ch(t='Ha Giang',sub='the far-north loop, passenger only',d='6 – 9 March',frm='2027-03-06',to='2027-03-09',
 you='Ha Giang is Vietnam’s northernmost province, a limestone plateau of switchback passes and Hmong villages along the Chinese border; the loop through it is three days of mountain road.',
 nxt='Hanoi, 9 Mar: night sleeper bus about 6 h, $10–15 (£8–11).',
 beds=[('Ha Giang Loop Hostel & Tours','£6 for 1 night, Booking.com','Ha Giang Loop Hostel and Tours')],
 wx='Cool and misty.',
 legs=['<b>6 Mar</b> Sapa → Ha Giang: bus about 6 h, $9–13 (£7–10), arriving about 23:00.','<b>9 Mar</b> Ha Giang → Hanoi: night sleeper bus about 6 h, $10–15 (£8–11), arriving 04:00–06:00 on 10 Mar.'],
 see=['The 3-day, 2-night [[Ha Giang Loop]] as a passenger on an [[easy rider|Ha Giang easy rider]] (a local driver on his own bike): about $215–290 (£160–215). Self-drive is out. Choose a small operator with recent reviews.','Safety: a 19-year-old British tourist died on an easy-rider tour in April 2026, so the choice of driver matters.'],
 eat='Local buckwheat flower honey and thang co in the markets.')

ch(t='Hanoi & Australia',sub='the long way round, then a Singapore layover',d='9 – 13 March',frm='2027-03-09',to='2027-03-13',
 you='Back in Hanoi for three nights before the last jump; the night bus from Ha Giang lands before dawn on 10 March, so the first morning is a slow one.',
 nxt='Australia, 13 Mar: Scoot via Singapore, about £157–166 (city to be re-checked).',
 beds=[('Hanoi Backpackers Hostel & Rooftop Bar','same hostel as December','Hanoi Backpackers Hostel and Rooftop Bar Hanoi')],
 wx='Cool and drizzly; clearing slowly toward spring.',
 legs=['<b>9 Mar</b> Ha Giang → Hanoi: night sleeper bus about 6 h, $10–15 (£8–11), arriving 04:00–06:00 on 10 Mar.','<b>13 Mar</b> Hanoi → Singapore → Australia: Scoot about £157–166, with a layover of 17 h 45 to 20 h 45 in Singapore (Australian city not confirmed; prices from an earlier search, to be re-checked).'],
 see=['[[Singapore]] layover: long enough to leave the airport.'],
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

WTDI=[0,1,2,3,4,5,6,7,8,9,10]   # chapters with a ranked 'What to do' plan
PN=lambda i:i+4
WP=lambda i:PN(i)+1
NP=15
def tabs(cur):
    names=[('p1','Cover'),('p2','Route'),('p3','Map'),('p4','Today')]
    out=''
    for h,n in names:
        a=' aria-current="page"' if h==cur else ''
        out+='<a href="#%s"%s%s>%s</a>'%(h,a,' class="tdy"' if h=='p4' else '',n)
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
    if keys[j] in SKM.REAL: w=int(w*(1.3 if keys[j]=='lotus' else 1.12)); rot=0; m='-4px -6px 14px 10px' if side=='r' else '-4px 12px 14px -6px'
    return SKM.render(i,keys[j],side,w,rot,m,dx,dy,j)
def plate(i,j):
    keys=SKM.BY[i]
    if j>=len(keys): return ''
    k=keys[j]; subj,body=SKM.SK[k]
    cap=subj.split(',')[0]
    if k in SKM.REAL: g='<img src="%s" alt="%s">'%(SKM._real(k),subj)
    else: g='<svg viewBox="0 0 100 100" role="img" aria-label="%s" fill="none" stroke="#3b3734" stroke-linecap="round" stroke-linejoin="round">%s</svg>'%(subj,body)
    return '<figure class="pl1">%s<figcaption>%s</figcaption></figure>'%(g,cap)
def item(x):
    t=L(x)
    m=re.match(r'^(.*?</a>|[^(]*?)\s*\((.*)\)\s*$',t,re.S)
    if m and '(' not in m.group(1): return '<div class="it"><b>%s</b> <span>%s</span></div>'%(m.group(1),m.group(2))
    return '<div class="it">%s</div>'%t
MODES=r'\b(?:bus or limousine van|limousine van|on foot|limousine bus|night sleeper bus|sleeper bus|night bus|slow boat|direct minivan|minibus|minivan|bus|train|flight|ferry|boat|taxi|van|metro)\b'
def hop(x):
    """one journey leg as its own block: 'A to B (mode)' as the title, details underneath, rule lines between"""
    m=re.match(r'^(?:<b>(.*?)</b>\s*)?([^:]+?→[^:]+?):\s*(.*)$',x,re.S)
    if not m:
        return '<div class="hop"><p class="hn">%s</p></div>'%L(auto(x))
    dt,route,body=m.groups()
    sp=re.split(r'\.\s+(?=[A-Z])',body,1)
    first,rest=(sp+[''])[:2]
    mm=None
    for q in re.finditer(MODES,first):
        pre=first[:q.start()]
        if pre.count('[[')==pre.count(']]'): mm=q; break
    mode=''
    if mm:
        mode=mm.group(0); first=first[:mm.start()]+first[mm.end():]
        first=re.sub(r'^\s*(?:or\s+)?','',first)
    first=re.sub(r'\s{2,}',' ',first).strip(' ,;')
    first=re.sub(r'^(?:direct|mini)\b\s*','',first) if mode else first
    t='<div class="ht"><b>%s</b>%s%s</div>'%(route.strip(),' <i>(%s)</i>'%mode if mode else '',('<span>%s</span>'%dt) if dt else '')
    t+='<div class="hm">%s</div>'%first if first else ''
    if rest.strip(): t+='<p class="hn">%s.</p>'%rest.strip().rstrip('.')
    return '<div class="hop">%s</div>'%L(auto(t))
LORE=[
'Thăng Long, the “Ascending Dragon”, became a capital in 1010 and has barely stopped being one since. Hoàn Kiếm Lake carries a legend: a golden turtle rose to take back the magic sword that helped Lê Lợi drive out the Ming in 1428. Around it, the Old Quarter keeps its medieval guild layout, one lane for silver, one for silk, one for tin, now crammed with motorbikes, pavement kitchens and knee-high stools. Egg coffee was invented here in the 1940s when milk ran short. Loud, cheap, endlessly edible and strangely beautiful at dusk, an ideal place to begin.',
'Hoa Lư, a short ride away, was Vietnam’s capital from 968 to 1010, before the court moved north to Hanoi. The surrounding plain is flooded paddy broken by limestone towers rising straight out of the water, some hollowed by caves that boats slip through, with the rowers often steering by foot. Trang An and Tam Cốc are the best of it; Hang Múa’s stairway climbs about 500 steps to a view over the whole river maze. Film crews chose it as the backdrop for Kong: Skull Island (2017). Quiet, green and a clean break after the capital.',
'Huế was the seat of the Nguyễn emperors from 1802 until the last of them abdicated in 1945, and its Citadel, a walled city inside a city modelled on Beijing’s Forbidden City, still stands beside the Perfume River despite heavy damage in the 1968 Tet fighting. Emperors’ tombs hide in pine hills upriver, and the food (bún bò Huế, tiny steamed cakes) was once palace cooking. A few hours south, Hội An was a major trading port from the fifteenth century, visited by Japanese, Chinese and European merchants; its Old Town, lantern-lit on the river at night, survived the wars almost untouched and was listed by UNESCO in 1999. Tailors, cao lầu noodles and an easy beach.',
'Perched at about 1,500 m, Đà Lạt was found in 1893 by the Swiss-French doctor Alexandre Yersin, who also identified the plague bacillus, and the French made it a hill station to escape the lowland heat. Pine forests, flower farms, lakes, villas and the last emperor’s summer palace remain, the weather stays cool all year, and the highlands grow much of Vietnam’s coffee. The Crazy House, an architect’s melted fairytale of tree-trunk towers and tunnels, opened in 1990 and keeps growing. Canyons and waterfalls nearby suit anyone wanting some adrenaline.',
'Saigon began as Prey Nokor, a Khmer fishing town, became the French capital of Cochinchina and was renamed Hồ Chí Minh City after reunification in 1976, though everyone still says Saigon. Millions of motorbikes flow around French colonial landmarks, glass towers and the Chinese warrens of Chợ Lớn. The Củ Chi tunnels, a network of about 250 km dug during the war, and the War Remnants Museum give the harder history. South of the city, the Mekong splits into the delta’s nine mouths: a world of canals, coconut groves, floating markets at Cái Răng and houses on stilts. Hot, fast and the best nightlife of the trip.',
'The Khmer capital since the 1860s, Phnom Penh sits where the Mekong, Tonle Sap and Bassac rivers meet, and takes its name from a legendary woman, Daun Penh, who raised a hill temple there in 1373. The Royal Palace and its Silver Pagoda shine; Tuol Sleng, a school turned Khmer Rouge prison between 1975 and 1979, is the sober counterweight. Further north, Angkor was the heart of the Khmer empire from the ninth to the fifteenth century. Angkor Wat (early twelfth century) is the largest religious monument ever built; the Bayon smiles from more than 200 carved faces; Ta Prohm is gripped by giant fig roots. Sunrise over the towers is the image everyone carries home.',
'Si Phan Don, the “Four Thousand Islands”, is where the Mekong spreads up to about 14 km wide and breaks into islets and rapids, ending at Khone Phapheng, the largest falls by volume in Southeast Asia. The French, unable to sail past them, built a railway across Don Det and Don Khon in the 1890s: the only railway Laos had until the China–Laos line opened in 2021, and its stone bridge still carries bikes and walkers. Life is hammocks, sunsets and riverside bars. Up on the Bolaven Plateau, cooler and wetter, French planters began coffee and tea in the 1910s; waterfalls drop through the forest and farms offer tastings.',
'Founded in 1296 by King Mengrai as capital of the Lanna kingdom (“a million rice fields”), Chiang Mai is ringed by a square moat and brick ramparts and holds well over a hundred temples within and around the old city; Wat Phra That Doi Suthep gleams from the mountain above since 1383. Cooler than the plains and far more relaxed than Bangkok, it hums with night markets, coffee roasters and the northern noodle dish khao soi. Muay Thai, the “art of eight limbs” descended from battlefield fighting, is a national sport and Chiang Mai’s camps are famous for it: two weeks of training here is a way of living in the city, not just visiting.',
'The slow boat from Huay Xai follows the Mekong for two days through jungle and limestone, stopping overnight in Pakbeng, to reach Luang Prabang. The old royal capital of the Lan Xang kingdom, it has been listed by UNESCO since 1995 for its gilded temples, French shophouses and peninsula between two rivers. Dawn brings monks in saffron robes collecting alms; Mount Phousi gives the sunset view and Kuang Si’s turquoise falls the swim. North on the Nam Ou, Nong Khiaw is a village squeezed between sheer cliffs, with a bridge, a river and the Pha Daeng viewpoint. Muang Ngoi, upriver, feels further still from the rest of the world.',
'Điện Biên Phủ is where, after a 56-day siege ending on 7 May 1954, Viet Minh forces under Võ Nguyên Giáp defeated the French and ended colonial rule in Indochina; trenches, bunkers, a museum and Hill A1 remain in a quiet valley. Mountains rise to Sa Pa, a French hill station at about 1,500 m on the edge of Fansipan, at 3,143 m the highest summit in Indochina. Terraced rice paddies cut into the slopes, the villages belong to Hmong, Red Dao and other minorities, and mist can swallow the valley within minutes. Walking from Lao Chai to Ta Van is the classic day.',
'Hà Giang is Vietnam’s northernmost province, a high karst plateau recognised as a UNESCO Global Geopark in 2010. The loop of about 350 km winds through the Đồng Văn plateau over passes such as Mã Pì Lèng, a road cut into a cliff above the Nho Quế gorge by Hmong and other labourers between 1959 and 1965, and reaches Lũng Cú, the flag tower at the country’s northern tip. Villages with weekend markets, mountain homestays, rapid weather and some of the most dramatic scenery in the country. Riding pillion makes it a trip for looking, not steering.',
'Hanoi on a second visit reads differently: lakeside tai chi at dawn, Long Biên’s old iron bridge across the Red River, cafés tucked up narrow stairways, and the familiar pho stalls now tasting like old friends. Then Singapore, founded as a trading post by Stamford Raffles in 1819 and now one of the cleanest, most orderly cities in the world. Changi Airport is a destination of its own, its Jewel complex holding a 40 m indoor waterfall, the Rain Vortex. A neat, comfortable full stop before Australia.',
]
def chapter(i,c):
    p=PATS[i]; pn=PN(i)
    roman=['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII'][i]
    h='<div class="pg" id="p%d" data-from="%s" data-to="%s"><section class="leaf"><div class="in"><div class="frame ch2%s" data-tab="plan">'%(pn,c['frm'],c['to'],' tall' if i in WTDI else '')
    h+='<div class="run"><span>Southeast Asia</span><span>%s</span></div>'%roman
    tt=c['t'].replace('&','&amp;')
    h+='<div class="ch-head"><button type="button" class="ct" data-t="plan">Plan</button><h2 class="ch-title">%s</h2><button type="button" class="ct" data-t="about">About</button></div><div class="ch-sub">%s &middot; %s</div>'%(tt,c['d'].replace(' – ',' &ndash; ').replace('–','&ndash;'),c['sub'])
    h+='<div class="plates">'+''.join(plate(i,j) for j in range(3))+'</div>'
    if i in WTDI:
        plan='<dl class="kv"><dt>Weather</dt><dd>%s</dd></dl>'%c['wx']+GD.wtd_body(GD.WTD[i])
    else:
        plan='<dl class="kv"><dt>Weather</dt><dd>%s</dd>'%c['wx']
        plan+='<dt>See</dt><dd>'+''.join(item(x) for x in c['see'])+'</dd>'
        plan+='<dt>Eat</dt><dd>%s</dd></dl>'%L(c['eat'])
    if c.get('join'):
        tag,tt2,body,ev=c['join']
        plan+='<div class="join"><div class="tag">To join &middot; %s</div><h3>%s</h3><p>%s</p>%s</div>'%(tag.replace('–','&ndash;'),tt2.replace('’','&rsquo;'),L(body),('<p><em>%s</em></p>'%L(ev)) if ev else '')
    bh=''
    for k,(nm,note,q) in enumerate(c['beds']):
        note=gbp(note).replace(', Booking.com','').replace(' (no rating shown)','').replace('; only 3 reviews, thin evidence',' (3 reviews only)')
        bh+='<div><a href="%s">%s</a> &middot; %s &middot; %s</div>'%(gq(q+' hostel'),nm.replace('&','&amp;'),note.replace('&','&amp;'),M(q))
    def arriving(x):
        m=re.match(r'<b>(\d+) (\w+)</b>',x)
        if not m: return True
        mo={'Dec':12,'Jan':1,'Feb':2,'Mar':3}[m.group(2)]
        iso='%d-%02d-%02d'%(2026 if mo==12 else 2027,mo,int(m.group(1)))
        return not(iso==c['to'] and iso!=c['frm'])
    ctext=' '.join([c['t'],c['sub'],c['you'],' '.join(c['see']),c['eat']]).replace('&amp;','&')
    def here(x,k):
        if k==0 or '→' not in x: return True
        m=re.match(r'(?:<b>.*?</b>\s*)?([^:]+?):',re.sub(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]',r'\1',x))
        if not m: return True
        dest=re.sub(r'\(.*?\)','',m.group(1).split('→')[-1]).strip()
        return dest.split()[0] in ctext or any(re.sub(r'\[\[([^\]|]+)(?:\|[^\]]+)?\]\]',r'\1',y).replace('</b>','|').split('|')[-1].strip().startswith(dest) for y in c['legs'] if y is not x)
    gt=''.join(hop(x) for k,x in enumerate(c['legs']) if arriving(x) and here(x,k))
    about='<p class="about">%s</p>'%L(auto(c['you']))
    about+='<h3 class="sh2">The story</h3><div class="lore"><p>%s</p></div>'%L(auto(GD.LOREX.get(i) or LORE[i]))
    if i in GD.TL: about+='<h3 class="sh2">Timeline</h3>'+GD.timeline(*GD.TL[i])
    if gt: plan+='<details class="after"><summary>Getting there</summary><div class="plan">%s</div></details>'%gt
    plan+='<details class="after"><summary>Beds</summary><div class="plan bd">%s</div></details>'%bh
    h+='<div class="tp tp-plan">%s</div><div class="tp tp-about">%s</div>'%(plan,about)
    h+='</div></div>'+tabs('p4')+'</section></div>\n'
    return h

# ---------- route page ----------
ROM=['I','II','III','IV','V','VI','VII','VIII','IX','X','XI','XII']
ctry=['vn','vn','vn','vn','vn','kh','la','th','la','vn','vn','vn']
cname=['Vietnam','Vietnam','Vietnam','Vietnam','Vietnam','Cambodia','Laos','Thailand','Laos','Vietnam','Vietnam','Vietnam']
rd=['21–28 Dec','28–31 Dec','31 Dec–6 Jan','6–11 Jan','11–17 Jan','17–24 Jan','24 Jan–1 Feb','1–19 Feb','19–28 Feb','28 Feb–6 Mar','6–9 Mar','9–13 Mar']
rn=['Hanoi','Phong Nha','Hue &amp; Hoi An','Da Lat','Saigon &amp; Mekong','Phnom Penh &amp; Angkor','Southern Laos','Chiang Mai','Slow Boat, Nong Khiaw','Dien Bien Phu, Sapa','Ha Giang','Hanoi, then Australia']
rdays=[7,3,6,5,6,7,8,18,9,6,3,4]
mh=[30,30,37,30,30,32,37,83,41,30,30,30]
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
<div class="small">The Fifth Leg</div><h1>SOUTHEAST<br>ASIA</h1><hr class="rule">
<svg class="seal" viewBox="0 0 440 421" aria-hidden="true"><image href="LOTUSGOLD" x="0" y="0" width="440" height="421"/></svg><hr class="rule">
<div class="sub">The auspicious plan</div>
<div class="small foot">Vietnam &middot; Cambodia &middot; Laos &middot; Thailand</div>
</a></div></section></div>
'''

# ---------- map ----------
import random,math
K=23.5; LON0=97.6; LAT0=23.9; LAT1=0.6
W=int(12.8*K); H=int((LAT0-LAT1)*K)
def P(lon,lat): return ((lon-LON0)*K,(LAT0-lat)*K)
def pts(l): return ' '.join('%.1f,%.1f'%P(*p) for p in l)
def cr(pl,t=.5,close=False):
    q=[P(*x) for x in pl]
    d='M%.1f %.1f'%q[0]
    for i in range(len(q)-1):
        p0=q[i-1] if i>0 else q[i]; p1=q[i]; p2=q[i+1]; p3=q[i+2] if i+2<len(q) else q[i+1]
        c1=(p1[0]+(p2[0]-p0[0])*t/3, p1[1]+(p2[1]-p0[1])*t/3)
        c2=(p2[0]-(p3[0]-p1[0])*t/3, p2[1]-(p3[1]-p1[1])*t/3)
        d+=' C%.1f %.1f %.1f %.1f %.1f %.1f'%(c1+c2+p2)
    return d+(' Z' if close else '')
vn_coast=[(107.9,21.5),(106.9,20.7),(106.0,19.7),(105.8,18.7),(106.8,17.6),(107.75,16.55),(108.3,16.05),(109.05,15.1),(109.35,13.9),(109.3,12.3),(109.2,11.4),(108.1,10.8),(107.1,10.3),(106.7,9.8),(105.4,9.0),(104.85,8.6),(104.8,9.6),(104.5,10.4)]
gulf_coast=[(103.6,10.6),(103.1,11.5),(102.5,12.2),(101.5,12.6),(100.9,13.4),(100.5,13.5),(100.1,13.1),(99.9,12.4),(99.4,11.0),(99.2,10.2),(99.35,9.2),(99.9,8.5),(100.1,7.9),(100.6,7.2),(101.3,6.9),(101.8,6.4),(102.25,6.15),(103.15,5.3),(103.4,3.8),(103.5,3.1),(103.85,2.45),(104.2,1.75),(103.9,1.32),(103.5,1.3)]
andaman=[(103.5,1.3),(102.3,2.15),(101.8,2.6),(101.3,3.0),(100.8,3.9),(100.4,5.0),(100.35,5.8),(100.1,6.4),(99.6,7.4),(99.0,7.95),(98.5,8.4),(98.3,9.2),(98.55,10.0),(98.6,11.0),(98.55,12.2),(98.2,13.6),(98.15,14.3),(97.85,15.3),(97.6,16.5)]
coast_full=vn_coast+gulf_coast+andaman[1:]
EXL,EXR,EXT,EXB=120,120,150,120
china_e=[(116.8,23.0),(115.5,22.7),(114.3,22.3),(113.5,22.2),(112.5,21.7),(111.5,21.4),(110.6,21.2),(110.5,20.6),(110.2,20.25),(109.9,20.7),(109.8,21.4),(109.1,21.5),(108.3,21.6)]
mm_w=[(97.25,16.5),(96.85,16.8),(96.2,16.55),(95.6,15.95),(94.9,15.9),(94.3,16.0),(94.4,17.0),(94.4,18.2),(93.8,19.1),(93.2,19.9),(92.5,20.8),(91.9,21.9)]
poly=[(91.9,31.8),(116.8,31.8)]+china_e+coast_full+mm_w
suma_ne=[(95.3,5.6),(96.4,5.3),(97.5,5.0),(98.3,4.1),(98.8,3.7),(99.7,3.1),(100.4,2.6),(101.4,2.0),(102.1,1.5),(102.7,0.9),(103.4,0.3),(103.7,-0.6),(104.3,-1.4),(104.9,-2.2),(105.5,-3.2),(105.8,-4.6),(105.9,-7.5)]
suma_w=[(95.5,5.0),(96.1,4.1),(97.0,3.0),(97.8,2.2),(98.8,1.7),(99.5,0.5),(100.3,-0.9),(101.2,-2.0),(102.2,-3.6),(103.3,-4.8),(104.0,-7.5)]
suma_poly=suma_ne+suma_w[::-1]
borneo_poly=[(117.0,5.2),(114.9,5.0),(114.0,4.4),(113.0,3.2),(111.8,2.3),(110.4,1.9),(109.65,2.05),(109.2,1.3),(109.0,0.5),(109.0,-0.2),(109.4,-1.0),(110.0,-1.9),(110.4,-2.7),(111.2,-3.0),(112.0,-3.4),(113.0,-3.7),(114.0,-3.5),(115.0,-3.8),(117.0,-4.5)]
cm_border=[(97.5,28.4),(98.6,27.3),(98.7,26.0),(98.2,24.9),(97.7,24.2),(98.7,24.1),(99.3,23.1),(99.6,22.2),(100.2,21.5),(101.2,21.0)]
vb=[(102.1,22.4),(103.0,21.5),(104.0,20.3),(104.8,19.2),(105.6,18.0),(106.5,17.0),(107.3,16.3),(107.5,15.2),(107.6,14.5),(107.5,13.5),(107.5,12.0),(106.8,11.5),(106.0,11.2),(105.2,10.8),(104.5,10.4)]
vn_north=[(102.1,22.4),(103.0,22.55),(104.0,22.8),(105.0,23.35),(106.0,22.95),(107.0,22.0),(108.0,21.5)]
kb=[(107.6,14.5),(106.5,14.4),(105.9,14.1),(105.1,14.2),(104.6,14.4),(103.5,14.3),(102.9,14.2),(102.5,12.3)]
lb=[(100.1,20.4),(100.4,19.5),(101.1,17.9),(102.6,17.9),(103.9,18.3),(104.8,17.3),(105.1,16.2),(105.6,15.7),(105.5,14.15)]
ln=[(100.1,20.4),(101.2,21.0),(102.1,22.4)]
mm=[(98.55,10.0),(98.6,12.0),(99.0,13.5),(98.6,15.0),(98.1,16.5),(97.7,18.0),(98.0,19.5),(99.0,20.1),(100.1,20.4)]
borders=[vb,vn_north,kb,lb,ln,mm]
vn_poly=vn_north+vn_coast+[(104.5,10.4)]+vb[::-1][1:-1]
kh_poly=kb+[(102.5,12.2),(103.1,11.5),(103.6,10.6),(104.5,10.4)]+vb[::-1][1:7]
la_poly=lb+[kb[2],kb[1]]+vb[8::-1]+ln[::-1][1:-1]
th_poly=lb+kb[3:-1]+[(102.5,12.3),(102.5,12.2),(101.5,12.6),(100.9,13.4),(100.5,13.5),(100.1,13.1),(99.9,12.4),(99.4,11.0),(99.2,10.2),(99.35,9.2),(99.9,8.5),(100.1,7.9),(100.6,7.2),(100.1,6.45),(99.6,7.4),(99.0,7.95),(98.5,8.4),(98.3,9.2)]+mm
route_order=['Hanoi','Phong Nha','Hue','Hoi An','Da Lat','Saigon','Can Tho','Chau Doc','Phnom Penh','Siem Reap','Don Det','Pakse','Vientiane','Chiang Mai','Chiang Khong','Luang Prabang','Nong Khiaw','Dien Bien Phu','Sapa','Ha Giang','Hanoi']
G={'Hanoi':(105.85,21.03),'Phong Nha':(106.31,17.61),'Hue':(107.59,16.46),'Hoi An':(108.34,15.88),'Da Lat':(108.44,11.94),'Saigon':(106.70,10.78),'Can Tho':(105.78,10.04),'Chau Doc':(105.12,10.70),'Phnom Penh':(104.92,11.56),'Siem Reap':(103.86,13.36),'Don Det':(105.93,13.98),'Pakse':(105.78,15.12),'Vientiane':(102.6,17.97),'Chiang Mai':(98.99,18.79),'Chiang Khong':(100.4,20.27),'Luang Prabang':(102.14,19.89),'Nong Khiaw':(102.61,20.57),'Dien Bien Phu':(103.02,21.39),'Sapa':(103.84,22.34),'Ha Giang':(104.98,22.82)}
CP={'Hanoi':3,'Phong Nha':4,'Hue':5,'Hoi An':5,'Da Lat':6,'Saigon':7,'Can Tho':7,'Chau Doc':7,'Phnom Penh':8,'Siem Reap':8,'Don Det':9,'Pakse':9,'Vientiane':9,'Chiang Mai':10,'Chiang Khong':11,'Luang Prabang':11,'Nong Khiaw':11,'Dien Bien Phu':12,'Sapa':12,'Ha Giang':13}
CP={k:v+1 for k,v in CP.items()}
col={'vn':'#9a4b3c','kh':'#a07428','la':'#4d7a6e','th':'#58708a'}
INK='#34302d'; BR='#6b5236'; RIV='#4f6f78'
R=random.Random(11)
svg='<svg class="mapsvg" viewBox="0 0 %d %d" role="img" aria-label="Sketch map of the route" fill="none" stroke-linecap="round" stroke-linejoin="round" style="width:100%%;height:100%%">'%(W,H)
i_open=len(svg)
cd=cr(coast_full,t=.9)
landpoly=''.join('<polygon points="%s"/>'%pts(q) for q in (poly,suma_poly,borneo_poly))
cd2=cr(china_e+coast_full+mm_w,t=.9)
defs='<defs><linearGradient id="gt" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient><linearGradient id="gl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient><linearGradient id="gr" x1="1" y1="0" x2="0" y2="0"><stop offset="0" stop-color="#000"/><stop offset="1" stop-color="#000" stop-opacity="0"/></linearGradient>'
defs+=''
#defs+='<filter id="wob" x="-5%%" y="-5%%" width="110%%" height="110%%"><feTurbulence type="fractalNoise" baseFrequency=".035" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="2.6"/></filter>'
defs+=''
#defs+='<filter id="soft"><feGaussianBlur stdDeviation="1.1"/></filter>'
rings=[(3.2,.5),(7,.34),(11.5,.2)]
defs+='</defs>'
svg+=defs
svg+='<g>'
# sea lining: offset contour lines of the coast (pure vector, no masks)
import numpy as _np
from PIL import Image as _I, ImageDraw as _D
from scipy import ndimage as _ndi
from skimage import measure as _ms
_res=3
_W2=W+EXL+EXR; _H2=H+EXT+EXB
_im=_I.new('L',(_W2*_res,_H2*_res),0); _dr=_D.Draw(_im)
for _pl in (poly,suma_poly,borneo_poly):
    _dr.polygon([((x+EXL)*_res,(y+EXT)*_res) for x,y in (P(*q) for q in _pl)],fill=255)
_land=_np.asarray(_im)>0
_dist=_ndi.gaussian_filter(_ndi.distance_transform_edt(~_land)/_res,1.2)
svg+='<g class="L-sea" fill="none" stroke="%s" stroke-width=".7">'%BR
for d,o in rings:
    for c in _ms.find_contours(_dist,d):
        if len(c)<40: continue
        c=_ms.approximate_polygon(c,.9)
        seg=[];out=''
        for r_,c_ in c:
            x,y=c_/_res-EXL,r_/_res-EXT
            if -EXL+3<x<W+EXR-3 and -EXT+3<y<H+EXB-3: seg.append((x,y))
            else:
                if len(seg)>3: out+='M'+' L'.join('%.1f %.1f'%s for s in seg)
                seg=[]
        if len(seg)>3: out+='M'+' L'.join('%.1f %.1f'%s for s in seg)
        if out: svg+='<path d="%s" opacity="%s"/>'%(out,o)
svg+='</g>'
# land: soft base, country washes
svg+='<g fill="#f0c58c" fill-opacity=".75">%s</g>'%landpoly
china_poly=vn_north+china_e[::-1]+[(116.8,31.8),(97.5,31.8)]+cm_border+ln[2:]
myan_poly=mm+cm_border[::-1]+[(91.9,28.4),(91.9,21.9)]+mm_w[::-1]+[(97.6,16.5),(97.85,15.3),(98.15,14.3),(98.2,13.6),(98.55,12.2),(98.6,11.0),(98.55,10.0)]
svg+='<clipPath id="landclip"><path d="%s"/></clipPath><g clip-path="url(#landclip)">'%cr(poly,t=.9,close=True)
for pl,c,o in [(vn_poly,'vn',.12),(kh_poly,'kh',.14),(la_poly,'la',.12),(th_poly,'th',.10),(china_poly,'la',.07),(myan_poly,'kh',.09)]:
    svg+='<path d="%s" fill="%s" opacity="%s" stroke="none"/>'%(cr(pl,t=.5,close=True),col[c],o)
svg+='</g>'
def cr_xy(q,t=.7):
    q=list(q)+q[:2]; d='M%.1f %.1f'%q[1]
    for i in range(1,len(q)-2):
        p0,p1,p2,p3=q[i-1],q[i],q[i+1],q[i+2]
        c1=(p1[0]+(p2[0]-p0[0])*t/3,p1[1]+(p2[1]-p0[1])*t/3); c2=(p2[0]-(p3[0]-p1[0])*t/3,p2[1]-(p3[1]-p1[1])*t/3)
        d+=' C%.1f %.1f %.1f %.1f %.1f %.1f'%(c1+c2+p2)
    return d+'Z'
# islands
_IR=random.Random(5)
def isl(lo,la,rx,ry,rot=0):
    x,y=P(lo,la); n=11; q=[]
    for k in range(n):
        t=2*math.pi*k/n; r=1+_IR.uniform(-.17,.17)
        px,py=rx*r*math.cos(t),ry*r*math.sin(t); c_,s_=math.cos(math.radians(rot)),math.sin(math.radians(rot))
        q.append((x+px*c_-py*s_,y+px*s_+py*c_))
    return '<path d="%s" fill="#f0c58c" fill-opacity=".6" stroke="%s" stroke-width="1"/>'%(cr_xy(q),INK)
for a in [] and [(103.98,10.25,4.6,9.5,10),(106.6,8.7,2.2,3.2,0),(107.0,20.8,3,2,0),(100.0,9.55,3,3,0),(98.38,8.0,3.0,7.5,8),(99.75,6.4,3.5,2.6,0),(100.3,5.4,2,3,0),(102.35,12.05,2.6,6,40),(103.8,1.35,2,1.4,0),(105.0,20.7,1.5,1.2,0)]:
    svg+=isl(*a)
# coast line
svg+='<path d="%s" stroke="%s" stroke-width="1.35" opacity=".9"/>'%(cd2,INK)
for _q in (suma_poly,borneo_poly): svg+='<path d="%s" stroke="%s" stroke-width="1.35" opacity=".9"/>'%(cr(_q,t=.7,close=True),INK)
# borders (thin solid, soft)
for bd in borders+[cm_border]:
    svg+='<path d="%s" stroke="#6e3a2c" stroke-width="1.5" opacity=".85"/>'%cr(bd)
# mountains
def rng(a,b,n,s,jit=.18):
    out=''
    n=max(2,int(n*.6))
    for i in range(n):
        t=(i+.5)/n; lo=a[0]+(b[0]-a[0])*t+R.uniform(-jit,jit); la=a[1]+(b[1]-a[1])*t+R.uniform(-jit,jit)
        x,y=P(lo,la); h=s*R.uniform(.8,1.25); w=h*1.05
        out+='<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f" stroke="%s" stroke-width=".9"/>'%(x-w,y,x,y-h,x+w,y,BR)
        out+='<path d="M%.1f %.1f L%.1f %.1f M%.1f %.1f L%.1f %.1f M%.1f %.1f L%.1f %.1f" stroke="%s" stroke-width=".55" opacity=".8"/>'%(x+.2,y-h*.95,x+w*.18,y-h*.35, x+w*.35,y-h*.6,x+w*.55,y-h*.15, x+w*.65,y-h*.35,x+w*.85,y-h*.02,BR)
    return out
svg+='<g class="L-mtn">'
for a,b,n,s in [((103.5,22.6),(104.9,21.3),7,4.6),((104.5,23.0),(106.4,22.6),6,4),((101.2,20.9),(102.9,19.6),5,4),((104.9,19.4),(107.4,13.4),15,4.4),((107.7,12.9),(108.5,11.8),4,3.6),((102.8,12.5),(103.9,11.4),5,3.8),((98.4,19.9),(99.6,17.4),8,4.2),((98.5,16.5),(98.9,14.6),5,3.8),((98.6,21.6),(100.0,20.7),5,4),((99.3,9.0),(99.6,8.0),3,3.4),((101.4,5.3),(101.9,3.6),5,3.8)]:
    svg+=rng(a,b,n,s)
for a,b,n,s in [((99.0,28.2),(98.8,25.6),8,4.5),((100.6,27.5),(102.6,25.6),6,4.2),((104.2,26.8),(107.2,25.6),6,4),((109.5,25.8),(112.5,25.0),5,3.8),((94.5,19.6),(94.6,16.6),6,4),((96.8,4.8),(103.6,-3.4),14,3.8),((112.0,1.6),(115.2,3.4),5,4)]:
    svg+=rng(a,b,n,s)
svg+='</g>'
# rivers
svg+='<g class="L-riv">'
def river(pl,w=1.0): return '<path d="%s" stroke="%s" stroke-width="%s" opacity=".85"/>'%(cr(pl,t=.7),RIV,w)
mek=[(101.2,21.6),(100.6,20.8),(100.1,20.35),(100.9,20.1),(101.7,19.9),(102.14,19.85),(101.9,19.2),(101.9,18.4),(102.6,17.95),(103.5,18.2),(104.3,17.9),(104.8,17.3),(105.1,16.2),(105.6,15.7),(105.85,15.1),(105.95,14.2),(105.95,13.5),(106.0,12.6),(105.5,11.95),(104.95,11.58)]
svg+=river(mek,1.3)
svg+=river([(104.95,11.58),(105.35,10.95),(105.9,10.4),(106.6,10.15),(106.75,10.1)],1)
svg+=river([(104.95,11.58),(105.1,10.7),(105.5,10.1),(106.0,9.7),(106.4,9.4)],1)
svg+=river([(105.1,10.7),(105.5,10.05),(105.0,9.3),(104.85,8.9)],.8)
svg+=river([(103.0,23.4),(103.9,22.5),(104.4,22.1),(104.9,21.6),(105.4,21.25),(105.85,21.0),(106.3,20.5),(106.6,20.2)],1.2)
svg+=river([(104.9,21.6),(105.2,21.9),(105.5,22.2)],.7)
svg+=river([(100.05,16.5),(100.1,15.3),(100.4,14.3),(100.5,13.7),(100.58,13.45)],1)
svg+=river([(104.45,12.5),(104.8,11.9),(104.93,11.6)],.9)
svg+=river([(98.8,28.8),(98.9,27.0),(98.8,25.5),(98.6,24.0),(98.2,22.5),(98.0,20.5),(97.6,18.0),(97.6,16.5)],1.1)
svg+=river([(99.0,28.8),(99.2,27.0),(99.9,25.5),(100.3,24.0),(100.9,22.5),(101.2,21.6)],1.2)
svg+=river([(100.6,25.8),(101.5,24.8),(102.3,24.0),(103.0,23.4)],.9)
svg+=river([(97.5,27.6),(97.4,25.6),(96.5,24.4),(96.0,22.0),(95.2,19.5),(95.3,17.8),(95.0,16.0)],1.2)
svg+=river([(104.3,25.0),(106.5,24.2),(108.3,23.6),(110.5,23.4),(112.0,23.1),(113.3,22.8)],1.2)
def lake(pl,t=.7):
    return '<path d="%s" fill="%s" fill-opacity=".34" stroke="%s" stroke-width=".9"/>'%(cr_xy([P(*q) for q in pl],t),RIV,RIV)
svg+=lake([(103.55,13.0),(103.85,13.17),(104.25,12.98),(104.55,12.62),(104.78,12.28),(104.62,12.12),(104.25,12.45),(103.9,12.68),(103.5,12.82)])
svg+=lake([(98.5,2.97),(98.82,2.78),(99.02,2.52),(98.8,2.32),(98.55,2.5),(98.42,2.78)])
svg+=lake([(100.38,7.95),(100.52,7.6),(100.48,7.15),(100.38,7.3),(100.34,7.65)],.5)
svg+=lake([(102.68,25.05),(102.76,24.85),(102.74,24.6),(102.65,24.7),(102.64,24.9)],.5)
svg+=lake([(100.12,25.95),(100.22,25.78),(100.2,25.6),(100.1,25.72)],.5)
svg+=lake([(96.85,20.7),(96.95,20.62),(96.93,20.45),(96.84,20.52)],.5)
svg+=lake([(105.58,22.45),(105.65,22.4),(105.62,22.36),(105.56,22.4)],.5)
svg+=lake([(102.45,18.65),(102.6,18.58),(102.62,18.45),(102.5,18.5)],.5)
svg+=lake([(105.8,21.06),(105.84,21.07),(105.84,21.04),(105.81,21.03)],.5)
svg+=lake([(108.15,12.45),(108.22,12.44),(108.2,12.36),(108.13,12.38)],.5)
svg+=lake([(100.5,-0.55),(100.62,-0.62),(100.6,-0.7),(100.5,-0.65)],.5)
# main roads (solid) and railways (ticked)
def road(pl,w=.9,op=.55): return '<path d="%s" stroke="%s" stroke-width="%s" opacity="%s"/>'%(cr(pl,t=.5),INK,w,op)
def rail(pl): return '<path d="%s" stroke="%s" stroke-width="1" opacity=".7"/><path d="%s" stroke="%s" stroke-width="4" stroke-dasharray="1 5" stroke-linecap="butt" opacity=".6"/>'%((cr(pl,t=.5),INK)*2)
svg+='<g class="L-road">'
for rd in [
 [(105.85,21.03),(105.97,20.25),(105.68,18.68),(106.6,17.47),(107.58,16.46),(108.2,16.07),(108.8,15.12),(109.22,13.78),(109.19,12.24),(108.99,11.57),(108.1,10.93),(106.7,10.78)],
 [(105.85,21.03),(106.76,21.85)],
 [(105.85,21.03),(105.4,21.32),(105.22,21.82),(104.98,22.82),(105.0,23.07),(105.17,23.12),(105.36,23.28),(105.43,23.16)],
 [(105.85,21.03),(105.34,20.81),(103.9,21.33),(103.42,21.58),(103.02,21.39)],
 [(105.4,21.32),(104.9,21.7),(103.97,22.48),(103.84,22.34)],
 [(102.95,21.23),(102.5,21.07),(102.61,20.57),(102.14,19.89),(102.45,18.93),(102.6,17.97),(104.83,17.4),(104.75,16.55),(105.78,15.12),(105.95,13.97)],
 [(105.95,13.97),(106.02,12.49),(105.37,11.99),(104.92,11.56),(104.65,12.3),(104.9,12.7),(103.86,13.36),(102.56,13.66),(101.07,13.69),(100.5,13.75)],
 [(104.92,11.56),(105.27,11.26),(106.15,11.05),(106.7,10.78)],
 [(100.5,13.75),(100.57,14.35),(100.12,15.7),(99.13,16.87),(99.5,18.29),(98.99,18.79),(99.83,19.91),(100.4,20.27)],
 [(103.4,23.4),(103.95,22.5),(104.9,21.7)]]:
    svg+=road(rd)
for rl in [[(105.85,21.03),(105.97,20.25),(105.68,18.68),(106.6,17.47),(107.58,16.46),(108.2,16.07),(109.22,13.78),(109.19,12.24),(106.7,10.78)],
 [(105.85,21.03),(105.4,21.32),(104.9,21.7),(103.97,22.48)],[(100.5,13.75),(100.57,14.35),(100.12,15.7),(99.5,18.29),(98.99,18.79)]]:
    svg+=rail(rl)
svg+='</g>'
svg+='</g>'
# route
rr=cr([G[n] for n in route_order[:-1]],t=.6)
svg+='<path id="rt1" d="%s" stroke="%s" stroke-width="2" stroke-dasharray="5 4" stroke-linecap="butt" opacity=".95"/>'%(rr,INK)
x0,y0=P(*G['Ha Giang']); x1,y1=P(*G['Hanoi'])
svg+='<path id="rt2" d="M%.1f %.1f Q%.1f %.1f %.1f %.1f" stroke="%s" stroke-width="1.7" stroke-dasharray="5 4" stroke-linecap="butt" opacity=".75"/>'%(x0,y0,(x0+x1)/2+9,(y0+y1)/2,x1,y1,INK)
import json as _js0
# direction arrows along the route (sampled by arc length, kept clear of stop dots)
def _cr_segs(pl,t=.6):
    q=[P(*x) for x in pl];out=[]
    for i in range(len(q)-1):
        p0=q[i-1] if i>0 else q[i]; p1=q[i]; p2=q[i+1]; p3=q[i+2] if i+2<len(q) else q[i+1]
        c1=(p1[0]+(p2[0]-p0[0])*t/3,p1[1]+(p2[1]-p0[1])*t/3); c2=(p2[0]-(p3[0]-p1[0])*t/3,p2[1]-(p3[1]-p1[1])*t/3)
        out.append((p1,c1,c2,p2))
    return out
def _bz(sg,u):
    a,b,c,d=sg;v=1-u
    x=v**3*a[0]+3*v*v*u*b[0]+3*v*u*u*c[0]+u**3*d[0];y=v**3*a[1]+3*v*v*u*b[1]+3*v*u*u*c[1]+u**3*d[1]
    dx=3*v*v*(b[0]-a[0])+6*v*u*(c[0]-b[0])+3*u*u*(d[0]-c[0]);dy=3*v*v*(b[1]-a[1])+6*v*u*(c[1]-b[1])+3*u*u*(d[1]-c[1])
    return x,y,math.degrees(math.atan2(dy,dx))
_segs=_cr_segs([G[n] for n in route_order[:-1]])
_xa,_ya=P(*G['Ha Giang']);_xb,_yb=P(*G['Hanoi'])
_qc=((_xa+_xb)/2+9,(_ya+_yb)/2)
_segs.append(((_xa,_ya),(_xa+2*(_qc[0]-_xa)/3,_ya+2*(_qc[1]-_ya)/3),(_xb+2*(_qc[0]-_xb)/3,_yb+2*(_qc[1]-_yb)/3),(_xb,_yb)))
_pts=[]
for sg in _segs:
    for k in range(40): _pts.append(_bz(sg,k/40))
_pts.append(_bz(_segs[-1],1.0))
_stops=[P(*G[n]) for n in route_order]
ARR=[];_acc=0;_gap=ARR_GAP=38
for i in range(1,len(_pts)):
    _acc+=math.hypot(_pts[i][0]-_pts[i-1][0],_pts[i][1]-_pts[i-1][1])
    if _acc>=_gap:
        _acc=0;x,y,a=_pts[i]
        if min(math.hypot(x-sx,y-sy) for sx,sy in _stops)>12: ARR.append((x,y,a))
        else: _acc=_gap*.6
# flight out
fx,fy=P(*G['Hanoi']); sx_,sy_=P(103.82,1.35)
svg+='<path d="M%.1f %.1f Q%.1f %.1f %.1f %.1f" stroke="%s" stroke-width="1.1" stroke-dasharray="12 5 2 5" opacity=".75"/>'%(fx,fy,P(112.3,10.5)[0],P(112.3,10.5)[1],sx_,sy_,INK)
ax,ay=P(106.1,0.75)
svg+='<path d="M%.1f %.1f L%.1f %.1f" stroke="%s" stroke-width="1.1" opacity=".75"/><path d="M%.1f %.1f l-7 -2.5 M%.1f %.1f l-3.5 -6" stroke="%s" stroke-width="1.1"/>'%(sx_,sy_,ax,ay,INK,ax,ay,ax,ay,INK)
svg+='</g>'
GEO_END=len(svg)
# labels
def T(x,y,s,size=9,fill=BR,it=True,anchor='middle',rot=0,ls=0,op=.9,halo=True,cls='hd'):
    h=' stroke="#ecc58f" stroke-width="2.6" stroke-opacity=".8" paint-order="stroke"' if halo else ''
    return '<text class="%s" x="%.1f" y="%.1f" font-size="%s" %s text-anchor="%s" fill="%s" opacity="%s" letter-spacing="%s"%s%s>%s</text>'%(cls,x,y,size,'font-style="italic"' if it else '',anchor,fill,op,ls,' transform="rotate(%d %.1f %.1f)"'%(rot,x,y) if rot else '',h,s)
def TG(x,y,*a):
    return '<g class="mk gl" data-x="%.1f" data-y="%.1f" transform="translate(%.1f %.1f)">%s</g>'%(x,y,x,y,T(0,0,*a))
dcol={'vn':'#7d3626','kh':'#7e5a14','la':'#2f5c50','th':'#3d5670'}
for nm,(lo,la),c,rot,sz,cl in [('LAOS',(103.7,18.5),'la',-52,12.5,'cn'),('VIETNAM',(106.3,21.95),'vn',0,12.5,'cn'),('CAMBODIA',(106.0,12.7),'kh',0,12.5,'cn'),('THAILAND',(101.3,15.9),'th',0,12.5,'cn'),('MALAYSIA',(102.2,4.5),'th',-35,12,'cn'),('MYANMAR',(98.3,20.2),'th',-82,12.5,'cn'),('CHINA',(106.3,24.7),'th',0,13,'cn'),('YUNNAN',(101.0,25.6),'th',0,9.5,'cn pv'),('GUANGXI',(108.4,24.6),'th',0,9,'cn pv'),('GUANGDONG',(111.2,24.5),'th',0,9,'cn pv'),('SUMATRA',(101.2,0.3),'kh',-40,12,'cn'),('BORNEO',(112.0,2.6),'kh',0,12,'cn')]:
    x,y=P(lo,la); svg+=TG(x,y,nm,sz,dcol[c],False,'middle',rot,2.2,1,True,'hd '+cl)
for nm,lo,la,rot,sz in [('South China Sea',110.0,9.5,-80,9.5),('Gulf of Thailand',101.4,9.7,0,8.5),('Gulf of Tonkin',108.0,19.9,-20,8),('Andaman Sea',97.95,5.9,-70,8.5),('Bay of Bengal',93.4,14.0,-78,8.5),('Strait of Malacca',99.9,3.9,-35,7.5)]:
    x,y=P(lo,la); svg+=TG(x,y,nm,sz,BR,True,'middle',rot,.5,.8,False,'hd sn')
for nm,lo,la,rot,sz in [('Mekong',103.6,18.55,12,7.5)]:
    if sz: x,y=P(lo,la); svg+=TG(x,y,nm,sz,RIV if nm in ('Mekong','Red R.','Tonle Sap') else BR,True,'middle',rot,.3,.85,False,'hd sn')
# extra towns
svg+='<g class="L-town">'
for nm,lo,la,dx,dy,an in [] and [('Bangkok',100.5,13.75,-6,4,'end'),('Nha Trang',109.2,12.25,5,3,'start'),('Phuket',98.4,7.9,6,3,'start'),('Kuala Lumpur',101.7,3.15,-5,3,'end'),('Singapore',103.82,1.35,-5,3,'end'),('Yangon',96.15,16.8,-5,4,'end'),('Mandalay',96.08,21.97,5,3,'start'),('Kunming',102.7,25.05,5,3,'start'),('Nanning',108.37,22.82,5,3,'start'),('Guangzhou',113.26,23.13,-5,-3,'end'),('Haikou',110.35,20.04,5,3,'start'),('Medan',98.67,3.6,-5,3,'end'),('Banda Aceh',95.32,5.55,5,-3,'start'),('Padang',100.35,-0.95,-5,3,'end'),('Kuching',110.35,1.55,5,3,'start'),('Pontianak',109.34,-0.03,-5,3,'end')]:
    if lo==0: continue
    x,y=P(lo,la)
    svg+='<g class="mk tw" data-x="%.1f" data-y="%.1f" transform="translate(%.1f %.1f)"><circle cx="0" cy="0" r="1.9" fill="#ecc58f" stroke="%s" stroke-width="1"/>'%(x,y,x,y,INK)+T(dx,dy,nm,7.8,BR,True,an,0,0,.95,True)+'</g>'
svg+='</g>'
SIGHTS=[('Temple of Literature',105.836,21.028,4,(-3,-4,'end')),('Hoa Lo Prison',105.846,21.022,4,(-3,6,'end')),('Hoan Kiem Lake',105.853,21.029,4,(3,-4,'start')),
('Paradise Cave',106.21,17.53,5,(-3,3,'end')),('Phong Nha Cave',106.30,17.59,5,(3,3,'start')),
('Imperial Citadel',107.578,16.469,6,(3,-3,'start')),('Khai Dinh tomb',107.590,16.400,6,(3,5,'start')),('Hoi An Old Town',108.328,15.877,6,(3,5,'start')),('An Bang Beach',108.358,15.909,6,(3,-2,'start')),
('Datanla',108.449,11.905,7,(3,3,'start')),('Crazy House',108.430,11.935,7,(-3,-1,'end')),
('War Remnants Museum',106.692,10.779,8,(-3,-3,'end')),('Cho Lon',106.660,10.752,8,(-3,6,'end')),('Cu Chi tunnels',106.462,11.142,8,(-3,0,'end')),('Cai Rang market',105.747,10.005,8,(-3,6,'end')),('Ben Tre',106.375,10.241,8,(-3,3,'end')),
('Tuol Sleng',104.917,11.549,9,(-3,6,'end')),('Royal Palace',104.931,11.566,9,(3,-3,'start')),('Angkor Wat',103.867,13.412,9,(-3,6,'end')),('Bayon',103.859,13.441,9,(-3,-3,'end')),('Ta Prohm',103.889,13.435,9,(3,-1,'start')),('Beng Mealea',104.238,13.473,9,(3,4,'start')),('Banteay Srei',103.963,13.599,9,(3,-2,'start')),
('Bolaven Plateau',106.2,15.1,10,(3,0,'start')),
('Old city, Chiang Mai',98.987,18.787,11,(3,6,'start')),
('Kuang Si Falls',102.286,19.749,12,(3,5,'start')),('Pha Daeng',102.62,20.585,12,(3,-2,'start')),('Muang Ngoi',102.69,20.605,12,(3,0,'start')),
('A1 Hill',103.016,21.386,13,(3,0,'start')),('Lao Chai to Ta Van',103.88,22.300,13,(3,5,'start')),('Fansipan',103.775,22.303,13,(-3,-2,'end')),
('Quan Ba',104.99,23.07,14,(-3,5,'end')),('Yen Minh',105.17,23.12,14,(-1,6,'middle')),('Dong Van',105.36,23.28,14,(3,-2,'start')),('Ma Pi Leng Pass',105.40,23.23,14,(3,5,'start')),('Lung Cu',105.32,23.36,14,(-3,-3,'end')),
('Singapore layover',103.82,1.35,15,(4,-4,'start')),
('Marble Mountains',108.263,16.004,6,(-3,-1,'end')),('My Son',108.124,15.764,6,(-3,3,'end')),('Hai Van Pass',108.109,16.210,6,(3,-1,'start')),
('Langbiang',108.44,12.04,7,(3,-3,'start')),('Mui Ne dunes',108.29,10.94,7,(3,2,'start')),
('Choeung Ek',104.902,11.484,9,(3,3,'start')),
('Kampot',104.18,10.61,9,(3,-3,'start')),('Kep',104.31,10.485,9,(3,5,'start')),('Bokor Hill',104.05,10.63,9,(-3,-2,'end')),('Otres Beach',103.553,10.570,9,(0,7,'middle')),('Koh Rong',103.275,10.668,9,(-3,-2,'end')),('Koh Rong Sanloem',103.308,10.582,9,(-3,4,'end'))]
off={'Hanoi':(9,4,'start'),'Phong Nha':(-9,5,'end'),'Hue':(-9,14,'end'),'Hoi An':(10,-4,'start'),'Da Lat':(-8,4,'end'),'Saigon':(9,5,'start'),'Can Tho':(2,15,'middle'),'Chau Doc':(9,-5,'start'),'Phnom Penh':(-8,4,'end'),'Siem Reap':(-8,4,'end'),'Don Det':(9,-6,'start'),'Pakse':(-8,3,'end'),'Vientiane':(8,5,'start'),'Chiang Mai':(-4,17,'start'),'Chiang Khong':(0,0,'end'),'Luang Prabang':(8,16,'start'),'Nong Khiaw':(-9,4,'end'),'Dien Bien Phu':(-8,-3,'end'),'Sapa':(-8,-5,'end'),'Ha Giang':(0,-10,'middle')}
big=('Hanoi','Hue','Da Lat','Saigon','Phnom Penh','Siem Reap','Pakse','Chiang Mai','Luang Prabang','Sapa','Ha Giang')
for n,(lo,la) in G.items():
    if n in ('Can Tho','Chau Doc','Vientiane','Chiang Khong','Dien Bien Phu'): continue
    x,y=P(lo,la); dx,dy,an=off[n]; bg=n in big
    lab='' if n=='Chiang Khong' else n
    _c=C[CP[n]-4]; _top=[]
    _lo,_la=G[n]
    for _s in sorted([q for q in SIGHTS if q[3]==CP[n] and abs(q[1]-_lo)<.75 and abs(q[2]-_la)<.75],key=lambda q:(q[1]-_lo)**2+(q[2]-_la)**2)[:3]: _top.append(_s[0])
    if len(_top)<2:
        for _e in _c['see']:
            _m=re.search(r'\[\[([^|\]]+)',_e)
            if _m and not _e.startswith('Safety') and _m.group(1) not in _top: _top.append(_m.group(1).strip())
    _nt=(datetime.date.fromisoformat(_c['to'])-datetime.date.fromisoformat(_c['frm'])).days
    _dd=_c['d'].replace(' – ',' – ')+(' · %d night%s'%(_nt,'' if _nt==1 else 's') if _nt>0 else '')
    svg+='<a href="#p%d" class="mk pn" data-n="%s" data-d="%s" data-t="%s" data-x="%.1f" data-y="%.1f" transform="translate(%.1f %.1f)"><circle cx="0" cy="0" r="7" fill="#000" fill-opacity="0" stroke="none"/><circle cx="0" cy="0" r="%s" fill="%s" stroke="%s" stroke-width="1.3"/><text class="hd %s" x="%.1f" y="%.1f" font-size="%s" text-anchor="%s" fill="%s" stroke="#ecc58f" stroke-width="3.2" stroke-opacity=".9" paint-order="stroke" %s>%s</text></a>'%(PN(CP[n]-4),n,_dd,'|'.join(x_.replace('"','') for x_ in _top[:3]),x,y,x,y,'4.6' if bg else '3.4',INK if bg else '#ecc58f',INK,'cl' if bg else 'cs',dx,dy,'13.5' if bg else '10.5',an,INK,'' if bg else 'font-style="italic"',lab)
# sights layer (positions approximate; shown when zoomed in)
svg+='<g class="L-sight">'
SQ={'A1 Hill':'A1 Hill Dien Bien Phu','Paradise Cave':'Paradise Cave Phong Nha','Phong Nha Cave':'Phong Nha Cave boat tour','Crazy House':'Crazy House Da Lat','Datanla':'Datanla Falls Da Lat','Pha Daeng':'Pha Daeng peak Nong Khiaw','Muang Ngoi':'Muang Ngoi Neua','Royal Palace':'Royal Palace Phnom Penh','Cho Lon':'Cho Lon Saigon','Old city, Chiang Mai':'Chiang Mai old city','Singapore layover':'Singapore layover things to do','Imperial Citadel':'Hue Imperial Citadel','Khai Dinh tomb':'Khai Dinh tomb Hue','Lao Chai to Ta Van':'Lao Chai to Ta Van trek Sapa','Quan Ba':'Quan Ba Ha Giang','Yen Minh':'Yen Minh Ha Giang','Dong Van':'Dong Van Ha Giang','Lung Cu':'Lung Cu flag tower','Marble Mountains':'Marble Mountains Da Nang','My Son':'My Son Sanctuary Hoi An','Langbiang':'Langbiang mountain Da Lat','Mui Ne dunes':'Mui Ne sand dunes','Choeung Ek':'Choeung Ek Killing Fields Phnom Penh','Kampot':'Kampot Cambodia things to do','Kep':'Kep Cambodia crab market','Bokor Hill':'Bokor Hill Station Kampot','Otres Beach':'Otres Beach Sihanoukville','Koh Rong':'Koh Rong beaches Cambodia','Koh Rong Sanloem':'Koh Rong Sanloem Saracen Bay'}
for nm,lo,la,pg_,(dx,dy,an) in SIGHTS:
    x,y=P(lo,la)
    svg+='<a href="%s" target="_blank" rel="noopener" class="mk sg" data-x="%.1f" data-y="%.1f" transform="translate(%.1f %.1f)"><g transform="scale(2.4)"><circle cx="0" cy="0" r="1.2" fill="#ecc58f" stroke="%s" stroke-width=".8"/><text class="hd sl" x="%.1f" y="%.1f" font-size="3.8" font-style="italic" text-anchor="%s" fill="%s" stroke="#ecc58f" stroke-width="1.4" stroke-opacity=".85" paint-order="stroke">%s</text></g></a>'%(gq(SQ.get(nm,nm)),x,y,x,y,INK,dx,dy,an,INK,nm)
svg+='</g>'
MK_END=len(svg)
# compass rose
cx,cy=0,0
r=17
rose='<g stroke="%s" stroke-width="1" fill="none">'%INK
rose+='<circle cx="%.1f" cy="%.1f" r="%d" opacity=".6"/><circle cx="%.1f" cy="%.1f" r="%d" opacity=".4"/>'%(cx,cy,r,cx,cy,r-4)
rose+='<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f L%.1f %.1f Z" fill="%s" fill-opacity=".85"/>'%(cx,cy-r-9,cx+4,cy,cx,cy,cx,cy-r-9,INK)
rose+='<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f Z"/><path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f Z"/><path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f Z"/>'%(cx,cy-r-9,cx-4,cy,cx,cy,cx,cy+r+9,cx+4,cy,cx,cy,cx-r-9,cy,cx,cy-4,cx,cy)
rose+='<path d="M%.1f %.1f L%.1f %.1f L%.1f %.1f Z"/><path d="M%.1f %.1f L%.1f %.1f M%.1f %.1f L%.1f %.1f M%.1f %.1f L%.1f %.1f M%.1f %.1f L%.1f %.1f" stroke-width=".8"/>'%(cx+r+9,cy,cx,cy-4,cx,cy,cx-r*.7,cy-r*.7,cx+r*.7,cy+r*.7,cx+r*.7,cy-r*.7,cx-r*.7,cy+r*.7,cx-r*.9,cy-r*.9,cx-r*.9,cy-r*.9,cx+r*.9,cy-r*.9,cx+r*.9,cy-r*.9)
rose+='</g><text class="hd" x="%.1f" y="%.1f" font-size="11" text-anchor="middle" fill="%s">N</text>'%(cx,cy-r-12,INK)
KEY='<g id="gk"><g id="cmp" transform="translate(46 %d)">'%(H-64)+rose+'</g><g id="scl" transform="translate(14 %d)" stroke="%s" stroke-width="1" fill="none"><path id="sclb" d="M0 0 h64 M0 0 v-4 M64 0 v-4"/><text id="sclt" class="hd" x="32" y="12" font-size="10" font-style="italic" text-anchor="middle" fill="%s" stroke="none">200 km</text></g></g>'%(H-16,INK,BR)
qx,qy=P(105.4,5.2)
svg+=T(qx+50,qy,'Route, Hanoi to Australia',10,BR,True,'middle',0,0,.95,False)
fl=T(*P(109.9,5.0),'flight on',8,BR,True,'middle',0,0,.9,False)
svg+=T(ax-3,ay-7,'to Australia',8.5,BR,True,'end',0,0,.95,True)
_o=svg[:i_open]; _geo=svg[i_open:GEO_END]; _mk=svg[GEO_END:MK_END]; _st=svg[MK_END:]
_stp=_js0.dumps([[n]+[round(v,1) for v in P(*G[n])] for n in route_order[:-1]+['Hanoi']])

_W={'Hue':1.2,'Hoi An':1.2,'Saigon':1.7,'Can Tho':1,'Chau Doc':.8,'Siem Reap':1.4,'Vientiane':.5,'Chiang Khong':.6,'Nong Khiaw':1.2}
_wn=route_order[:-1]+['Hanoi']
_wc=[CP[n]-4 for n in route_order[:-1]]+[11]
_D=datetime.date.fromisoformat
_d0=_D(C[0]['frm']); _span=(_D(C[11]['to'])-_d0).days
def _shr(a,b):
    f=lambda d:d.strftime('%b'); return ('%d–%d %s'%(a.day,b.day,f(a)) if a.month==b.month else '%d %s–%d %s'%(a.day,f(a),b.day,f(b)))
_sch=[None]*len(_wn)
for _ci in range(12):
    _ws=[j for j,c_ in enumerate(_wc) if c_==_ci]
    _a,_b=_D(C[_ci]['frm']),_D(C[_ci]['to']); _x=(_a-_d0).days; _tot=sum(_W.get(_wn[j],1) for j in _ws); _w0=(_b-_a).days
    for j in _ws:
        _w=_W.get(_wn[j],1)/_tot*_w0; _sch[j]=[round(_x,2),round(_x+_w,2),'%s · %d night%s'%(_shr(_a,_b),_w0,'' if _w0==1 else 's')]; _x+=_w
_schj=_js0.dumps(_sch,ensure_ascii=False).replace('"','&quot;')
_wx={}
for _j,_n in enumerate(_wn):
    if _n in _wx: continue
    _s0=int(math.floor(_sch[_j][0]+.01)); _e0=max(_s0,int(math.ceil(_sch[_j][1]-.01))-1)
    _wx[_n]=[round(G[_n][1],2),round(G[_n][0],2),(_d0+datetime.timedelta(_s0)).isoformat(),(_d0+datetime.timedelta(_e0)).isoformat()]
_wxj=_js0.dumps(_wx,ensure_ascii=False).replace('"','&quot;')
_ga='<g id="ga" data-stops=\''+_stp.replace('"','&quot;')+'\' data-sched=\''+_schj+'\' data-wx=\''+_wxj+'\' data-ep="'+C[0]['frm']+'" data-span="'+str(_span)+'" fill="'+INK+'" stroke="#ecc58f" stroke-width=".7" stroke-opacity=".8" paint-order="stroke">'+''.join('<path class="ar" data-x="%.1f" data-y="%.1f" data-a="%.1f" d="M-3.6,-3.3L4.6,0L-3.6,3.3L-1.8,0Z" transform="translate(%.1f %.1f) rotate(%.1f) scale(.5)"/>'%(x,y,a,x,y,a) for x,y,a in ARR)+'</g>'
svg=_o+'<g id="gz"><g id="gb">'+_geo+_ga+'</g></g><g id="gm">'+_mk+'</g><g id="gs">'+_st+'</g>'+KEY+'</svg>'
gm='https://www.google.com/maps/dir/'+'/'.join(U.quote_plus(n.replace('Don Det','Don Det, Laos').replace('Chau Doc','Chau Doc, Vietnam').replace('Hue','Hue, Vietnam')) for n in route_order if n not in ('Chiang Khong',))

wsv='<svg viewBox="0 0 %d %d" preserveAspectRatio="xMidYMid slice" fill="none" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" stroke="#6b5236">'%(W,H)
wsv+='<path d="%s" stroke-width="1.6" opacity=".2"/>'%cd
for bd in borders: wsv+='<path d="%s" stroke-width=".8" opacity=".12"/>'%cr(bd)
wsv+='<path d="%s" stroke-width="1.1" opacity=".16" stroke="#4f6f78"/>'%cr(mek,t=.7)
wsv+='</svg>'
REG=[('all', 'Whole', None), ('n', 'North', (104.5, 22.0, 3.6)), ('c', 'Coast', (106.3, 18.0, 3.0)), ('s', 'South', (106.4, 11.4, 3.2)), ('k', 'Cambodia', (104.4, 12.8, 3.4)), ('l', 'S Laos', (104.4, 16.2, 3.0)), ('t', 'N Laos', (100.8, 19.2, 3.0))]
mz=''
chips=''
zcss=''
mapp=("""<div class="pg" id="p3"><section class="leaf fit"><div class="in"><div class="frame">
<div class="run"><span>Southeast Asia</span><span>Map</span></div><h2 class="ch-title">The Map</h2>
<input type="checkbox" class="ly" id="mo"><input type="checkbox" class="ly" id="ly-s" checked><input type="checkbox" class="ly" id="ly-t" checked><input type="checkbox" class="ly" id="ly-r" checked>
<div class="mapbox">%s<div class="mapvp"><div class="mapin">%s</div><label for="mo" class="mbtn mopen">Open map</label><label for="mo" class="mbtn mclose">Close map</label><div class="mzoom"><button type="button" id="mzi" aria-label="Zoom in">+</button><button type="button" id="mzo" aria-label="Zoom out">&minus;</button></div><div class="mscrub" aria-label="Trip timeline"><button type="button" id="mplay" aria-label="Follow the route"><svg viewBox="0 0 24 24" width="22" height="22" fill="none"><path class="pa" d="M3 19c5-1 3-8 9-8s4 6 9 4" stroke="#34302d" stroke-width="1.4" stroke-dasharray="2.4 2.4" stroke-linecap="round"/><path class="pp" d="M8.5 4.5 16 9l-7.5 4.5z" fill="#34302d"/><path class="ps" d="M8 5h3v9H8zM13 5h3v9h-3z" fill="#34302d"/></svg></button><div class="msb"><div class="msl"><b></b><i></i></div><div class="mtr" role="slider" tabindex="0" aria-label="Trip date"><s class="mln"></s><s class="mfl"></s><span class="mtks"></span><u class="mth"></u></div><div class="mmo"></div></div></div><nav class="mlay"><label for="ly-s" class="chip l-s">Sights</label><label for="ly-t" class="chip l-t">Towns</label><label for="ly-r" class="chip l-r">Rivers</label></nav><a class="mapicon" href="%%s" aria-label="Open the route in Google Maps"><svg viewBox="0 0 64 52" fill="none" stroke="#34302d" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="M6 14L22 8L42 14L58 8V40L42 46L22 40L6 46Z" fill="#f3c88f"/><path d="M22 8V40M42 14V46" stroke-width="1"/><path d="M42 14L58 8V40L42 46Z" fill="url(#hd)" stroke="none"/><path d="M10 38Q20 26 30 32T44 20" stroke-width="1" stroke-dasharray="2 2.4"/><path d="M46 12a6 6 0 1 1 12 0c0 6-6 12-6 12s-6-6-6-12z" fill="#fbd6a6"/><circle cx="52" cy="12" r="2"/></svg></a></div>
</div></div></div>%s</section></div>
""")%(mz,svg,tabs('p3'))
MAPCSS=zcss

# ---------- assemble ----------

GUIDECSS='''
.wtd .about{font-style:italic;font-size:14.5px}
.wtd a{color:#6e2a1c;text-decoration:none}
.sh2{margin:16px 0 5px;font:400 12.5px/1.2 inherit;font-weight:400;font-variant:small-caps;letter-spacing:.16em;color:var(--soft);border-bottom:1px solid rgba(80,50,20,.28);padding-bottom:3px}
.fort .it,.eats .it{margin:0 0 7px;font-size:14.5px;line-height:1.35}
.fort .it p{margin:1px 0 0;font-style:italic;font-size:14px}
.fort .it>span:not(.mp),.eats .it>span:not(.mp){color:var(--soft);font-style:italic;font-size:13.5px}
.eats .it i{font-style:normal;font-variant:small-caps;letter-spacing:.1em;color:#8a2d1a;font-size:12.5px;margin-right:3px}
.cost{margin:4px 0 2px;font-size:13.5px;line-height:1.35}
.mp a{font-size:12px;font-variant:small-caps;letter-spacing:.08em}
a.mi{margin-left:2px}a.mi .wi{margin:0;width:15px;height:15px;stroke-width:1.3;color:#6e2a1c}
.rank{list-style:none;margin:0;padding:0}
.rank li{display:block;padding:9px 0;border-top:1px solid rgba(80,50,20,.2)}
.rank li:first-child{border-top:0}
.rank .n{font-size:22px;line-height:1;color:#8a2d1a;text-align:center;font-variant-numeric:oldstyle-nums}
.rank .hd{font-size:15px}.rank .hd span{color:var(--soft);font-style:italic;font-size:13.5px}
.rank .w{margin:2px 0 3px;font-style:italic;font-size:14.5px;line-height:1.35}
.rank .mt{font-size:13px;line-height:1.35;color:#4a3d30}
.rank .mt i{font-style:normal;font-variant:small-caps;letter-spacing:.1em;color:#8a2d1a;margin-right:4px}
.ev{font-size:12.5px;line-height:1.3;font-style:italic;color:var(--soft);margin-top:3px}.ev.th{color:#8a2d1a}
.tld[open]{background-image:none!important}.tld summary{background-image:var(--frame);background-size:100% 100%;background-repeat:no-repeat}.tld[open] summary{border-bottom:0!important}.tld .hist{padding:4px 4px 8px}
.skip{margin:10px 0 14px;font-size:12.5px;font-style:italic;color:var(--soft)}
.hist{margin:12px 0 2px}
.hist ol{list-style:none;margin:0;padding:0;position:relative}
.hist ol::before{content:"";position:absolute;left:62px;top:4px;bottom:4px;width:2px;background:#3b3734;opacity:.5;border-radius:1px;transform-origin:top}
.hist li{display:grid;grid-template-columns:46px 26px 1fr;column-gap:7px;align-items:start;padding:4px 0}
.hist .y{text-align:right;font-size:12px;line-height:26px;font-variant-numeric:oldstyle-nums;color:var(--ec);font-variant:small-caps;letter-spacing:.04em}
.hist .nd{width:26px;height:26px;box-sizing:border-box;border:1.4px solid var(--ec);border-radius:50%;background:var(--paper);display:grid;place-items:center;position:relative;z-index:1}
.hist .nd svg{width:15px;height:15px}
.hist .t>b{display:block;font-size:14px;line-height:1.2;margin-top:3px}
.hist .t>span{display:block;font-size:13px;line-height:1.35;font-style:italic}
.hist li.era{display:flex;justify-content:space-between;align-items:baseline;margin:10px 0 3px 78px;padding:0 0 2px;border-bottom:1px solid var(--ec);font-variant:small-caps;letter-spacing:.14em;font-size:12px;color:var(--ec);font-style:normal}
.hist li.era em{font-style:normal;letter-spacing:.04em;font-variant-numeric:oldstyle-nums}
[data-tab=about] .hist ol::before{animation:hspine 1.8s ease-out both}
[data-tab=about] .hist li{animation:hin .6s ease-out both;animation-delay:calc(var(--i)*80ms + 150ms)}
[data-tab=about] .hist .nd{animation:hpop .5s cubic-bezier(.2,.9,.3,1.3) both;animation-delay:calc(var(--i)*80ms + 200ms)}
@keyframes hspine{from{transform:scaleY(0)}to{transform:scaleY(1)}}
@keyframes hin{from{opacity:0;transform:translateY(7px)}to{opacity:1;transform:none}}
@keyframes hpop{from{transform:scale(.3)}to{transform:scale(1)}}
@media (prefers-reduced-motion:reduce){[data-tab] .hist *,[data-tab] .hist ol::before{animation:none!important}}
'''
FEATCSS='''
.mstrip{display:none}
#mo:checked~.mapbox .mstrip{display:block;position:fixed;left:10px;right:10px;bottom:var(--sb,0px);z-index:6;padding:9px 40px 8px 14px;background:linear-gradient(#efd2a6,#e6c08c);border:1px solid #8a6a43;border-radius:3px;box-shadow:0 -4px 16px rgba(60,35,10,.24);color:#34302d;text-align:left;text-decoration:none;transform:translateY(36px);opacity:0;pointer-events:none;transition:transform .4s cubic-bezier(.2,.85,.25,1),opacity .3s;-webkit-tap-highlight-color:transparent}
#mo:checked~.mapbox .mstrip.on{transform:none;opacity:1;pointer-events:auto}
#mo:checked~.mapbox .mstrip.bump{animation:mbump .7s .4s ease-in-out}
@keyframes mbump{0%,100%{transform:none}40%{transform:translateY(-7px)}70%{transform:translateY(-2px)}}
.mstrip b{display:inline;font:400 21px/1.2 var(--disp,serif);letter-spacing:.01em}
.mstrip i{display:inline;font:italic 13px/1.3 var(--hand,serif);color:#6b5236;margin:0 0 0 8px}
.mstrip em{display:block;font:14px/1.3 var(--hand,serif);font-style:normal;margin-top:2px}
.mstrip .wx{display:block;font:italic 12.5px/1.3 var(--hand,serif);color:#6b5236;margin-top:2px}.mstrip .wx:empty{display:none}
.wi{display:inline-block !important;width:16px;height:16px;vertical-align:-3px;margin-right:4px;fill:none;stroke:currentColor;stroke-width:1.2;stroke-linecap:round;stroke-linejoin:round}
dd .wxl{white-space:nowrap}
.mstrip .x{position:absolute;top:2px;right:2px;width:34px;height:34px;font:24px/32px Georgia,serif;text-align:center;color:#6b5236}
.mstrip::before{display:none}
.pn.sel circle:nth-of-type(2){stroke-width:2.8;fill:#8a2d1a}
#mplay .ps{display:none}#mplay.on .ps{display:block}#mplay.on .pp,#mplay.on .pa{display:none}
#trv .rg{fill:none;stroke:#8a2d1a;stroke-width:1.4;opacity:.6;animation:trvp 1.5s ease-out infinite;transform-box:fill-box;transform-origin:center}
@keyframes trvp{0%{transform:scale(.6);opacity:.8}100%{transform:scale(1.9);opacity:0}}
.rib{position:fixed;top:0;right:24px;z-index:900;min-height:96px;max-height:170px;width:38px;padding:14px 4px 26px;background:#8a2d1a;color:#f3dfb8;font:12px/1 var(--hand,serif);letter-spacing:.08em;text-transform:uppercase;writing-mode:vertical-rl;text-align:left;overflow:hidden;text-decoration:none;clip-path:polygon(0 0,100% 0,100% 100%,50% 88%,0 100%);animation:ribd .9s .5s cubic-bezier(.2,.9,.3,1.2) both}
@keyframes ribd{from{transform:translateY(-110%)}to{transform:none}}
html.dk .rib{display:none}
.inkin path,.inkin ellipse,.inkin circle,.inkin line,.inkin polyline{stroke-dasharray:1 1!important;stroke-dashoffset:1;animation:inkd 1.7s cubic-bezier(.45,.05,.35,1) var(--d,0ms) both}
@keyframes inkd{to{stroke-dashoffset:0}}
html.inkjs .plates svg path,html.inkjs .plates svg ellipse,html.inkjs .plates svg circle,html.inkjs .plates svg line,html.inkjs .plates svg polyline{stroke-dasharray:1 1;stroke-dashoffset:1}
html.inkjs .plates svg.inkdone path,html.inkjs .plates svg.inkdone ellipse,html.inkjs .plates svg.inkdone circle,html.inkjs .plates svg.inkdone line,html.inkjs .plates svg.inkdone polyline{stroke-dasharray:none;stroke-dashoffset:0}
'''
HANDCSS='''

@font-face{font-family:"Crimson Text";font-weight:400;font-style:normal;font-display:swap;src:url(FONTCRIMSON) format("woff")}
@font-face{font-family:"Crimson Text";font-weight:700;font-style:normal;font-display:swap;src:url(FONTCRIMSONB) format("woff")}
@font-face{font-family:"Crimson Text";font-weight:400;font-style:italic;font-display:swap;src:url(FONTCRIMSONI) format("woff")}
@font-face{font-family:"Crimson Text";font-weight:700;font-style:italic;font-display:swap;src:url(FONTCRIMSONBI) format("woff")}
@font-face{font-family:"TeX Gyre Chorus";font-weight:400;font-style:normal;font-display:swap;src:url(FONTCHORUS) format("woff")}
:root{--hand:"Crimson Text","Iowan Old Style",Palatino,Georgia,serif;--disp:"TeX Gyre Chorus","Apple Chancery","Iowan Old Style",Georgia,serif}
body{font:15px/1.34 var(--hand)}
.ch-title{font-family:var(--disp);font-weight:400;letter-spacing:.01em}
.ch-title{font-size:42px;line-height:1.05}.ch2 .ch-title{font-size:46px;line-height:1.02;margin:4px 0 0}
.ch-title::after{content:"";display:block;width:150px;height:13px;margin:4px auto 3px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 180 14'%3E%3Cg fill='%233b3734' stroke='none'%3E%3Cpath d='M10 7Q50 3 80 7Q50 11 10 7Z'/%3E%3Cpath d='M170 7Q130 3 100 7Q130 11 170 7Z'/%3E%3Ccircle cx='4' cy='7' r='1.3'/%3E%3Ccircle cx='176' cy='7' r='1.3'/%3E%3Ccircle cx='90' cy='7' r='1.2'/%3E%3C/g%3E%3Cg fill='none' stroke='%233b3734' stroke-width='.9'%3E%3Cpath d='M90 1.5L96 7L90 12.5L84 7Z'/%3E%3Cpath d='M84 7Q80 2 74 4M96 7Q100 2 106 4' stroke-width='.7'/%3E%3C/g%3E%3C/svg%3E") center/contain no-repeat}
.ch2 .ch-sub{font-size:13.5px;margin:0}
.about{font-size:14.5px!important;line-height:1.4}
.kv dt{font-size:12px!important}.kv dd{font-size:14.5px!important}.kv .it span{font-size:13.5px!important}
.lore p{font-size:14px!important;line-height:1.45}
.ch2 .join p{font-size:13.5px!important}.ch2 .join h3{font-family:var(--disp);font-weight:400;font-size:19px!important}
.ch2 .after summary{font-size:13.5px}.after .plan{font-size:15px}
.ch2 .kv a,.ch2 .about a,.ch2 .after a,.ch2 .join a,.hop a{color:#6e2a1c}
.ch2 .kv .it>a:first-child,.ch2 .kv .it b{font-weight:700}
.hw{display:inline-block;transform-origin:50% 85%}.ch2 .about,.ch2 .kv dd,.ch2 .lore p,.ch2 .join p,.ch2 .plan{font-style:italic}.ch2 .kv dd{font-size:15px!important}.ch2 .about{font-size:15px!important}.ch2 .lore p{font-size:14.5px!important}.ch2 .kv .it span{font-size:14px!important}.ch2 a{text-shadow:none}.ch2 .about,.ch2 .kv,.ch2 .lore,.ch2 .join{color:#352a21;text-shadow:0 0 .5px rgba(70,40,20,.4)}
.pl1 figcaption{font-size:11px!important}
.ch2 .ch-title{font-size:27px;margin:8px 0 0}.ch2 .ch-sub{font-size:12px;margin:2px 0 0;color:var(--soft);font-style:italic}
.plates{display:flex;gap:8px;margin:10px 0 6px}.pl1{flex:1;margin:0;text-align:center;min-width:0}.pl1 svg,.pl1 img{display:block;height:104px;width:auto;max-width:100%;margin:0 auto;opacity:.92}.pl1 img{object-fit:contain}
.pl1 figcaption{font:italic 10px/1.2 var(--hand);color:var(--soft);margin-top:3px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.after .plan.lore{padding:10px 14px 12px}.lore p{margin:0;font-size:13px;line-height:1.45}.about{margin:6px 0 8px;font-size:13.5px;line-height:1.4}
.kv{display:grid;grid-template-columns:62px 1fr;gap:0;margin:0;border-top:1px solid var(--soft)}
.kv dt{font-variant:small-caps;letter-spacing:.14em;font-size:11px;color:var(--soft);padding:7px 0 0;border-bottom:1px solid rgba(80,50,20,.18)}
.kv dd{margin:0;padding:6px 0 6px;border-bottom:1px solid rgba(80,50,20,.18);font-size:13.5px;line-height:1.35}
.kv .it{margin:0 0 4px}.kv .it:last-child{margin:0}.kv .it span{color:var(--soft);font-size:12.5px}
.ch2 .join{margin:10px 0 0;padding:8px 10px}.ch2 .join h3{font-size:16px;margin:1px 0 3px}.ch2 .join p{font-size:12.5px;margin:0 0 4px}.ch2 .join .tag{font-size:11px}
.ch2 .after summary{font-size:12.5px}
.hd{font-family:var(--hand)}

#pg1 .leaf{--cloth:url("CLOTHDATA");--mottle:url("MOTTLEDATA");background-color:#3f6a47!important;background-image:var(--cloth),var(--mottle),radial-gradient(ellipse at 50% 38%,rgba(130,200,125,.17),transparent 62%),radial-gradient(ellipse at 50% 45%,transparent 50%,rgba(0,20,8,.34)),linear-gradient(90deg,rgba(0,20,8,.30),transparent 6%,transparent 94%,rgba(0,20,8,.30)),linear-gradient(90deg,rgba(205,225,170,.11),transparent 1.6%,transparent 98.4%,rgba(205,225,170,.11))!important;background-size:128px 128px,360px 360px,auto,auto,auto,auto!important}
#pg1 a.frame.title::after{content:"";position:absolute;inset:0;z-index:3;pointer-events:none;background:var(--cloth);background-size:128px 128px;opacity:.7}
#pg1 a.frame.title{background:none!important;color:#d8b862;justify-content:space-around;box-shadow:inset 0 0 0 2px rgba(0,25,10,.38),inset 0 0 0 3px rgba(255,255,255,.07),inset 0 0 0 15px transparent,inset 0 0 0 17px rgba(0,25,10,.30),inset 0 0 0 18px rgba(255,255,255,.06)}
#pg1 .title h1,#pg1 .title .small,#pg1 .title .sub{color:#d8b862;text-shadow:0 1px 0 rgba(0,20,8,.6),0 0 1px rgba(255,228,140,.35);font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif}
#pg1 .title h1{font-weight:600;letter-spacing:.1em;font-size:min(40px,7dvh)}
#pg1 .title .small{letter-spacing:.3em;font-size:12.5px;margin-top:34px}
#pg1 .title .foot{letter-spacing:.14em;font-size:12px}
#pg1 .title .sub{font-size:min(19px,2.7dvh)}
#pg1 .title .rule{background:linear-gradient(90deg,transparent,#c9a24d 20%,#c9a24d 80%,transparent)!important;height:1px!important;width:50%;opacity:.85}
#pg1 .title svg.seal{max-height:34dvh;max-width:78%;width:auto;margin:0 auto;filter:none;drop-shadow:none}
.title{position:relative}.title>*{position:relative;z-index:1}.title>.wash{position:absolute;inset:0;z-index:0;pointer-events:none}.fit .title .wash svg{max-height:none;width:100%;height:100%;margin:0}
'''

import prose; prose.apply(GD,C)
import today as TDY; TDY.attach(GD)
chs=''.join(chapter(i,c) for i,c in enumerate(C))
z=''.join('#p%d{z-index:%d}'%(n,60-n) for n in range(1,41))
extra_css='''
.sec{margin:14px 0 0}.sh{font-variant:small-caps;letter-spacing:.16em;font-size:13px;color:var(--soft);margin-bottom:2px}.sights{list-style:none;margin:0;padding:0}.sights li{padding:7px 0;background:var(--hl) no-repeat top left/100% 4px;font-size:16.5px}.sights li:first-child{background:none}.after{margin-top:12px}.after summary{font-size:13px;padding:7px 12px}.after .plan{font-size:15px}.after .plan li{margin:4px 0}
.rn{font-weight:400;font-variant:small-caps;letter-spacing:.06em;font-size:12px;color:var(--c)}

.pl{margin:10px 0 2px}.pl b{font-variant:small-caps;letter-spacing:.12em;font-size:13px;color:var(--soft)}
.pe{margin:0}.plan li{margin:3px 0}.hop{padding:9px 0;border-top:1px solid rgba(80,50,20,.28)}.hop:first-child{border-top:0;padding-top:2px}.hop .ht{display:flex;justify-content:space-between;align-items:baseline;gap:8px;font-size:14.5px}.hop .ht i{font-weight:400;color:var(--soft);font-size:13px}.hop .ht span{font-size:11.5px;color:var(--soft);margin-left:auto;white-space:nowrap}.hop .hm{font-size:13.5px;margin-top:2px}.hop .hn{font-size:12.5px;color:var(--soft);margin:3px 0 0;line-height:1.35}
.bd div{margin:0 0 3px}.bd>div{margin-bottom:5px}
'''+(r'''.mapsvg{display:block;width:100%;height:100%}
.mapbox{flex:1;min-height:0;display:flex;flex-direction:column}
.mapctl{display:grid;grid-template-columns:repeat(4,1fr);gap:3px;padding:2px 0}.mapctl .chip{text-align:center}
#mz-all:checked~.mapctl label[for="mz-all"]{background:var(--paper2);font-weight:700}
.chip{font:12px/1 var(--hand);padding:5px 5px;border:1px solid var(--c);border-radius:3px;color:#34302d;text-decoration:none;background:transparent;-webkit-tap-highlight-color:transparent}
.mlay{position:absolute;top:2px;left:0;display:none;flex-direction:column;gap:3px;z-index:2}.mlay .chip{font-size:11.5px;padding:4px 6px;background:rgba(236,200,150,.85)}
.ly{position:absolute;opacity:0;pointer-events:none;width:1px;height:1px}
#ly-s:checked~.mapbox .l-s,#ly-t:checked~.mapbox .l-t,#ly-r:checked~.mapbox .l-r{background:var(--paper2);font-weight:700}
#ly-s:not(:checked)~.mapbox .L-sight,#ly-t:not(:checked)~.mapbox .L-town,#ly-r:not(:checked)~.mapbox .L-riv{display:none}
.zt{display:none}
.mapvp{position:relative;flex:1;min-height:0;overflow:hidden}
.mapin{position:absolute;inset:0}
.mapin{-webkit-mask-image:linear-gradient(to right,transparent 0,#000 6%,#000 94%,transparent 100%),linear-gradient(to bottom,transparent 0,#000 6%,#000 94%,transparent 100%);-webkit-mask-composite:source-in;mask-image:linear-gradient(to right,transparent 0,#000 6%,#000 94%,transparent 100%),linear-gradient(to bottom,transparent 0,#000 6%,#000 94%,transparent 100%);mask-composite:intersect}
#mo:checked~.mapbox .mapin{-webkit-mask-image:none;mask-image:none}
#mo:checked~.mapbox .mapsvg{touch-action:none}
.mbtn.mopen{left:auto;right:8px;transform:none;bottom:8px}
#mo:checked~.mapbox .mclose{left:auto;right:12px;transform:none}
.mzoom{display:none}#mo:checked~.mapbox .mzoom{display:flex;flex-direction:column;gap:6px;position:fixed;right:12px;bottom:calc(max(18px,env(safe-area-inset-bottom)) + 52px);z-index:3}
.mzoom button{width:38px;height:38px;font:20px/1 Georgia,serif;border:1px solid var(--c);border-radius:3px;background:rgba(236,200,150,.92);color:#34302d;padding:0}
.mbtn{position:absolute;left:50%;transform:translateX(-50%);bottom:8px;z-index:3;font:14px/1 var(--hand);padding:9px 16px;border:1px solid var(--c);border-radius:3px;background:rgba(236,200,150,.92);color:#34302d;-webkit-tap-highlight-color:transparent}
.mclose{display:none}
#mo:checked~.mapbox .mopen{display:none}
#mo:checked~.mapbox .mclose{display:block;position:fixed;bottom:max(18px,env(safe-area-inset-bottom))}
#mo:checked~.mapbox .mlay{display:flex}
#mo:checked~.mapbox .mapvp{position:fixed;inset:0;z-index:600;display:block;background:var(--paper);touch-action:none}
#mo:checked~.mapbox .mlay{position:fixed;top:max(12px,env(safe-area-inset-top));bottom:auto;left:10px;flex-direction:column;gap:3px}
#mo:checked~.mapbox .mapicon{position:fixed;top:max(12px,env(safe-area-inset-top));right:10px}
body.mo .dock{display:none}
#gz path,#gz ellipse,#gz polygon,#gz circle{vector-effect:non-scaling-stroke}#gk path,#gk circle{vector-effect:non-scaling-stroke}
.mapsvg text,.mapsvg text.hd{font-family:'Crimson Text',Georgia,serif}
.L-sight{display:none}
.mapvp[data-z="3"] .L-sight{display:block}.L-road{display:none}.mapvp[data-z="2"] .L-road,.mapvp[data-z="3"] .L-road{display:block}
.mapvp text.cn,.mapvp text.sn{opacity:var(--cn,1)}.mapsvg text.cn{font-weight:700}
.mapicon{position:absolute;top:2px;right:2px;display:block;width:34px;z-index:2}.mapicon svg{width:100%;height:auto}
'''.replace('WW',str(W)).replace('HH',str(H)))+MAPCSS+'''
.pg:target .in{transform-origin:left center;animation:tin .8s cubic-bezier(.3,.1,.25,1) backwards}@keyframes tin{from{transform:perspective(1600px) rotateY(-86deg);filter:brightness(.72)}to{transform:none;filter:none}}
'''
anim_old=re.search(r'  #p1\{z-index:9\}.*?\.pg\{view-timeline:--pg inline\}',css,re.S).group(0)
css=css.replace('scroll-behavior:smooth;','overscroll-behavior-x:contain;')
css2=css.replace(anim_old,'  '+z+'.pg{view-timeline:--pg inline}')

css2=css2.replace('  @keyframes dockin','  @keyframes actlong{0%{background-color:var(--paper)}4%,96%{background-color:var(--paper2);color:#000}100%{background-color:var(--paper)}}\n  @keyframes dockin')
import base64
def _dataurl(k): return 'data:image/webp;base64,'+base64.b64encode(open(IMG+'/%s.webp'%k,'rb').read()).decode()
def b64(k): return SKM.bake(IMG+'/%s.webp'%k,q=78) if k=='fly' else 'data:image/webp;base64,'+base64.b64encode(open(IMG+'/%s.webp'%k,'rb').read()).decode()
extra_css+='.sk svg{overflow:visible}'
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
js=''
import re as _rs, datetime as _dtm
def _shift(t):   # the Today page takes p4, so the chapters move on by one; the tab bars keep their own links
    bump=lambda m:'%s="%s%d"'%(m.group(1),m.group(2),int(m.group(3))+(int(m.group(3))>=4))
    out=[]
    for k,x in enumerate(_rs.split(r'(<nav class="turn tabs">.*?</nav>)',t,flags=_rs.S)):
        out.append(x.replace(' class="tdy"','') if k%2 else _rs.sub(r'(href)="(#p)(\d+)"',bump,_rs.sub(r'(id)="(p)(\d+)"',bump,x)))
    return ''.join(out)
route,mapp,chs=[_shift(x) for x in (route,mapp,chs)]
_baked=os.environ.get('SEA_TODAY') or _dtm.datetime.now(_dtm.timezone(_dtm.timedelta(hours=7))).date().isoformat()
todaypg,TDJ=TDY.build(C,GD,L,auto,M,hop,lambda ci:PN(ci)+1,_baked,lambda ci:'<div class="plates">'+''.join(plate(ci,j) for j in range(3))+'</div>')
mapp=mapp+todaypg
html='''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><script>document.documentElement.className+=' inkjs'</script>
<title>Southeast Asia Travel Plan</title>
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
_cp=_re.findall(r'<div class="pg" id="(p\d+)" data-from="([^"]+)" data-to="([^"]+)">',html)
_tl,_tp='Today',None
for pid,fr,to in _cp:
    if fr<=TODAY<to:
        _tp=pid
        m=_re.search(r'<div class="pg" id="%s" data-from'%pid,html)
        a=html.find('<div class="plates">',m.start())
        html=html[:a]+'<div class="plates yh"><b class="yah">You are here</b>'+html[a+len('<div class="plates">'):]
        html=_re.sub(r'(<li class="[^"]*?)("[^>]*>(?:(?!</li>).)*?href="#%s")'%pid,r'\1 on\2',html,count=1,flags=_re.S)
        print('baked today',TODAY,'->',pid)
        break
else:
    if _cp:
        if TODAY<_cp[0][1]: _tl,_tp='Start',_cp[0][0]
        else: _tl,_tp='End',_cp[-1][0]
        print('before/after trip',TODAY,'->',_tl,_tp)

# Optional aged-paper variant (test page): AGE=1 python3 build_sea.py, writes to AGE_OUT
if os.environ.get('AGE'):
    html=html.replace('--paper:#fbd6a6; --paper2:#f3c88f;','--paper:#e9cba7; --paper2:#dcbb94;').replace('--edge:rgba(150,80,20,.20)','--edge:rgba(110,66,28,.15)')
    noise='url("'+_dataurl('grain')+'")'
    old="background-image:radial-gradient(ellipse at 50% 45%,transparent 62%,rgba(150,80,20,.16)),linear-gradient(90deg,var(--edge),transparent 5%,transparent 95%,var(--edge))}"
    new=("background-image:"+noise+",radial-gradient(ellipse at 50% 42%,rgba(255,236,190,.22),transparent 60%),radial-gradient(ellipse at 50% 45%,transparent 50%,rgba(105,60,22,.20)),linear-gradient(90deg,var(--edge),transparent 7%,transparent 93%,var(--edge));background-size:192px 192px,auto,auto,auto}")
    assert old in html
    html=html.replace(old,new)
    OUT=os.environ['AGE']
os.makedirs(OUT,exist_ok=True)
html=html.replace('IMGFLY',b64('fly'))
GUIDECSS+=':root{--frameT:url("%s")}.frame.tall{background-image:var(--frameT)}.hist .nd{width:28px;height:28px}.hist .nd svg{width:18px;height:18px}.hist li{grid-template-columns:46px 28px 1fr}.hist ol::before{left:63px}.hist .y{line-height:28px}'%GD.flat_frame(open(SRC).read())

GUIDECSS+=""".ct{display:none}
html.tb .ch-head{display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;column-gap:8px;margin-top:2px}
html.tb .ch-head .ch-title{margin:0;grid-column:2;grid-row:1}html.tb .ch-head .ct:first-child{grid-column:1;grid-row:1}html.tb .ch-head .ct:last-child{grid-column:3;grid-row:1}
html.tb .ct{display:block;font:600 15px/1 var(--hand,serif);font-variant:small-caps;letter-spacing:.12em;color:#34302d;padding:9px 12px 8px;border:1px solid var(--c);border-radius:3px;background:rgba(236,200,150,.75);box-shadow:0 1px 3px rgba(60,35,10,.28);-webkit-tap-highlight-color:transparent;position:relative;z-index:2}
html.tb [data-tab=plan] .ct:first-child,html.tb [data-tab=about] .ct:last-child{border-color:#4a3a2c;background:#4a3a2c;color:#f3deb9;box-shadow:0 2px 5px rgba(60,35,10,.4)}
html.tb [data-tab=plan] .ct:last-child,html.tb [data-tab=about] .ct:first-child{animation:ctp 2.3s ease-in-out infinite}
@keyframes ctp{0%,100%{transform:scale(1);box-shadow:0 0 0 0 rgba(110,42,28,.4)}50%{transform:scale(1.06);box-shadow:0 0 0 7px rgba(110,42,28,0)}}
@media (prefers-reduced-motion:reduce){html.tb .ct{animation:none!important}}
html.tb [data-tab=plan] .tp-about,html.tb [data-tab=about] .tp-plan{display:none}
.tp-about .about{margin-top:12px}
"""
GUIDECSS+=""".mscrub{display:none}
#mo:checked~.mapbox.sc .mscrub{display:grid;grid-template-columns:38px 1fr;gap:10px;align-items:center;position:fixed;left:10px;right:10px;bottom:calc(max(18px,env(safe-area-inset-bottom)) + 43px);z-index:7;padding:8px 14px 6px 8px;background:rgba(236,200,150,.95);border:1px solid var(--c);border-radius:3px;touch-action:none;box-shadow:0 2px 8px rgba(60,35,10,.18)}
#mo:checked~.mapbox.sc .mzoom{bottom:calc(var(--pb,calc(max(18px,env(safe-area-inset-bottom)) + 43px)) + 84px);transition:bottom .4s cubic-bezier(.2,.85,.25,1)}
.mscrub button{width:38px;height:38px;padding:0;display:flex;align-items:center;justify-content:center;border:1px solid var(--c);border-radius:3px;background:rgba(246,214,170,.9);-webkit-tap-highlight-color:transparent}
.msb{min-width:0}.msl{display:flex;align-items:baseline;gap:8px;height:21px;white-space:nowrap;overflow:hidden}
.msl b{font:400 17px/21px var(--disp,serif);color:#34302d;flex:none}.msl i{font:italic 13px/21px var(--hand,serif);color:#6b5236;overflow:hidden;text-overflow:ellipsis;min-width:0}
.mtr{position:relative;height:26px;margin:0 8px;touch-action:none;cursor:pointer;outline:0;-webkit-tap-highlight-color:transparent;user-select:none;-webkit-user-select:none}
.mtr::before{content:"";position:absolute;left:-12px;right:-12px;top:-8px;bottom:-8px}
.mln{position:absolute;left:0;right:0;top:12px;height:0;border-top:1.5px solid #8a7355}
.mfl{position:absolute;left:0;top:12px;width:0;height:0;border-top:3px solid rgba(138,45,26,.7);margin-top:-1px;border-radius:2px}
.mtks i{position:absolute;top:8px;width:9px;height:9px;margin-left:-4.5px;border-radius:50%;background:#ecc58f;border:1.4px solid #4a3d2e;box-sizing:border-box}
.mtks i.p{background:#8a2d1a;border-color:#8a2d1a}
.mth{position:absolute;left:0;top:3px;width:20px;height:20px;margin-left:-10px;border-radius:50%;background:#8a2d1a;border:2.5px solid #f6dfb8;box-shadow:0 1px 5px rgba(40,20,5,.55);box-sizing:border-box;pointer-events:none}
.mtr:focus-visible .mth{outline:2px solid #34302d;outline-offset:2px}
.mmo{position:relative;height:13px;margin:0 8px;font:italic 11px/13px var(--hand,serif);color:#6b5236}
.mmo span{position:absolute;padding-left:3px;border-left:1px solid #8a7355;line-height:11px;top:0}
"""
html=html.replace('</style></head>',HANDCSS+FEATCSS+GUIDECSS+TDY.CSS+'</style></head>',1)

# ---------- page turn (CSS only, sibling selectors) ----------
import re as _r2
html=_r2.sub(r'<div class="pg" id="p(\d+)"',r'<div class="pg" id="pg\1"',html)
_n=html.count('<div class="pg" id="pg')
html=html.replace('<main class="book">','<main class="book">'+''.join('<i class="tg" id="p%d"></i>'%i for i in range(1,_n+1)),1)
EASE='cubic-bezier(.42,0,.2,1)'
FL='.tg{display:none}\nbody.drag,body.drag *{-webkit-user-select:none;user-select:none}\n'
FL+='.book{display:block;position:fixed;inset:0;height:100dvh;overflow:hidden;scroll-snap-type:none;overscroll-behavior:none}\n'
FL+='.book .pg{position:absolute;inset:0;width:100%;height:100dvh;flex:none;scroll-snap-align:none;visibility:hidden;transform:perspective(1500px) rotateY(0deg);transform-origin:left center;transition:transform .75s '+EASE+',visibility 0s .75s}\n'
FL+='.book .pg::before,.book .pg::after{content:"";position:absolute;inset:0;pointer-events:none;z-index:500}\n'
FL+='.book .pg::before{background:rgba(40,22,6,.34);opacity:var(--cs,1);transition:opacity .75s '+EASE+'}\n'
FL+='.book .pg::after{background:linear-gradient(90deg,rgba(40,22,6,.55),rgba(40,22,6,.12) 65%,rgba(40,22,6,.3));opacity:var(--sh,0);transition:opacity .75s '+EASE+'}\n'
FL+='body.drag .pg::before,body.drag .pg::after{transition:none}\n'
for i in range(1,_n+1): FL+='.book #pg%d{z-index:%d}\n'%(i,200-i)
FL+='.book #pg1,'+','.join('#p%d:target~#pg%d'%(i,i) for i in range(1,_n+1))+'{visibility:visible;--cs:0;transition:transform .75s '+EASE+',visibility 0s 0s}\n'
for N in range(2,_n+1): FL+=','.join('#p%d:target~#pg%d'%(N,k) for k in range(1,N))+'{transform:perspective(1500px) rotateY(-92deg);--sh:1;--cs:1;visibility:hidden;transition:transform .75s '+EASE+',visibility 0s .75s}\n'
FL+='.leaf{animation:none!important}.pg:target .in{animation:none!important}.mg{animation:none!important}.leaf .turn{display:none!important}\n'
FL+='.dock{display:block;position:fixed;left:0;right:0;bottom:0;width:auto;flex:none;z-index:400;pointer-events:none;opacity:0;visibility:hidden;transition:opacity .35s}\n'
FL+='.tabs2{position:static;width:auto;opacity:1!important;animation:none!important;padding:8px 54px 12px;pointer-events:none}.tabs2 a{pointer-events:auto}.tabs2 a{animation:none!important}\n'
FL+=','.join('#p%d:target~.dock'%i for i in range(2,_n+1))+'{opacity:1;visibility:visible}\n'
FL+='#p2:target~.dock .t1,#p3:target~.dock .t2,#p4:target~.dock .t3{background-color:var(--paper2);font-weight:700}\n'
FL+='html.fm,html.fm body{height:100%;margin:0;overflow:hidden;overscroll-behavior:none;touch-action:none;background:#241a12}html.fm .book{display:block;position:fixed;inset:0;height:auto;overflow:hidden;scroll-snap-type:none}#flip{position:fixed;inset:0}html.fm .pg{flex:none;scroll-snap-align:none}html.fm .page{background:#e9d3ac;overflow:hidden}html.fm .page .leaf{height:100%!important;width:100%!important;transform:none!important;animation:none!important;filter:none!important;position:relative;overflow-y:hidden;overflow-x:hidden;touch-action:none;overscroll-behavior:none}html.fm .dog{display:none}html.fm .dock{opacity:0;visibility:hidden}html.fm.dk .dock{opacity:1;visibility:visible}html.fm .tabs2 a.on{background-color:var(--paper2);font-weight:700}\n'
FL+='.dog{position:absolute;bottom:0;width:64px;height:64px;z-index:350;display:block}\n'
FL+='.dogr{right:0;clip-path:polygon(100% 0,100% 100%,0 100%);background:linear-gradient(315deg,var(--paper2) 0 38%,rgba(70,40,12,.34) 52%,transparent 53%)}\n'
FL+='.dogl{left:0;clip-path:polygon(0 0,0 100%,100% 100%);background:linear-gradient(45deg,var(--paper2) 0 38%,rgba(70,40,12,.34) 52%,transparent 53%)}\n'
html=html.replace('</style></head>',FL+'</style></head>',1)
def _dog(mo):
    i=int(mo.group(1)); s=''
    if i>1: s+='<a class="dog dogl" href="#p%d" aria-label="Previous page"></a>'%(i-1)
    if i<_n and i>1: s+='<a class="dog dogr" href="#p%d" aria-label="Next page"></a>'%(i+1)
    return mo.group(0)[:-len('<section')]+s+'<section'
html=_r2.sub(r'<div class="pg" id="pg(\d+)"[^>]*><section',_dog,html)

_D=os.path.dirname(os.path.abspath(__file__))
html=html.replace('</body>','<script>window.TD='+TDJ+'</script><script src="https://cdn.jsdelivr.net/npm/page-flip@2.0.7/dist/js/page-flip.browser.js"></script><script>'+open(os.path.join(_D,'d3z.js')).read()+'</script><script>'+open(os.path.join(_D,'book.js')).read()+'</script></body>',1)
html=html.replace('MOTTLEDATA',_dataurl('mottle'))
html=html.replace('LOTUSGOLD',_dataurl('lotus_gold'))
html=html.replace('CLOTHDATA','data:image/webp;base64,'+base64.b64encode(open(IMG+'/cloth.webp','rb').read()).decode())

# move heavy inline assets into separate cached files (content-hashed names, so unchanged files are never re-downloaded)
import hashlib
_ad=os.path.join(OUT,'assets'); os.makedirs(_ad,exist_ok=True)
for _f in os.listdir(_ad): os.remove(os.path.join(_ad,_f))
def _ext(data,ext):
    n=hashlib.md5(data).hexdigest()[:10]+'.'+ext
    open(os.path.join(_ad,n),'wb').write(data); return 'assets/'+n
html=re.sub(r'data:image/webp;base64,([A-Za-z0-9+/=]+)',lambda m:_ext(base64.b64decode(m.group(1)),'webp'),html)
_d3=open(os.path.join(_D,'d3z.js'),'rb').read()
for _k in ('CRIMSONBI','CRIMSONB','CRIMSONI','CRIMSON','CHORUS'):
    html=html.replace('FONT'+_k,_ext(open(os.path.join(_D,'fonts',_k.lower()+'.woff'),'rb').read(),'woff'))
html=html.replace('<script>'+_d3.decode()+'</script>','<script src="%s"></script>'%_ext(_d3,'js'),1)
# ---------- offline: manifest, icon, service worker ----------
html=html.replace('<meta name="viewport" content="width=device-width, initial-scale=1">','<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover"><link rel="manifest" href="/SEA/manifest.webmanifest"><link rel="apple-touch-icon" href="/SEA/icon.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="SE Asia"><meta name="apple-mobile-web-app-status-bar-style" content="black-translucent"><meta name="theme-color" content="#241a12">',1)
html=html.replace('</body>',"<script>if('serviceWorker' in navigator)addEventListener('load',function(){navigator.serviceWorker.register('/SEA/sw.js',{scope:'/SEA/'}).catch(function(){})})</script></body>",1)
open(OUT+'/index.html','w').write(html)
import json as _js
from PIL import Image as _Im
_lg=_Im.open(IMG+'/lotus_gold.webp').convert('RGBA')
_ic=_Im.new('RGBA',(512,512),(36,26,18,255))
_w=int(512*.66); _h=int(_w*_lg.size[1]/_lg.size[0]); _l=_lg.resize((_w,_h),_Im.LANCZOS)
_ic.alpha_composite(_l,((512-_w)//2,(512-_h)//2))
_ic.convert('RGB').save(OUT+'/icon-512.png'); _ic.convert('RGB').resize((192,192),_Im.LANCZOS).save(OUT+'/icon-192.png'); _ic.convert('RGB').resize((180,180),_Im.LANCZOS).save(OUT+'/icon.png')
open(OUT+'/manifest.webmanifest','w').write(_js.dumps({'name':'Southeast Asia Travel Plan','short_name':'SE Asia','start_url':'/SEA/','scope':'/SEA/','display':'standalone','background_color':'#241a12','theme_color':'#241a12','icons':[{'src':'/SEA/icon-192.png','sizes':'192x192','type':'image/png'},{'src':'/SEA/icon-512.png','sizes':'512x512','type':'image/png'}]}))
_files=sorted('/SEA/assets/'+f for f in os.listdir(_ad))+['/SEA/icon.png','/SEA/manifest.webmanifest']
_ver=hashlib.md5((html+''.join(_files)).encode()).hexdigest()[:10]
SW="""const V='sea-%s';
const LOCAL=%s;
const CDN=['https://cdn.jsdelivr.net/npm/page-flip@2.0.7/dist/js/page-flip.browser.js'];
self.addEventListener('install',e=>{e.waitUntil((async()=>{const c=await caches.open(V);
  await Promise.allSettled(['/SEA/'].concat(LOCAL).map(u=>c.add(new Request(u,{cache:'reload'}))));
  await Promise.allSettled(CDN.map(u=>fetch(new Request(u,{mode:'no-cors'})).then(r=>c.put(u,r))));
  self.skipWaiting()})())});
self.addEventListener('activate',e=>{e.waitUntil((async()=>{for(const k of await caches.keys())if(k!==V&&k.indexOf('sea-')===0)await caches.delete(k);await self.clients.claim()})())});
function key(u){const x=new URL(u);return x.origin+x.pathname}
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET')return;const u=new URL(r.url);
  const ok=u.origin===location.origin?u.pathname.indexOf('/SEA/')===0:u.href.indexOf('cdn.jsdelivr.net')>-1;if(!ok)return;
  if(r.mode==='navigate'){e.respondWith((async()=>{const c=await caches.open(V);
    try{const net=await Promise.race([fetch(r),new Promise((_,j)=>setTimeout(j,4000))]);if(net&&net.ok)c.put(key(r.url),net.clone());return net}
    catch(_){return (await c.match(key(r.url)))||(await c.match('/SEA/'))||Response.error()}})());return}
  e.respondWith((async()=>{const c=await caches.open(V);const hit=await c.match(r,{ignoreSearch:true});if(hit)return hit;
    try{const net=await fetch(r);if(net&&(net.ok||net.type==='opaque'))c.put(r,net.clone());return net}catch(_){return Response.error()}})())});
"""%(_ver,_js.dumps(_files))
open(OUT+'/sw.js','w').write(SW)
print('index.html',len(html))
