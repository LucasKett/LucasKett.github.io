# Engraving-style placeholder sketches (viewBox 0 0 100 100): ink line + hatching, like the cover hat.
import math
def o(d,w=1.2): return '<path d="%s" stroke-width="%s"/>'%(d,w)
def t(d,w=.6): return '<path d="%s" stroke-width="%s" opacity=".85"/>'%(d,w)
def h(d,p='hd'): return ''
def ci(cx,cy,r,w=1.0,f=None): return '<circle cx="%s" cy="%s" r="%s" stroke-width="%s"%s/>'%(cx,cy,r,w,(' fill="url(#%s)"'%f) if f else '')
SK={}
def add(k,subj,body): SK[k]=(subj,body)
WAVE=t('M4 92Q14 89 24 92T44 92T64 92T84 92T98 92 M12 96Q22 93 32 96T52 96T72 96T92 96',.5)

add('turtle','Turtle Tower, Hoàn Kiếm Lake',
 o('M6 86Q28 79 50 81Q74 79 94 86Q74 91 50 91Q26 91 6 86Z')+h('M6 86Q28 79 50 81Q74 79 94 86Q74 91 50 91Q26 91 6 86Z','hh')
 +o('M30 84V68H70V84')+h('M52 68H70V84H52Z')+t('M30 76H70M38 68V76M52 68V76M62 68V76M44 76V84M58 76V84')
 +o('M44 84V76Q50 70 56 76V84')+h('M44 84V76Q50 70 56 76V84','hv')
 +o('M34 68V54H66V68')+h('M52 54H66V68H52Z')+t('M40 64V59Q43 56 46 59V64M54 64V59Q57 56 60 59V64')
 +o('M38 54V43H62V54')+h('M52 43H62V54H52Z')+t('M44 51V47Q47 45 50 47V51')
 +o('M33 43L50 31L67 43Z')+h('M50 31L67 43H50Z','hx')+t('M40 43L50 35M45 43L50 38M60 43L50 35')+o('M50 31V22M46 26H54')
 +t('M6 40Q12 28 22 26M10 38Q8 52 10 66M16 34Q16 50 18 62M22 30Q23 44 25 56M8 24Q10 60 8 84',.7)+t('M12 44l-3 4M17 40l-3 4M22 36l-3 4M14 54l-3 4M19 50l-3 4',.5)+WAVE)
add('eggcoffee','Egg coffee',
 o('M8 79Q50 98 92 79Q50 88 8 79Z')+h('M8 79Q50 98 92 79Q50 88 8 79Z','hh')
 +o('M24 48H76Q76 82 50 82Q24 82 24 48Z')+h('M54 48H76Q76 82 50 82Q60 66 54 48Z')+h('M24 62H46Q42 74 50 82Q26 82 24 62Z','hs')
 +o('M24 48Q50 38 76 48Q50 58 24 48Z',1.1)+h('M24 48Q50 38 76 48Q50 58 24 48Z','hs')+t('M32 47Q50 52 68 47M38 45Q50 48 62 45')
 +o('M76 54Q93 54 89 69Q85 77 72 74')+t('M76 59Q86 59 84 67Q82 71 74 70')
 +t('M40 36Q33 28 40 22Q47 16 40 8M54 36Q47 28 54 22Q61 16 54 8M67 34Q62 28 67 22Q71 17 67 12',.7)
 +o('M8 70L32 60')+o('M8 70Q5 73 9 74Q12 72 11 69',.9)+t('M20 66L30 62'))
add('litgate','Temple of Literature gate',
 o('M8 90H92M14 86H86')+t('M20 90V86M34 90V86M50 90V86M66 90V86M80 90V86')
 +o('M26 86V46M34 86V46M66 86V46M74 86V46')+h('M26 46H34V86H26Z','hv')+h('M66 46H74V86H66Z','hv')+t('M26 60H34M26 74H34M66 60H74M66 74H74')
 +o('M20 46H80V53H20Z')+t('M24 50H76')+h('M50 46H80V53H50Z')
 +o('M6 46Q50 28 94 46L87 53H13Z')+h('M50 33Q74 36 94 46L87 53H50Z')+t('M22 44L19 51M34 40L32 49M50 37V47M66 40L68 49M78 44L81 51')
 +o('M26 30Q50 17 74 30L69 37H31Z')+h('M50 22Q64 25 74 30L69 37H50Z','hx')+t('M40 29L38 35M50 25V33M60 29L62 35')+o('M50 17V8M44 11Q50 5 56 11',1)
 +o('M43 86V66Q50 57 57 66V86')+h('M43 86V66Q50 57 57 66V86','hx'))
