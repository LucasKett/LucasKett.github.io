# -*- coding: utf-8 -*-
"""Rewritten prose for the Southeast Asia journal.

House style (after Colin Thubron): concrete nouns, exact verbs, one telling detail to a sentence,
history carried in a clause, dry rather than gushing. No praise adjectives, no guidebook stock phrases,
no talk of sources. Every number, name and date is the one already on the page.

apply(GD, C) overwrites text in guide.py's tables and in the chapter dicts, so the data files stay as they were.
Items: {name: (bracket, why, how)}; None keeps the old field. Timeline: {title: text}.
"""

CH = {
0: dict(
 sub='a lake city, and a thousand-year-old quarter of trades',
 you='Hanoi, home to about eight million people, is arranged around a lake; in the Old Quarter each street was once named for the trade sold in it.',
 story='Thăng Long, the Ascending Dragon, became a capital in 1010 and has seldom been without the burden since. At its centre lies Hoàn Kiếm Lake, where, by legend, a golden turtle rose to reclaim the sword with which Lê Lợi drove out the Ming in 1428. Round it the Old Quarter keeps its medieval guild plan, a lane for silver, a lane for silk, a lane for tin, now given over to motorbikes, pavement kitchens and knee-high stools. Egg coffee dates from the 1940s, when milk ran short. The city is loud and cheap, and at dusk unexpectedly beautiful.',
 intro='Hanoi is the one place on this leg passed through twice; this is the first visit, 21 to 27 December. The Old Quarter alone fills a day or two.',
 items={
  'Old Quarter and Hoan Kiem Lake': ('trade streets around the lake',
     'Hundreds of interlocking alleys, one trade to a street, with the lake as the still centre. It rewards walking without a plan.',
     'The lake is best circled early, before the scooters.'),
  'Temple of Literature': (None,
     'Courtyards and gardens raised to honour Confucius, in what is often called the country’s first university. It is the calmest large space in the centre.', None),
  'Hoa Lo Prison': (None,
     'The French built it to hold Vietnamese revolutionaries; it later held American prisoners of war. Hoa Lo means “stove”.',
     'It is the one place that tells both the French and the American war from the Vietnamese side.'),
  'Vietnam Museum of Ethnology': (None,
     'Indoor rooms on everyday life and, in the garden, full-size stilt houses and a longhouse. If Hanoi gets one museum, it is this one.',
     'It prepares the ground for the north: the peoples met around Sapa and Ha Giang are here. It lies outside the centre, so a Grab is easiest.'),
  'Ho Chi Minh complex': (None,
     'The embalmed leader lies in a marble mausoleum modelled on Lenin’s. In the same gardens stand the stilt house, the presidential palace grounds and the One Pillar Pagoda.', None),
  'Long Bien Bridge': (None,
     'A long rusting span, still carrying trains, with the Red River and its sandbanks below. Dawn and dusk suit it.', None),
  'Water puppets': (None,
     'Puppets act out, on a pool, the story of the sword and the golden tortoise of Hoan Kiem Lake. It is the most touristy item here, and so comes last.', None),
 },
 tl={
  'Co Loa': 'A citadel is raised on the site of the future Hanoi.',
  'Much bigger': 'Ha Tay, Me Linh and part of Hoa Binh are merged into the city.',
 }),

1: dict(
 sub='limestone towers above flooded rice, and caves reached by rowing boat',
 you='Ninh Binh (around 160,000 people) was Vietnam’s capital for a few decades around the year 1000; to the south the land is drowned karst, all rice paddy and rock spire.',
 story='Hoa Lư was the capital of Vietnam from 968 to 1010, before the court moved north to what is now Hanoi. Round it the plain is flooded paddy, and limestone towers rise straight out of the water; some are hollowed into caves that the boats slip through, the rowers often steering with their feet. Trang An and Tam Cốc are the finest stretches. The stairway at Hang Múa, about 500 steps, ends above the whole river maze. Kong: Skull Island (2017) was filmed here. After the capital it is green and quiet.',
 intro='Two nights cover it. Trang An and the viewpoint justify the stop; the rest is a bonus.',
 items={
  'Trang An boat ride': (None,
     'A local rows you in a small boat through low caves beneath the karst. Of the two boat rides it is the calmer and better organised, which is why it comes before Tam Coc.',
     'About £7–9; setting off around 07:00 brings the quiet. Three routes to choose from.'),
  'Hang Mua viewpoint': ('about 500 steps up, over the whole valley',
     'The province’s great view: the river winding through paddies below, with peaks on every side. The steps are steep, uneven and unshaded.',
     'About £3, open 06:00–19:00. Best at opening: by 16:00 it can be crowded enough to feel unsafe. Shoes with grip help.'),
  'Hoa Lu': (None,
     'Temples to the Dinh and Le emperors stand in a valley ringed by cliffs. This is the history that ties Ninh Binh to Hanoi, which became the capital when the court left here.', None),
  'Tam Coc boat ride': (None,
     'The same kind of ride as Trang An, so one will do. It runs between rice fields and through three low caves; vendors selling snacks from other boats can be persistent.',
     'Ticket about £3.50 plus about £4.50 for the boat. Heads down at the cave mouths.'),
  'Cycle the Tam Coc lanes': (None,
     'Distances are short, so a second day can go on a bicycle, among the paddies, Bich Dong Pagoda and the villages.', None),
  'Bai Dinh Pagoda': (None,
     'Very large and very new, and of the same kind as the temples met on every other leg.', None),
 },
 tl={}),

2: dict(
 sub='an imperial citadel, then a town of silk and lanterns',
 you='Huế (about 650,000 people) was the Nguyễn emperors’ capital until 1945; Hội An (around 120,000) was a major spice and ceramics port, and its merchants’ houses survive almost whole.',
 story='Huế was the capital of unified Vietnam under the Nguyễn emperors, from 1802 to 1945. Nguyễn Ánh retook the city from the Tây Sơn in 1802, rebuilt the citadel and ruled as Gia Long. The tombs of the dynasty lie in the hills along the Perfume River, from Minh Mạng’s ordered parkland, finished in 1843, to Khải Định’s flamboyant blend of East and West. The French renamed Phú Xuân as Huế in 1899; Bảo Đại abdicated in 1945; and in 1968 the Battle of Huế, among the longest and bloodiest of the war, left the citadel badly damaged. Down the coast, Hội An was a small trading port from the fifteenth to the nineteenth century, frequented by Chinese and Japanese merchants. Its 1,107 timber buildings and original street plan survive inside a thirty-hectare UNESCO zone, and since 2025 it has been a ward of Đà Nẵng.',
 intro='One list covers Huế and Hội An together.',
 items={
  'Imperial City': (None,
     'A Forbidden City in miniature beside the Perfume River: gates, halls and gardens, with wide ruined tracts left by the 1968 battle.',
     'It opens at 08:00; the tour groups arrive in mid-morning and the courtyards heat up. An audio guide helps with the ruins.'),
  'Minh Mang’s tomb': (None,
     'Ordered courtyards, pavilions and lakes among trees, on the river’s west bank some 12 km out. It is often called the finest of the tombs.',
     'The tombs lie 10 km or more from the centre and want wheels. A hotel scooter is about £4.50 a day (150,000 dong), enough for all of them.'),
  'Khai Dinh’s tomb': (None,
     'The most eccentric of the tombs: a golden sarcophagus beneath a ceiling of dragon reliefs. Opinion divides on it, and tour groups fill it.',
     'It stands on the same loop as Minh Mang’s, and the two are opposites in style, which is why both are listed. Walking a little way down the road and looking back suits it.'),
  'Tu Duc’s tomb': (None,
     'The greenest of the tombs, built for an emperor who loved poetry, with pavilions on Luu Khiem Lake.',
     'Much the same kind of sight as Minh Mang’s, so the first to drop on a short stay.'),
  'Thien Mu Pagoda': (None,
     'A riverside pagoda with dragon boats moored beneath it, usually paired with the Imperial City.', None),
  'Thieu Tri’s tomb': (None,
     'Overshadowed by the tombs either side of it in date, it is likely to be yours alone. Gia Long’s, finished in 1820, is the oldest and most atmospheric, but remote.',
     'Worth the distance only if the three above feel crowded.'),
  'Old Town, with a few houses': (None,
     'Best walked. The ticket (120,000 dong, about £3.50) opens the few houses worth entering: Tan Ky, Phung Hung and the Cantonese Assembly Hall. After dark the streets are shoulder to shoulder, worst round the Japanese Bridge.',
     'Of the two assembly halls the Fujian one can be skipped, since they share a style. Early is best.'),
  'Bike ride through the paddies': (None,
     'Hotels lend bicycles, and within ten minutes the tourist centre gives way to paddies, water buffalo and farmers in conical hats.',
     'Free where a guesthouse lends bikes; mornings are best.'),
  'A tailor': (None,
     'A made-to-measure suit is about £68, with one to three fittings and 24–48 hours’ turnaround. Yaly Couture and A Dong Silk are the usual names; the stalls on the tourist streets draw complaints about fit.',
     'Hoi An is the tailoring town and the suit is made here. Start in the first days of the stay so there is room for the fittings.'),
  'My Son': (None,
     'Cham temples, bombed in the Vietnam War and now ruins. It is the same kind of sight as Angkor, later on, so it ranks below the rest.', None),
  'Cham Islands': (None,
     'An island group off the coast, and a worthwhile day by boat.', None),
 },
 tl={
  'A wedding dowry': 'Champa cedes Thuan Hoa, the land around Hue, to Dai Viet as the price of a marriage.',
  'A trading port': 'Chinese and Japanese merchants make Hoi An a small port; at its peak the Japanese community numbers more than 1,000.',
 }),

3: dict(
 sub='a cool hill town of pines, French villas and canyons',
 you='Đà Lạt (about 260,000 people) sits at 1,500 metres and was founded by the French as a hill station; today it is Vietnam’s town of flowers and coffee, and its capital of adventure sports.',
 story='Đà Lạt lies at about 1,500 m. Alexandre Yersin, the Swiss-French doctor who also identified the plague bacillus, found the plateau in 1893, and the French made it a hill station, a refuge from the lowland heat. Pine forests, flower farms, lakes and villas remain, with the last emperor’s summer palace; the air stays cool all year, and the highlands grow much of Vietnam’s coffee. The Crazy House, an architect’s melted fairytale of tree-trunk towers and tunnels, opened in 1990 and is still growing. Canyons and waterfalls nearby suit those who want a little adrenaline.',
 intro='Two or three days: one for the town and the Crazy House, one for canyoning, one for the countryside. The best of it lies outside the centre, so things are best grouped by area.',
 items={
  'Canyoning': (None,
     'Often named the best thing to do in Da Lat: abseils, cliff jumps and swims through a forested canyon, usually £22–35 with lunch and gear.',
     'There have been accidents with cheap outfits, so the operator is worth choosing on recent reviews rather than on price.'),
  'Langbiang Mountain': (None,
     'A hike to the summit, with views over grassy hills, fields and still lakes in the valley below.', None),
  'Pongour Waterfall': (None,
     'Wide, and out in the countryside; it is rated above the nearer falls, and needs a ride from town.', None),
  'Crazy House': (None,
     'A maze of tunnels, stairs and organic rooms begun by the architect Dang Viet Nga, who trained in Russia. A few pounds covers entry.',
     'Early or late is best: the corridors are narrow and tour groups arrive mid-morning.'),
  'Bao Dai’s villa': (None,
     'A 1930s villa built for the family of the last emperor, kept furnished. It adds the colonial side of Da Lat’s story, in place of another imperial palace like Hue’s.', None),
  'Da Lat Railway Station': (None,
     'A national monument, and worth a short look.', None),
  'Linh Phuoc Pagoda': (None,
     'Pagodas are the repeat sight of this trip, so this one ranks last.', None),
 },
 tl={
  'Presidents’ summer houses end': 'The mansions serve as summer residences for South Vietnam’s presidents until 1975.',
  'Bao Dai buys a mansion': 'The emperor buys the First Mansion.',
 }),

4: dict(
 sub='a motorbike metropolis, then the river delta',
 you='Saigon, formally Ho Chi Minh City (about nine million people), is Vietnam’s commercial engine; to the south the Mekong divides into a web of canals and orchards.',
 story='Saigon began as Prey Nokor, a Khmer fishing town, became the French capital of Cochinchina, and was renamed Hồ Chí Minh City after reunification in 1976, though everyone still says Saigon. Millions of motorbikes flow round the French colonial landmarks, the glass towers and the Chinese warrens of Chợ Lớn. The Củ Chi tunnels, some 250 km of them, dug during the war, and the War Remnants Museum give the harder history. South of the city the Mekong splits into the delta’s nine mouths: canals, coconut groves, stilt houses and the floating markets of Cái Răng. The city is hot and fast, and has the best nightlife of the trip.',
 intro='Saigon first, then the delta by bus. The delta is better from two bases than rushed.',
 items={
  'War Remnants Museum': (None,
     'The city’s most powerful sight: photographs, captured aircraft in the yard, and the effects of Agent Orange. Some images are disturbing.',
     'Entry about £2. The lower floor is best left to last: the exhibit on the global anti-war movement ends the visit on a better note.'),
  'Cu Chi tunnels': (None,
     'Tunnels and chambers you can crawl through, with the wartime story told on the spot. It is the day trip most often chosen from the city.',
     'Tours run about £13–26 with transport. Many bundle it with something else, so it is worth checking what is included.'),
  'Cai Rang floating market': (None,
     'Best from Can Tho at about 05:30, when wholesalers rather than tourists crowd the water and boats heaped with produce jostle for trade.', None),
  'Ben Tre by bike and sampan': (None,
     'A working homestay for under £19 a night with meals: cycling backroads through coconut palms, and a sampan ride on small canals. It is preferred to the day-trip towns.', None),
  'Cholon': (None,
     'Cholon means “big market”. Binh Tay Market is the largest in Vietnam, and Thien Hau Temple honours the sea goddess Mazu.', None),
  'Independence Palace and the colonial centre': (None,
     'One short walk takes in the palace, the French cathedral and the post office. The palace is where the war ended, on 30 April 1975.',
     'Entry about £2. The book stalls behind the post office are a small find.'),
  'Chau Doc and Sam Mountain': (None,
     'The last delta stop before the river boat to Phnom Penh. Sam Mountain at sunset costs about £2.20 return by motorbike taxi, with floating fishing villages and a Cham Muslim village nearby.',
     'The boat to Phnom Penh leaves in the morning and takes about 5 hours.'),
 },
 tl={'Much bigger': 'Binh Duong and Ba Ria–Vung Tau are merged into the city.'}),

5: dict(
 sub='a riverside capital, then the greatest temple city',
 you='Phnom Penh (about two million people) stands where the Mekong and Tonle Sap meet, and carries the Khmer Rouge years openly; Siem Reap (around 250,000) is the gateway to Angkor, which the Khmer kings built from the ninth century.',
 story='Phnom Penh, the Khmer capital since the 1860s, stands where the Mekong, the Tonle Sap and the Bassac meet. It takes its name from a legendary woman, Daun Penh, who raised a hill temple there in 1373. The Royal Palace and its Silver Pagoda gleam; Tuol Sleng, a school made a Khmer Rouge prison between 1975 and 1979, is the sober counterweight. To the north lies Angkor, the heart of the Khmer empire from the ninth to the fifteenth century. Angkor Wat, of the early twelfth, is the largest religious monument ever built; the Bayon looks out from more than 200 carved faces; at Ta Prohm the giant fig roots hold the stones in their grip. Sunrise over the towers is the image most visitors carry home.',
 intro='Phnom Penh takes two days at most. Angkor is the reason for the second half and wants three days; the sunrise crowd at Angkor Wat is hard to avoid.',
 items={
  'Angkor Wat': (None,
     'The largest religious monument in the world, and the centre of the pass. Sunrise is the classic start, and the crowd that comes with it is hard to escape.',
     'The afternoon brings better light inside and no sunrise crowd, so a return visit repays.'),
  'Tuol Sleng and the Killing Fields': (None,
     'A school turned into the S-21 prison, then the memorial at Choeung Ek, about 12–17 km out. It is heavy going, and the most often recommended thing in the city.',
     'Entry is about £3.70 for Tuol Sleng and £4.50 for Choeung Ek. A tuk-tuk for the day is about £7.50–11, and the museum’s audio guide is well reviewed.'),
  'Bayon and Angkor Thom': (None,
     'Jayavarman VII’s walled city, entered through gates lined with statues, with the Bayon at its centre and its dozens of carved faces.',
     'It fits the “small circuit” with Angkor Wat and Ta Prohm.'),
  'Ta Prohm or Preah Khan': (None,
     'Ta Prohm, the one seen in films, has trees growing through its walls. Preah Khan is a maze of corridors and vaults in the same style, with fewer people.',
     'One of the two is enough, as they are the same kind of sight.'),
  'Banteay Srei': (None,
     'Small, with some of the finest carving in the Khmer world. It lies beyond the main park, and is quieter than the great temples.',
     'An early start beats the crowd.'),
  'Beng Mealea': (None,
     'A collapsed temple left as the jungle found it, said to be a prototype for Angkor Wat itself. It lies outside the pass, 40 minutes to an hour away, and costs about £3.70 on its own.',
     'The most adventurous of the outer temples; it combines with Banteay Srei.'),
  'Royal Palace and Silver Pagoda': (None,
     'Manicured gardens and a golden throne hall, in contrast to the dusty streets. The National Museum is next door.', None),
  'Tonle Sap floating village': (None,
     'A village on the lake, as a half-day extra from Siem Reap.', None),
 },
 tl={'Abandoned': 'The royal capital is left empty for 360 years.'}),

6: dict(
 sub='four thousand islands and a coffee plateau',
 you='Don Det is one of the Si Phan Don, the “four thousand islands”, a stretch of the Mekong near the Cambodian border given over to hammocks and bicycles; Pakse (about 90,000 people) is the market town below the Bolaven Plateau.',
 story='At Si Phan Don, the “Four Thousand Islands”, the Mekong spreads to about 14 km across and breaks into islets and rapids, ending at Khone Phapheng, the largest falls by volume in Southeast Asia. The French, unable to sail past them, built a railway across Don Det and Don Khon in the 1890s: the only railway Laos had until the China–Laos line opened in 2021, and its stone bridge still carries bicycles and walkers. Days here pass in hammocks, at sunsets and in riverside bars. On the Bolaven Plateau, cooler and wetter, French planters began coffee and tea in the 1910s; waterfalls drop through the forest and the farms offer tastings.',
 intro='Two bases: the islands for a few slow days, Pakse for the plateau. Pakse itself is unremarkable, mostly a hub, so the best things all lie out of town.',
 items={
  'Bolaven Plateau loop': (None,
     'A loop of waterfalls such as Tad Yeung and Tad Lo, and of coffee farms, counted among the best things to do in Laos. December to February is sunny on the plateau, and cool, even cold.',
     'Usually done by scooter, on a short loop or a long one. It is best unhurried, with time for the swims and for the coffee farmers.'),
  'Li Phi falls on Don Khon': (None,
     'The island’s main sight: rugged falls where the Mekong pours through channels of rock.', None),
  'Irrawaddy dolphins': (None,
     'The only pod in the islands lives just south of Don Sanlat, near the Cambodian border. Dolphins usually show from December to May.', None),
  'Cycle Don Det and Don Khon': (None,
     'Bikes rent from guesthouses. Quiet lanes run between rice fields, with few vehicles on either island.', None),
  'A hammock day': (None,
     'The islands suit doing nothing: a bungalow with a hammock and a Mekong sunset counts as the activity.', None),
 },
 tl={}),

7: dict(
 sub='a walled northern capital, and two weeks of Muay Thai',
 you='Chiang Mai (roughly 130,000 in the city proper) was founded in 1296 as capital of the Lanna kingdom; its moat and walls still frame the old city, and its gyms train fighters from everywhere.',
 story='Chiang Mai means “new city”. King Mengrai founded it in 1296 as capital of Lanna, “a million rice fields”, the northern Tai kingdom that rivalled Sukhothai, on a plain long settled by the Lawa and below Doi Suthep, the mountain they held sacred. What survives of the brick walls and the square moat still frames the old city, and many of its great temples date from the 1300s and 1400s. Burma held it, with breaks, from 1558 to 1774; the city then lay almost empty for two decades before it was resettled, and in 1899 Lanna was folded into Siam. Muay Thai, the “art of eight limbs”, descended from battlefield fighting, is the national sport, and Chiang Mai’s camps are famous for it.',
 intro='A base for outings more than a city of sights. Hill views tend to be clearer in early February, and the smoke builds through the month, so the IQAir app the evening before is worth a look.',
 items={
  'Doi Suthep by the Monk’s Trail': (None,
     'Walk up from Wat Pha Lat, a moss-covered jungle monastery, to the gold-spired temple with the whole city below.', None),
  'Wat Chedi Luang': (None,
     'Raised to 82 m in the 1400s; the 1545 earthquake took the top 30 m. The Emerald Buddha sat in its east niche from 1468 to 1551, and a black jade copy sits there now.', None),
  'Bua Tong, the Sticky Falls': (None,
     'The mineral rock grips the soles, so you can walk straight up the falls. Spring-fed, they run all year.', None),
  'Lamphun': (None,
     'The Mon city that Mengrai took in 1292, four years before founding Chiang Mai: a quiet town to the south that ties straight into the history.', None),
  'Wat Umong': (None,
     'Umong means tunnel. About 15 acres of forest at the foot of Doi Suthep, with few tourists; free.', None),
 },
 tl={}),

8: dict(
 sub='two days down the Mekong, then a river valley without road noise',
 you='Luang Prabang (about 56,000 people) is a UNESCO-listed old royal capital of gilded temples; Nong Khiaw is a village at the foot of limestone cliffs on the Nam Ou, where the river road ends.',
 story='The slow boat from Huay Xai follows the Mekong for two days through jungle and limestone, stopping overnight at Pakbeng, to reach Luang Prabang. The town lies where the Nam Khan meets the Mekong. It began as Muang Sua in 698 and became the capital of Lan Xang in 1353, when Fa Ngum founded the kingdom; in 1359 the Khmer king gave him the Phra Bang, a Buddha image he used to spread Theravada Buddhism. When Lan Xang fell apart in 1707 the town became the capital of its own kingdom, and UNESCO has listed it since 1995 for its gilded temples, French shophouses and peninsula between two rivers. At dawn monks in saffron collect alms. North on the Nam Ou, Nong Khiaw is a village squeezed between sheer cliffs, with a bridge, a river and the Pha Daeng viewpoint; Muang Ngoi, upriver, feels further still from the rest of the world.',
 intro='Two or three nights is enough in Luang Prabang, and in Nong Khiaw with Muang Ngoi, so the nine days can flex.',
 items={
  'Kuang Si Falls': (None,
     'Tier after tier of turquoise pools to swim in, with a bear rescue sanctuary at the foot of the trail. Each fall is bigger than the one below.',
     'Entry 20,000 kip (about £0.80), open about 08:00–17:30; a shared van is about 35,000 kip (£1.40). Mornings leave the pools to fewer swimmers; Tat Sae is the quieter alternative.'),
  'Pha Daeng peak': (None,
     'A steep climb in the dark for sunrise above the fog that fills the valley on cool mornings. A hiking app rates the route 4.9 from nearly 480 hikers.', None),
  'Muang Ngoi Neua': (None,
     'No road reaches it. Walks lead to caves and villages, and the quiet is deeper than at Nong Khiaw.', None),
  'Morning alms': (None,
     'The town’s best-known sight. It asks to be watched quietly and respectfully, and joined only on local guidance.', None),
  'Mount Phousi': (None,
     'A short steep climb of 355 steps, to a small temple and a view over the town, the rivers and the hills.', None),
  'Pak Ou Caves': (None,
     'Thousands of Buddha images in two limestone caves where the Nam Ou meets the Mekong; over 200 steps lead to the dark upper cave.',
     'About two hours each way by boat. After two days on the slow boat this is a repeat sight, and the easiest to drop.'),
  'Wat Xieng Thong': (None,
     'The great royal temple, and the one temple to see among many. The Royal Palace Museum on Ounheun Road is the building usually paired with it.', None),
  'Traditional Arts and Ethnology Centre': (None,
     'A museum of the region’s peoples, for history and culture.', None),
 },
 tl={}),

9: dict(
 sub='a battlefield valley, then terraces in the cloud',
 you='Dien Bien Phu is where Vietnamese forces defeated the French in 1954, ending colonial rule; Sapa (about 36,000 people) is a Hmong and Dao hill town above terraced valleys, on the edge of the Hoang Lien range.',
 story='At Điện Biên Phủ, after a siege of 56 days ending on 7 May 1954, the Viet Minh under Võ Nguyên Giáp defeated the French and ended colonial rule in Indochina. Trenches, bunkers, a museum and Hill A1 remain in a quiet valley. Beyond rise the mountains of Sa Pa, a French hill station at about 1,500 m, on the edge of Fansipan, at 3,143 m the highest summit in Indochina. Terraced paddies are cut into the slopes; the villages belong to the Hmong, the Red Dao and other minorities; and mist can swallow the valley within minutes. The walk from Lao Chai to Ta Van is the classic day.',
 intro='Dien Bien Phu is a one-day stop on the way, and everything there lies within a few kilometres. Sapa is where the days go.',
 items={
  'Muong Hoa Valley trek': (None,
     'About 10 km down the valley, past Black Hmong and Giay villages, with the river below the rice terraces. If Sapa gets one day, it is this one.',
     'Many arrange a pickup from Ta Van to skip the final climb. It can be walked without a guide.'),
  'Dien Bien Phu Victory Museum': (None,
     'Best first, in the morning: its context makes the ground readable. The panoramic mural is the highlight, with good English captions.',
     'The museum first, then A1 Hill, the bunker and the cemetery, on foot or by short ride.'),
  'A1 Hill': (None,
     'Preserved trenches, and the huge crater of the 960-kilogram underground mine that ended the fighting on this hill.', None),
  'A night in a village homestay': (None,
     'A home run by a local ethnic family, with dinner and a bed in the valley; one of the more memorable things in Sapa.', None),
  'Fansipan': (None,
     'At 3,143 m, reached by cable car or on foot: the usual trek takes two days from Tram Ton Pass, with a night at a camp at 2,800 m. For a quieter mountain in the same range, Pu Ta Leng and Bach Moc Luong Tu can be trekked instead.',
     'The cable car turns it from a climb into a view. Guided two-day treks are sold from about £115, and the cable car down costs about £25 if your knees object. It is hard going, so good boots help.'),
  'De Castries bunker and the cemetery': (None,
     'The French command post, recreated, with little beyond a tank and a few relics. The Vietnamese cemetery opposite the museum is the more moving stop.', None),
  'Sapa Culture Museum': (None,
     'A small free museum that frames the villages walked through.', None),
 },
 tl={}),

10: dict(
 sub='the far-north loop, passenger only',
 you='Hà Giang is Vietnam’s northernmost province, a limestone plateau of switchback passes and Hmong villages along the Chinese border; the loop through it is three days of mountain road.',
 story='Hà Giang is Vietnam’s northernmost province, a high karst plateau recognised as a UNESCO Global Geopark in 2010. The loop, about 350 km, winds through the Đồng Văn plateau over passes such as Mã Pì Lèng, a road cut into a cliff above the Nho Quế gorge by Hmong and other labourers between 1959 and 1965, and ends at Lũng Cú, the flag tower at the country’s northern tip. There are villages with weekend markets, mountain homestays, fast-changing weather and some of the most dramatic scenery in the country. Riding pillion makes it a journey for looking, not steering.',
 intro='Passenger only, on an easy rider with a small operator chosen on recent reviews: about £160–215 for three days and two nights. A 19-year-old British tourist died on an easy-rider tour in April 2026, so the driver matters more than the price.',
 items={
  'Ma Pi Leng Pass': (None,
     'Hairpins hug sheer cliffs, with a turquoise river far below: the high point of the loop.',
     'Hand-cut by volunteers in the 1960s. Allow 30–45 minutes at the main viewpoints.'),
  'Nho Que River': (None,
     'A boat or raft on the emerald river looks up at the pass from the bottom. Some trips add kayaking through Tu San Canyon.', None),
  'Quan Ba Heaven Gate': (None,
     'The entrance to the Dong Van Karst Plateau, with a view over the twin hills and the valleys.', None),
  'Dong Van Old Town': (None,
     'Old quarter streets and cafés; the usual overnight stop on the loop.',
     'The Sunday markets here and at Meo Vac are the busiest and most local.'),
  'Lung Cu Flag Tower': (None,
     'A flag point near the Chinese border, and one of the big viewpoints on the classic route.', None),
  'Tham Ma Pass': (None,
     'A winding S of road, and a quick photo stop on the way.', None),
  'Hmong King’s Palace': (None,
     'A stone mansion of the Vuong family, among the well-known stops on the classic route.', None),
 },
 tl={}),
}

# chapter 11 (Hanoi, then Singapore and Australia) is left alone until after New Year


def apply(GD, C):
    """patch guide tables and chapter dicts in place"""
    for i, d in CH.items():
        if i < len(C):
            if d.get('sub'): C[i]['sub'] = d['sub']
            if d.get('you'): C[i]['you'] = d['you']
        if d.get('story'): GD.LOREX[i] = d['story']
        w = GD.WTD.get(i)
        if w:
            if d.get('intro'): w['intro'] = d['intro']
            new = []
            for t in w['ranked']:
                t = list(t)
                o = d['items'].get(t[0])
                if o:
                    br, why, how = o
                    if br is not None: t[2] = br
                    if why is not None: t[4] = why
                    if how is not None: t[5] = how
                new.append(tuple(t))
            w['ranked'] = new
        tl = GD.TL.get(i)
        if tl and d.get('tl'):
            eras, ev = tl
            ev2 = []
            for e in ev:
                e = list(e)
                if e[2] in d['tl']: e[3] = d['tl'][e[2]]
                ev2.append(tuple(e))
            GD.TL[i] = (eras, ev2)
