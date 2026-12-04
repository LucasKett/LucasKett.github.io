# Builds the StPageFlip prototype (SEA/flip/) from the built page. usage: python make_flip.py <built dir> <out dir>
import re,sys,os,shutil
src,out=sys.argv[1],sys.argv[2]
h=open(os.path.join(src,'index.html')).read()
os.makedirs(out,exist_ok=True)
if os.path.exists(out+'/assets'): shutil.rmtree(out+'/assets')
shutil.copytree(src+'/assets',out+'/assets')
h=re.sub(r'<i class="tg" id="p\d+"></i>','',h)
h=re.sub(r'<a class="dog [^>]*></a>','',h)
h=re.sub(r'<script[^>]*>.*?</script>','',h,flags=re.S)
h=re.sub(r'<script[^>]*></script>','',h)
dock=re.search(r'<div class="dock">.*?</div>',h,flags=re.S).group(0)
h=h.replace(dock,'')
pgs=re.findall(r'<div class="pg" id="pg(\d+)">(.*?)</div>(?=\n<div class="pg"|\n*</main>)',h,flags=re.S)
body_start=h.index('<main class="book">'); body_end=h.index('</main>')+7
n=len(re.findall(r'<div class="pg" id="pg\d+"[^>]*>',h))
inner=h[body_start+len('<main class="book">'):h.index('</main>')]
inner=re.sub(r'<div class="pg" id="pg(\d+)"[^>]*>',lambda m:'<div class="page" data-density="%s" id="pg%s">'%('hard' if m.group(1)=='1' else 'soft',m.group(1)),inner)
css='''<style>
html,body{height:100%;margin:0;overflow:hidden;background:#241a12}
#flip{position:fixed;inset:0}
.page{background:#e9d3ac;overflow:hidden}
.page .leaf{height:100%!important;width:100%!important;transform:none!important;animation:none!important;filter:none!important;position:relative;overflow-y:auto;overflow-x:hidden;-webkit-overflow-scrolling:touch}
.mbtn,.mzoom{display:none!important}.page .leaf .in{padding-bottom:72px}
.fdock{position:fixed;left:0;right:0;bottom:max(10px,env(safe-area-inset-bottom));display:flex;justify-content:center;gap:10px;z-index:50;pointer-events:none}
.fdock a{pointer-events:auto;font:600 15px Georgia,serif;font-variant:small-caps;letter-spacing:.06em;color:#2b2118;background:#ead6ad;border:1.5px solid #3b3128;padding:9px 16px;text-decoration:none}
</style>'''
dockhtml='<div class="fdock"><a href="#p2">Route</a><a href="#p3">Map</a><a href="#p4">Today</a></div>'
js='''<script src="https://cdn.jsdelivr.net/npm/page-flip@2.0.7/dist/js/page-flip.browser.js"></script>
<script>
(function(){
var el=document.getElementById('flip');
if(!window.St){el.insertAdjacentHTML('afterbegin','<p style="color:#fff;padding:20px;font:16px Georgia">The page-turn library did not load.</p>');return}
var pf=new St.PageFlip(el,{width:390,height:780,size:'stretch',minWidth:280,maxWidth:700,minHeight:480,maxHeight:1500,showCover:true,usePortrait:true,startPage:0,
 flippingTime:650,maxShadowOpacity:.55,drawShadow:true,mobileScrollSupport:true,swipeDistance:25,clickEventForward:true,useMouseEvents:true,autoSize:true});
pf.loadFromHTML(el.querySelectorAll('.page'));
function go(n){pf.flip(n-1)}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href^="#p"]');if(!a)return;var m=/^#p(\\d+)$/.exec(a.getAttribute('href'));if(!m)return;e.preventDefault();e.stopPropagation();go(+m[1])},true);
})();
</script>'''
h=h[:body_start]+'<div id="flip">'+inner+'</div>'+dockhtml+h[body_end:]
h=h.replace('</head>',css+'</head>',1).replace('</body>',js+'</body>',1)
h=h.replace('<title>','<title>[Page-turn prototype] ',1)
open(out+'/index.html','w').write(h)
print('flip',len(h),'pages',n)