add('karst','Karst peaks and a rowing boat, Tam Coc',
 o('M2 74L14 44Q20 34 27 44L44 74')+h('M20 38Q27 42 44 74H24Z')
 +o('M30 74L52 22Q58 12 66 22L98 74')+h('M60 17Q66 22 98 74H64Z','hx')+h('M30 74L40 52L52 74Z','hd')
 +t('M50 34L53 44L49 52M58 30L62 42M72 42L78 54M66 58L72 68M44 56L40 66')+h('M32 74Q50 66 70 74Z','hs')+t('M16 52l-2 5M22 58l-2 5',.5)
 +t('M4 80Q16 77 28 80T52 80T76 80T98 80M10 85Q22 82 34 85T58 85T82 85')
 +o('M24 90Q46 98 78 88L72 83H30Z')+h('M24 90Q46 98 78 88L72 83H30Z','hh')+o('M44 76L50 64L56 76Z')+h('M50 64L56 76H50Z')+t('M50 76V83M46 80L56 80')+o('M58 82L84 94')+t('M80 91L88 90'))
add('hangmua','Hang Mua ridge and stairway',
 o('M2 88Q18 66 36 62Q52 58 66 44T98 26V92H2Z')+h('M2 88Q18 66 36 62Q52 58 66 44T98 26V92H50Q40 80 2 88Z','hx')+h('M36 62Q52 58 66 44T98 26V50Q70 66 36 62Z','hd')
 +t('M24 80L30 76L26 72L34 68L30 64L40 62M42 60L50 56L46 52L58 50L54 46L64 44')+t('M14 90Q40 80 60 86',.5)
 +o('M72 40V30H88V40')+o('M68 30L80 21L92 30Z')+h('M80 21L92 30H80Z','hx')+t('M76 40V34M84 40V34')+t('M6 30Q12 24 20 28M24 20Q30 14 38 18',.6))
def _pagoda():
    s=o('M30 92H70M26 96H74')+t('M34 92V96M50 92V96M66 92V96')
    y=92
    for k in range(7):
        w=34-k*3.6; x0=50-w/2; x1=50+w/2; th=8.4
        s+=o('M%.1f %.1f V%.1f H%.1f V%.1f'%(x0,y,y-th,x1,y))+h('M%.1f %.1f V%.1f H%.1f V%.1f Z'%(50,y,y-th,x1,y))
        s+=o('M%.1f %.1f Q%.1f %.1f %.1f %.1f'%(x0-4,y-th+.5,50,y-th-3.2,x1+4,y-th+.5),1.0)
        s+=t('M%.1f %.1f V%.1f M%.1f %.1f V%.1f'%(50-w/5,y-1.5,y-th+1.5,50+w/5,y-1.5,y-th+1.5),.5)
        y-=th
    s+=o('M50 %.1f V%.1f M46 %.1f H54'%(y,y-12,y-7))+ci(50,y-13,1.4)
    return s
add('pagoda','Thiên Mụ pagoda, Hue',_pagoda())
add('lantern','Hoi An silk lantern',
 t('M50 2V16',.8)+o('M40 16H60V23H40Z')+h('M52 16H60V23H52Z','hx')
 +o('M50 23Q16 50 50 78Q84 50 50 23Z')+h('M50 23Q84 50 50 78Q66 50 50 23Z')+h('M50 23Q16 50 50 78Q34 50 50 23Z','hv')
 +t('M50 23Q28 50 50 78M50 23Q40 50 50 78M50 23Q60 50 50 78M50 23Q72 50 50 78',.6)
 +t('M24 40Q50 46 76 40M20 50Q50 56 80 50M24 60Q50 66 76 60',.5)
 +o('M40 78H60V85H40Z')+h('M52 78H60V85H52Z','hx')+t('M42 85V98M46 85V99M50 85V100M54 85V99M58 85V98',.7)+t('M42 92H58',.5))
add('bridge','Japanese Covered Bridge, Hoi An',
 o('M4 76Q50 62 96 76')+t('M4 80Q50 66 96 80')+h('M4 76Q50 62 96 76V80Q50 66 4 80Z','hx')
 +o('M20 66Q50 36 80 66L74 70H26Z')+h('M50 44Q66 48 80 66L74 70H50Z')+t('M30 58L27 67M40 50L38 64M50 46V64M60 50L62 64M70 58L73 67')+o('M22 66H78')
 +o('M26 70V64M74 70V64')+t('M34 70V64M44 70V64M56 70V64M66 70V64',.5)+o('M50 46V36M46 40H54')+t('M42 38Q50 33 58 38',.5)
 +t('M24 82V94M44 80V94M62 80V94M82 82V94')+WAVE)
def _pine():
    s=o('M47 96Q46 60 49 20M53 96Q54 60 51 20')+h('M50 96Q50 60 50 20H53Q54 60 53 96Z','hv')
    for k,(y,w) in enumerate([(30,22),(46,32),(62,40),(80,46)]):
        for sd in (-1,1):
            s+=o('M%d %d Q%d %d %d %d'%(50,y,50+sd*w*.5,y-4,50+sd*w,y+8),1.0)
            for j in range(1,7):
                bx=50+sd*w*j/7; by=y+ (8*j/7)-3*math.sin(math.pi*j/7)
                s+=t('M%.1f %.1f l%.1f 5 M%.1f %.1f l%.1f 7'%(bx,by,sd*1.2,bx,by,sd*3),.5)
    s+=o('M50 20L50 8',1.0)+t('M48 12l-3 4M52 12l3 4M47 16l-4 3M53 16l4 3',.5)
    return s+t('M22 98H78',.6)
add('pine','Da Lat pine',_pine())
add('crazy','Crazy House, Da Lat',
 o('M26 94Q20 72 30 56Q36 44 32 30Q38 14 52 18Q62 22 60 34Q58 44 64 54Q70 72 62 94')+h('M46 20Q58 22 60 34Q58 44 64 54Q70 72 62 94H48Q56 60 46 40Q52 28 46 20Z')+t('M32 30Q44 36 36 46M30 56Q46 58 62 52M26 76Q46 74 66 78',.6)
 +o('M44 36Q48 28 54 36V46H44Z')+h('M44 36Q48 28 54 36V46H44Z','hx')+o('M38 62Q42 54 48 62V72H38Z')+h('M38 62Q42 54 48 62V72H38Z','hx')+o('M50 80Q54 72 60 80V90H50Z')+h('M50 80Q54 72 60 80V90H50Z','hx')
 +o('M62 38Q82 30 88 44Q84 56 70 52')+t('M66 36Q80 32 84 42M68 44Q78 42 82 48',.6)+o('M72 52Q80 62 74 72Q70 78 76 90')+t('M10 96H92M14 92Q20 88 30 92',.6)+o('M32 18Q28 8 36 6Q44 8 40 18',1.0))
add('moto','Saigon motorbike',
 ci(24,74,14,1.2)+ci(24,74,10,.7)+ci(76,74,14,1.2)+ci(76,74,10,.7)+h('M10 74a14 14 0 1 0 28 0a14 14 0 1 0 -28 0M14 74a10 10 0 1 1 20 0a10 10 0 1 1 -20 0','hx')
 +t('M24 64V84M14 74H34M17 67L31 81M17 81L31 67',.5)+t('M76 64V84M66 74H86M69 67L83 81M69 81L83 67',.5)
 +o('M24 74L40 54H62L76 74M40 54L48 74H68L58 54')+o('M60 54L68 38H80M80 38V42',1.0)+h('M58 54L68 74H50Z')
 +o('M32 48H58Q60 52 56 54H34Q30 52 32 48Z')+h('M46 48H58Q60 52 56 54H46Z')
 +o('M4 40H30V56H4Z')+o('M6 30H28V40H6Z')+h('M16 40H30V56H16Z')+h('M17 30H28V40H17Z')+t('M4 48H30M16 30V56',.5)+t('M2 92H98',.6))
add('fruitboat','Mekong floating-market boat',
 o('M2 76Q50 98 98 76L90 66H10Z')+h('M2 76Q50 98 98 76L90 66H50Z','hh')+t('M14 70H86M20 74H80',.5)
 +ci(34,56,9)+h('M34 47a9 9 0 0 1 0 18a5 9 0 0 0 0 -18','hx')+ci(52,54,9)+h('M52 45a9 9 0 0 1 0 18a5 9 0 0 0 0 -18','hx')+ci(43,40,9)+h('M43 31a9 9 0 0 1 0 18a5 9 0 0 0 0 -18','hx')+ci(62,62,8)+ci(24,62,7)
 +t('M34 50l2-2M52 48l2-2M43 34l2-2',.5)+o('M78 66V22')+o('M78 22L94 28L78 34')+h('M78 22L94 28L78 34Z')
 +t('M70 30V44M66 36V50',.6)+ci(70,46,3)+ci(66,52,3)+o('M12 66L19 50L26 66Z')+h('M19 50L26 66H19Z')+WAVE)
def _palm():
    s=o('M46 96Q44 64 50 34')+o('M52 96Q52 64 56 34')+h('M49 96Q48 64 53 34H56Q52 64 52 96Z','hv')
    for y in range(44,96,8): s+=t('M%d %d Q%d %d %d %d'%(47-(96-y)*.03,y,50,y+2,53+(96-y)*.02,y),.45)
    for ang,ln in [(-160,34),(-135,34),(-110,30),(-75,30),(-45,34),(-20,34),(-170,22)]:
        a=math.radians(ang); ex=53+math.cos(a)*ln; ey=34+math.sin(a)*ln*.7+ln*.35
        cx=53+math.cos(a)*ln*.5; cy=34+math.sin(a)*ln*.7-5
        s+=o('M53 34Q%.1f %.1f %.1f %.1f'%(cx,cy,ex,ey),1.0)
        for j in range(2,9):
            tt=j/9; px=(1-tt)**2*53+2*tt*(1-tt)*cx+tt*tt*ex; py=(1-tt)**2*34+2*tt*(1-tt)*cy+tt*tt*ey
            s+=t('M%.1f %.1f l%.1f %.1f M%.1f %.1f l%.1f %.1f'%(px,py,-2,5,px,py,2,5),.45)
    s+=ci(50,38,4.2)+h('M46 38a4.2 4.2 0 1 0 8.4 0a4.2 4.2 0 1 0 -8.4 0','hx')+ci(57,40,4.2)+ci(54,44,4)
    return s+t('M24 98H78',.6)
add('coconut','Coconut palm, Ben Tre',_palm())
def _tower(cx,w,top,base):
    hgt=base-top
    return (o('M%.1f %.1f V%.1f Q%.1f %.1f %.1f %.1f Q%.1f %.1f %.1f %.1f V%.1f'%(cx-w/2,base,top+hgt*.4,cx-w/2,top+hgt*.1,cx,top,cx+w/2,top+hgt*.1,cx+w/2,top+hgt*.4,base))
      +h('M%.1f %.1f V%.1f Q%.1f %.1f %.1f %.1f V%.1f Z'%(cx,base,top,cx+w/2,top+hgt*.1,cx+w/2,top+hgt*.4,base))
      +t('M%.1f %.1f H%.1f M%.1f %.1f H%.1f M%.1f %.1f H%.1f'%(cx-w/2,base-hgt*.25,cx+w/2,cx-w/2.4,base-hgt*.5,cx+w/2.4,cx-w/3,base-hgt*.7,cx+w/3),.5)
      +o('M%.1f %.1f V%.1f'%(cx,top,top-6),1.0))
add('angkor','Angkor Wat towers',
 o('M4 84H96V90H4Z')+h('M4 84H96V90H4Z','hh')+o('M12 84V76H88V84')+t('M12 80H88M20 84V76M30 84V76M40 84V76M50 84V76M60 84V76M70 84V76M80 84V76',.5)
 +_tower(50,18,22,76)+_tower(30,13,42,76)+_tower(70,13,42,76)+_tower(15,9,56,76)+_tower(85,9,56,76)
 +o('M36 94H64')+t('M4 94H96M12 97H88',.5)+t('M26 92V97M50 92V97M74 92V97',.5))
add('bayon','Bayon face tower',
 o('M26 92V40Q26 14 50 10Q74 14 74 40V92Z')+h('M50 10Q74 14 74 40V92H50Z')+t('M26 28H74M26 58H74M26 76H74')
 +t('M38 40Q43 36 48 40M52 40Q57 36 62 40',1.0)+o('M50 44V58Q46 62 41 59M50 58Q54 62 59 59',1.0)+o('M37 68Q50 78 63 68',1.1)+t('M40 70Q50 74 60 70',.6)
 +o('M26 40H74',.7)+o('M44 10Q50 -2 56 10',1.0)+t('M34 14L30 8M66 14L70 8',.6)+t('M26 92H74M20 96H80',.8)+h('M26 76H50V92H26Z','hx'))
add('lotus','Lotus',
 o('M50 74Q28 62 24 32Q42 42 50 74Q58 42 76 32Q72 62 50 74Z')+h('M50 74Q58 42 76 32Q72 62 50 74Z')
 +o('M50 74Q36 52 40 20Q50 34 50 74Q50 34 60 20Q64 52 50 74Z')+h('M50 74Q50 34 60 20Q64 52 50 74Z','hx')+t('M50 74Q44 48 47 28M50 74Q56 48 54 28M50 74Q32 62 30 44M50 74Q68 62 70 44',.5)
 +o('M50 74V98')+o('M6 90Q22 84 38 90Q22 98 6 90Z')+h('M6 90Q22 84 38 90Q22 98 6 90Z','hh')+t('M22 90L10 90M22 90L36 90M22 90L22 86',.4)
 +o('M62 94Q78 87 94 94Q78 102 62 94Z')+h('M62 94Q78 87 94 94Q78 102 62 94Z','hh'))
add('hammock','Hammock on Don Det',
 o('M12 96Q8 56 16 24')+o('M18 96Q14 56 20 24')+h('M14 96Q12 56 18 24H20Q14 56 18 96Z','hv')+o('M86 96Q90 56 82 24')+o('M92 96Q96 56 86 24')
 +o('M18 24Q8 20 0 30M18 24Q28 14 40 18M18 24Q10 10 -2 10M18 24Q30 30 38 40')+o('M84 24Q94 20 102 30M84 24Q74 14 62 18M84 24Q92 10 104 10M84 24Q72 30 64 40')
 +o('M20 50Q50 86 82 50')+t('M20 50Q50 80 82 50M24 56Q50 90 80 56M20 50Q50 74 82 50')+h('M20 50Q50 86 82 50Q50 78 20 50Z','hx')
 +t('M30 56V74M40 62V80M50 64V82M60 62V80M70 56V74',.5)+t('M4 98H96M14 94H88',.6))
def _leaf(x,y,ang,l=14,w=5):
    a=math.radians(ang); ex=x+math.cos(a)*l; ey=y+math.sin(a)*l
    nx,ny=-math.sin(a)*w,math.cos(a)*w; mx,my=(x+ex)/2,(y+ey)/2
    return (o('M%.1f %.1f Q%.1f %.1f %.1f %.1f Q%.1f %.1f %.1f %.1f'%(x,y,mx+nx,my+ny,ex,ey,mx-nx,my-ny,x,y),1.0)
        +h('M%.1f %.1f Q%.1f %.1f %.1f %.1f L%.1f %.1f Z'%(x,y,mx+nx,my+ny,ex,ey,x,y))+t('M%.1f %.1f L%.1f %.1f'%(x,y,ex,ey),.5))
def _coffee():
    s=o('M4 70Q36 60 94 28')
    for (x,y,a) in [(20,64,-120),(32,60,70),(46,53,-125),(58,47,65),(72,38,-125),(84,32,60)]: s+=_leaf(x,y,a,18,6)
    for (cx,cy) in [(40,62),(46,66),(52,60),(66,50),(72,54),(60,56)]:
        s+=ci(cx,cy,4.2,1.0,'hx')
    return s+t('M30 98H70',.5)
add('coffee','Coffee branch, Bolaven Plateau',_coffee())
add('waterfall','Bolaven waterfall',
 o('M2 14H38V96H2Z')+h('M2 14H38V96H2Z','hx')+o('M62 14H98V96H62Z')+h('M62 14H98V96H62Z','hd')+t('M6 30L18 24M8 52L26 44M10 74L30 66M72 30L90 24M70 54L92 46M72 78L94 70',.6)
 +o('M38 14Q44 10 50 14Q56 10 62 14')+t('M42 16V84M46 14V90M50 14V92M54 14V90M58 16V84',.6)+t('M44 30V50M52 34V60M56 40V70',.9)
 +t('M36 92Q50 102 64 92',.7)+ci(34,94,3.4)+ci(66,96,3.4)+ci(44,97,2.6)+ci(56,98,2.6)+t('M10 14Q8 8 14 6Q18 2 22 8',.6)+t('M72 14Q70 8 76 6Q82 2 86 8',.6))
add('gloves','Muay Thai gloves',
 o('M20 56Q12 26 40 18Q74 12 80 42Q84 62 64 70L58 86H30L26 70Z')+h('M52 18Q74 14 80 42Q84 62 64 70L58 86H48Q60 66 56 40Q56 26 52 18Z')+h('M20 56Q12 30 30 20Q20 40 28 66L26 70Z','hv')
 +o('M26 70H64M30 78H58',1.0)+t('M28 74H62M32 82H56',.5)+t('M24 40Q38 34 46 46Q42 58 28 58',.8)+t('M30 36Q44 30 52 42',.5)
 +o('M28 86H58V96H28Z')+h('M44 86H58V96H44Z','hx')+t('M30 86V96M36 86V96M42 86V96M48 86V96M54 86V96',.4)+t('M40 20Q50 16 60 22',.5))
def _chedi():
    s=o('M16 94H84V88H16Z')+o('M22 88V80H78V88')+o('M28 80V72H72V80')+h('M50 72H72V94H16Z','hh')
    s+=o('M34 72Q34 44 50 38Q66 44 66 72Z')+h('M50 38Q66 44 66 72H50Z')+t('M38 66H62M37 58H63M38 50H62',.5)
    for k,(y,w) in enumerate([(38,12),(32,9),(27,7)]):
        s+=o('M%d %d H%d V%d H%d Z'%(50-w,y,50+w,y-5,50-w),1.0)+h('M50 %d H%d V%d H50 Z'%(y,50+w,y-5))
    s+=o('M50 22V6')+t('M46 12H54M47 17H53',.6)+t('M22 94V98M78 94V98',.6)
    s+=t('M10 84Q14 70 20 66',.6)+t('M90 84Q86 70 80 66',.6)
    return s
add('chedi','Golden chedi, Doi Suthep',_chedi())
add('khaosoi','Khao soi',
 o('M10 50H90Q88 84 50 88Q12 84 10 50Z')+h('M52 50H90Q88 84 50 88Q64 68 52 50Z')+t('M16 60H84M22 70H78',.5)+o('M10 50Q50 40 90 50Q50 60 10 50Z',1.0)
 +t('M22 50Q30 40 38 50Q46 38 54 50Q62 40 70 50Q74 44 80 50M28 52Q36 44 44 54Q52 44 60 54',.7)
 +o('M36 46Q42 32 52 38Q62 32 66 46')+t('M40 42Q48 36 56 42M44 46Q52 40 60 46',.6)+h('M36 46Q42 32 52 38Q62 32 66 46Q50 52 36 46Z','hs')
 +o('M70 40a7 7 0 0 1 12 6 7 7 0 0 1 -12 -6')+t('M76 40V50M72 42L80 48',.5)
 +o('M60 34L90 6')+o('M66 38L96 12')+t('M36 90H64',.6)+t('M30 30Q26 24 30 18M44 28Q40 22 44 16',.6))
add('slowboat','Slow boat on the Mekong',
 o('M2 74H94L82 88H16Z')+h('M2 74H94L82 88H16Z','hh')+o('M12 74V54H80V74')+o('M8 54H84',1.0)+o('M12 54L18 46H74L80 54',1.0)+h('M46 46H74L80 54H46Z','hx')
 +t('M22 54V74M34 54V74M46 54V74M58 54V74M70 54V74',.5)+t('M12 64H80',.5)+ci(28,64,3.2)+ci(52,64,3.2)+ci(66,64,3.2)+t('M88 74V58',.7)+o('M88 58L98 62L88 66',.8)
 +t('M0 94Q12 90 24 94T48 94T72 94T96 94M8 98Q20 95 32 98T56 98T80 98',.5)
 +o('M2 40Q14 22 28 32Q40 18 54 30Q70 20 80 34')+h('M2 40Q14 22 28 32Q40 18 54 30Q70 20 80 34V46H2Z','hv'))
add('namou','Nam Ou cliffs, Nong Khiaw',
 o('M0 94V20Q8 8 20 14L36 38L42 94')+h('M0 94V20Q8 8 20 14L36 38L42 94Z','hx')+t('M12 30L22 42M10 54L26 62M14 76L30 80',.5)
 +o('M58 94L64 34L80 8Q92 8 100 28V94')+h('M64 34L80 8Q92 8 100 28V94H70Z','hd')+t('M74 24L84 36M72 52L90 56',.5)
 +o('M30 78H70')+o('M30 74H70',.9)+t('M36 74V94M46 74V94M56 74V94M64 74V94',.7)+t('M30 74L28 94M70 74L72 94',.7)
 +t('M0 96Q16 92 32 96T64 96T100 96',.5)+o('M44 90Q52 96 60 90')+t('M46 90H58',.5))
add('terraces','Rice terraces, Sapa',
 o('M0 96Q24 72 52 78T100 58V100H0Z',.9)
 +''.join(o('M0 %d Q24 %d 52 %d T100 %d'%(96-k*15,72-k*15+(k%2)*4,78-k*15,58-k*15),1.0)+h('M0 %d Q24 %d 52 %d T100 %d V%d Q76 %d 52 %d T0 %d Z'%(96-k*15,72-k*15+(k%2)*4,78-k*15,58-k*15,66-k*15,68-k*15,82-k*15,100-k*15),'hh') for k in range(5))
 +t('M20 84Q36 80 56 86M36 70Q52 66 70 72M18 56Q38 52 60 58',.5)
 +o('M70 36L78 28L86 36Z',1.0)+t('M72 36V42H84V36',.6)+o('M30 62L34 54L38 62Z',1.0)+t('M34 62V70M30 66H38',.6)+t('M30 62l-3 3',.4))
add('hmong','Hmong embroidered pattern',
 o('M10 10H90V90H10Z')+o('M15 15H85V85H15Z',.8)+h('M10 10H90V15H10ZM10 85H90V90H10ZM10 10H15V90H10ZM85 10H90V90H85Z','hx')
 +o('M50 22L78 50L50 78L22 50Z')+h('M50 22L78 50L50 78Z')+o('M50 34L66 50L50 66L34 50Z',.9)+h('M50 34L66 50L50 66L34 50Z','hs')+ci(50,50,4,.9)+t('M50 22V78M22 50H78',.5)
 +t('M20 20L28 28M80 20L72 28M20 80L28 72M80 80L72 72',.7)+t('M22 30h8M22 34h8M70 30h8M70 34h8M22 66h8M22 70h8M70 66h8M70 70h8',.6)
 +t('M26 18L30 22L34 18L38 22L42 18L46 22L50 18L54 22L58 18L62 22L66 18L70 22L74 18',.6)+t('M26 82L30 78L34 82L38 78L42 82L46 78L50 82L54 78L58 82L62 78L66 82L70 78L74 82',.6))
add('fansipan','Fansipan in cloud',
 o('M0 94L30 48L42 58L62 10L100 94Z')+h('M62 10L100 94H72L62 40Z','hx')+h('M0 94L30 48L38 54L20 94Z','hd')+t('M56 28L64 22L68 32M44 62L52 54M64 52L74 60M30 60L24 74',.6)
 +o('M0 40Q10 32 22 38Q30 26 44 34Q54 28 62 36H0Z',.9)+h('M0 40Q10 32 22 38Q30 26 44 34Q54 28 62 36H0Z','hs')+t('M66 8L92 40',.7)+o('M78 24h6v5h-6z',.9)+t('M4 98H96',.5))
add('switch','Ha Giang loop switchbacks',
 o('M0 96L46 8L100 96Z')+h('M46 8L100 96H62L46 40Z','hx')+h('M0 96L30 46L22 96Z','hd')
 +'<path d="M14 90Q66 80 72 72Q26 66 64 56Q38 50 58 42Q44 36 52 28Q47 22 50 16" fill="none" stroke-width="2.4" opacity=".35"/>'+'<path d="M14 90Q66 80 72 72Q26 66 64 56Q38 50 58 42Q44 36 52 28Q47 22 50 16" fill="none" stroke-width=".7" stroke-dasharray="2.5 2.5"/>'
 +ci(72,72,3.6,1.0,'hx')+o('M69 72L66 66')+t('M30 20Q38 14 48 18M56 14Q66 10 74 16',.6)+t('M4 98H96',.5))
def _bw():
    s=o('M30 98Q32 60 28 30')+o('M52 98Q52 56 54 20')+o('M76 98Q72 60 80 36')
    for (cx,cy) in [(28,26),(23,32),(33,32),(27,38),(54,16),(48,22),(60,22),(53,28),(80,32),(74,38),(86,38),(80,44),(28,32),(54,22),(80,38)]:
        s+=ci(cx,cy,3.4,.9,'hx')
    for (x,y,sd) in [(30,76,-1),(52,68,1),(75,74,1),(31,58,1),(53,48,-1)]:
        s+=o('M%d %d Q%d %d %d %d Q%d %d %d %d Z'%(x,y,x+sd*8,y-10,x+sd*14,y-2,x+sd*8,y+4,x,y),.9)+h('M%d %d Q%d %d %d %d L%d %d Z'%(x,y,x+sd*8,y-10,x+sd*14,y-2,x,y))
    return s+t('M18 98H92',.5)
add('buckwheat','Buckwheat flowers',_bw())
add('jacket','Tailored jacket',
 o('M50 4Q54 4 54 9V14')+o('M54 12Q70 16 88 26L80 32',1.0)+o('M46 12Q30 16 12 26L20 32',1.0)
 +o('M30 24L12 38L18 88H82L88 38L70 24Q60 18 50 18Q40 18 30 24Z')+h('M50 18Q60 18 70 24L88 38L82 88H50Z')+h('M12 38L30 24L26 40L18 88Z','hv')
 +o('M30 24L50 54L70 24')+o('M30 24L42 30L34 44L50 54',1.0)+o('M70 24L58 30L66 44L50 54',1.0)+h('M30 24L42 30L34 44Z','hx')+h('M70 24L58 30L66 44Z','hx')
 +t('M50 54V88M46 54V88',.5)+ci(50,66,2.2,1.0)+ci(50,78,2.2,1.0)+o('M26 68H40V74H26Z',.9)+o('M60 68H74V74H60Z',.9)+t('M28 72H38M62 72H72',.4)+t('M20 86L18 38M80 86L82 38',.4))
add('plane','Aeroplane',
 o('M50 4Q56 4 56 18V40L96 60V70L56 58V80L68 88V95L50 91L32 95V88L44 80V58L4 70V60L44 40V18Q44 4 50 4Z')+h('M50 4Q56 4 56 18V40L96 60V70L56 58V80L68 88V95L50 91Z')+h('M44 40L4 60V70L44 58Z','hv')
 +t('M50 8V90',.5)+ci(24,64,3.6,.9)+ci(76,64,3.6,.9)+t('M47 14V30M53 14V30',.4)+t('M16 62L30 54M84 62L70 54',.4)+t('M42 84H58',.5))

import plates as _PL
for _k,_v in _PL.SK.items(): SK[_k]=_v
BY=[('turtle','eggcoffee','litgate'),('paradise','caveboat','hcmroad'),('pagoda','lantern','bridge'),('pine','crazy'),('moto','fruitboat','coconut'),('angkor','bayon','lotus'),('hammock','coffee','waterfall'),('gloves','orchid','khaosoi'),('slowboat','namou'),('terraces','hmong','fansipan'),('switch','buckwheat'),('jacket','plane')]
import os,base64
REAL={'lotus':'lotus.webp','orchid':'orchid_src.png'}
SK['orchid']=('Moth orchid, Phalaenopsis amabilis','')
PAPER=(251,214,166)
def bake(png_or_webp,paper=None,q=76):
    import io
    from PIL import Image
    im=Image.open(png_or_webp).convert('RGBA'); pr=paper or PAPER
    import numpy as np
    a=np.asarray(im).astype(float); rgb=a[...,:3]
    mn=rgb.min(axis=2)
    wgt=np.clip((mn-170)/60.,0,1)[...,None]**1.5
    f=np.array([c/255*1.03 for c in pr])
    rgb=rgb*(1-wgt)+rgb*f*wgt
    a[...,:3]=np.clip(rgb,0,255)
    im=Image.fromarray(a.astype('uint8'),'RGBA')
    bio=io.BytesIO(); im.save(bio,'WEBP',quality=q,method=6); return 'data:image/webp;base64,'+base64.b64encode(bio.getvalue()).decode()
def _real(k):
    d=os.path.join(os.path.dirname(os.path.abspath(__file__)),'img')
    if k=='orchid': return bake(d+'/orchid_src.png')
    return 'data:image/webp;base64,'+base64.b64encode(open(d+'/'+REAL[k],'rb').read()).decode()
def render(ch,k,side,w,rot,m,dx,dy,idx):
    subj,body=SK[k]
    if k in REAL:
        return ('<figure class="mg %s sk real" data-slot="c%d-%d" style="width:%dpx;rotate:%ddeg;margin:%s;--dx:%dpx;--dy:%dpx"><img src="%s" alt="%s" style="width:100%%;height:auto;display:block"></figure>')%(side,ch+1,idx+1,w,rot,m,dx,dy,_real(k),subj)
    return ('<figure class="mg %s sk" data-slot="c%d-%d" style="width:%dpx;rotate:%ddeg;margin:%s;--dx:%dpx;--dy:%dpx">'
            '<svg viewBox="0 0 100 100" role="img" aria-label="%s" fill="none" stroke="#3b3734" stroke-linecap="round" stroke-linejoin="round">%s</svg></figure>')%(side,ch+1,idx+1,w,rot,m,dx,dy,subj,body)
