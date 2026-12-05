"""Builds index.html. Edit the text here, then run: python3 build.py"""
import html,hashlib
OFFICE='Technoport<br>9, avenue des Hauts-Fourneaux<br>L-4362 Esch-sur-Alzette, Luxembourg'
MAP='https://www.google.com/maps/search/?api=1&amp;query=Technoport+9+avenue+des+Hauts-Fourneaux+Esch-sur-Alzette'
EMAIL='hello@belvaldigital.lu'  # TODO: confirm the real address
e=html.escape
def btn(n,cat,label='Add to order',cls=''):
    return f'<button class="add {cls}" type="button" aria-pressed="false" data-k="{e(cat+": "+n,True)}" data-label="{label}" aria-label="{label}: {e(n,True)}">{label}</button>'
CALL='<a class="btn {}" href="#order" data-pick="Discovery call">Book a Discovery Call</a>'
PK=[('Digital Starter','Get online quickly.','web',['Landing page or simple website','Basic branding','Responsive design','Basic SEO'],'Target: about one week'),
('Business Presence','Look professional and easy to find.','branding',['Business website','Brand identity','Professional photography','Google Business Profile'],'Timeline agreed with you'),
('Digital Growth','Turn visitors into customers.','visibility',['Website','SEO','Paid advertising','Conversion tracking','Social media content'],'Timeline agreed with you'),
('Complete Brand Experience','Your whole brand, made by one team.','content',['Branding','Website','Professional photography','Video','Social media content','SEO','Advertising'],'Timeline agreed with you')]
CMP=[('Website','Simple','Business','Yes','Yes'),('Branding','Basic','Full identity','','Yes'),('SEO','Basic','','Yes','Yes'),('Google Business Profile','','Yes','',''),('Photography','','Yes','','Yes'),('Video','','','','Yes'),('Social media content','','','Yes','Yes'),('Advertising','','','Yes','Yes'),('Conversion tracking','','','Yes','')]
def add(n,cat):
    k=e(f'{cat}: {n}',True)
    return f'<button class="add" type="button" aria-pressed="false" data-k="{k}" aria-label="Add {e(n,True)}">Add to order</button>'
LOGO='''<svg viewBox="0 0 48 48" fill="none" aria-hidden="true"><defs><linearGradient id="g1" x1="8" y1="6" x2="14" y2="42" gradientUnits="userSpaceOnUse"><stop stop-color="#2a8cff"/><stop offset="1" stop-color="#7a35ff"/></linearGradient><linearGradient id="g2" x1="12" y1="8" x2="40" y2="22" gradientUnits="userSpaceOnUse"><stop stop-color="#7a35ff"/><stop offset="1" stop-color="#ff3fa4"/></linearGradient><linearGradient id="g3" x1="12" y1="40" x2="42" y2="26" gradientUnits="userSpaceOnUse"><stop stop-color="#ff2a6d"/><stop offset="1" stop-color="#ffab4a"/></linearGradient></defs><path d="M14 40h14.5a8.5 8.5 0 0 0 0-17H20" stroke="url(#g3)" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M12 8h14a7.5 7.5 0 0 1 0 15h-6" stroke="url(#g2)" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M11 8v32" stroke="url(#g1)" stroke-width="8" stroke-linecap="round"/></svg>'''
logo=f'<a class="logo" href="#top">{LOGO}<span>BELVAL DIGITAL</span></a>'
SITES=[('Landing page','One page with one goal: a sale, a sign-up or a call.',['One long page','Sign-up form','Ready for ads'],'landing'),('Small business website','For a shop, restaurant, salon or local company.',['Up to eight pages','News or menu','Google setup'],'shop'),('CV and portfolio website','Your work and experience in one link.',['Project gallery','CV to download','Contact button'],'cv'),('Conference website','Everything guests need before and during your event.',['Schedule and speakers','Tickets','Partner pages'],'conf'),('Services website','A clear page for each service.',['A page per service','Request form','Reviews and questions'],'services')]
WEB=[('Website redesign','A fresh look for the site you have.'),('Multilingual Website Creation','Your site in the languages your clients speak.'),('Online Booking & Lead Generation','Let people book or ask for a quote online.'),('Website Analytics & Conversion Tracking','See where your visitors and clients come from.'),('Website Hosting & Maintenance','We keep your site online and up to date.')]
VIS=[('SEO','Help people find you on Google.'),('Local SEO & Google Business Profile','Show up on Google Maps and in local searches.'),('GEO / AI Search Visibility','Help AI tools like ChatGPT find and mention you.'),('Google Ads','Show up when people search for what you sell.'),('Meta Ads','Ads on Facebook and Instagram.'),('LinkedIn Ads','Reach companies and professionals.'),('TikTok Ads','Short video ads for a younger audience.'),('Email Marketing & Automation','Newsletters and emails that send themselves.'),('Articles in local media and newspapers','We write your story and pitch it to the local press.')]
VID=[('Professional video','A film about your company, product or team.'),('Event video','The best moments of your event, filmed and edited.'),('Social media content','Posts, photos and captions for your pages.'),('Short social videos','Short vertical videos for your pages.'),('Motion design','Moving graphics that explain your idea.'),('Professional photoshoot','Portraits, products and food.'),('Studio photoshoot','Photos in a fully equipped studio.'),('Photoshoot at your company','We come to you with our professional equipment.')]
BR=[('Logo','A mark people recognise, in every format you need.'),('Brand identity','Logo, colours, fonts and simple rules for using them.'),('Print and digital design','Business cards, flyers, signs and social templates.')]
PH=[('Portrait photography','Portraits for people, teams and artists.'),('Event photography','Conferences, parties and company events.'),('Aerial photography','Buildings, places and events seen from above.'),('Architecture photography','Buildings, interiors and construction sites.'),('Movie photography','Still photos on a film set.'),('Advertising photography','Images for campaigns, products and brands.')]

WK='redesign lang booking analytics hosting'.split();BK='logo identity print'.split();PKK='p1 p2 p3 p4'.split()
VK='seo local geo gads meta linkedin tiktok email press'.split();DK='film evideo socialc reel motion shoot studiop company'.split();HK='portrait pevent aerial arch movie pads'.split()
assert (len(WEB),len(VIS),len(VID),len(PH))==(5,9,8,6),(len(WEB),len(VIS),len(VID),len(PH))

def im(k,alt='',w=900,h=675,cls='',eager=False): return f'<img class="{cls}" src="assets/img/p/{k}.webp" alt="{e(alt,True)}" width="{w}" height="{h}" '+('fetchpriority="high">' if eager else 'loading="lazy" decoding="async">')
_n=0
def kick(t):
    global _n;_n+=1;return f'<p class="kick"><b>{_n:02d}</b>BELVAL DIGITAL <i>/</i> {t}</p>'
def head(k,t,p,x=''): return f'<div class="head rv {x}"><div class="ln"></div><div>{kick(k)}<h2>{t}</h2></div><p class="lead">{p}</p></div>'
AR='<svg class="ar" viewBox="0 0 20 20" aria-hidden="true"><path d="M3 10h13M11 5l5 5-5 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>'
CK='<svg class="ck" viewBox="0 0 20 20" aria-hidden="true"><circle cx="10" cy="10" r="10" fill="currentColor"/><path d="M5.5 10.3l3 3 6-6.4" fill="none" stroke="var(--on)" stroke-width="2"/></svg>'
_l=0
def letters(t,cls):
    global _l;o=[]
    for w in t.split():
        c=''
        for ch in w: c+=f'<span style="--i:{_l}">{ch}</span>';_l+=1
        o.append(f'<span class="wd">{c}</span>')
    return f'<span class="l {cls}" aria-hidden="true">{" ".join(o)}</span>'
def wheel(ps):
    o=''
    for t,c in ps:
        i=0;ws=[]
        for w in t.split():
            x=''
            for ch in w: x+=f'<span style="--i:{i}">{ch}</span>';i+=1
            ws.append(f'<span class="wd">{x}</span>')
        o+=f'<span class="wph {c}">{" ".join(ws)}</span>'
    return f'<span class="l l2 wheel" aria-hidden="true">{o}</span>'
chips=lambda l:'<ul class="chips">'+''.join(f'<li>{x}</li>' for x in l)+'</ul>'
CATS=[('cweb','websites','Websites','A clear site that brings you clients.',['Landing pages','Business sites','Conferences','Portfolios','Online booking'],'A laptop lit in blue, violet and orange'),
('cbrand','branding','Branding','One look everywhere.',['Logo','Brand identity','Print and digital'],'A fan of colour samples'),
('cvis','visibility','Visibility','Be found on Google, social media and AI search.',['SEO','Google Ads','Meta Ads','AI search','Local press'],'An eye in pink and blue light'),
('cvid','video','Video and content','Films and posts people want to watch.',['Company films','Events','Short videos','Motion design'],'A cinema camera in neon light'),
('cpho','photo','Photography','Portraits, events, products and places.',['Portraits','Events','Architecture','Aerial','Advertising'],'A camera in violet light')]
cats=''.join(f'<a class="cat c{i} rv" href="#{h}"><figure>{im(k,alt)}</figure><div class="ci"><h3>{n}</h3><p>{d}</p>{chips(c)}<span class="ex">Explore {AR}</span></div></a>' for i,(k,h,n,d,c,alt) in enumerate(CATS))
total=len(SITES)+len(WEB)+len(BR)+len(VIS)+len(VID)+len(PH)
nums=''.join(f'<div class="num rv"><p><b data-n="{n}">{n}</b><span>{u}</span></p><p>{t}</p></div>' for n,u,t in [(1,'week','our target for a standard website'),(4,'packages','ready to order'),(total,'services','to order one by one'),(30,'+ years','of experience behind our camera')])
packs=''.join(f'<article class="pack rv"><figure>{im(k)}</figure><div class="body"><h3>{n}</h3><p>{t}</p><ul>{"".join(f"<li>{CK}{x}</li>" for x in l)}</ul><p class="time">{w}</p>{btn(n,"Package","Choose package","full")}<a class="call" href="#order" data-pick="Discovery call">Book a Discovery Call</a></div></article>' for (n,t,_,l,w),k in zip(PK,PKK))
table='<details class="cmp"><summary>Compare the four packages</summary><div><table><thead><tr><td></td>'+''.join(f'<th scope="col">{p[0]}</th>' for p in PK)+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{x[0]}</th>'+''.join(f'<td>{"✓" if v=="Yes" else v or "–"}</td>' for v in x[1:])+'</tr>' for x in CMP)+'</tbody></table></div><div class="cmpm">'+''.join(f'<div><h4>{p[0]}</h4><ul>'+''.join(f'<li>{CK}{x[0]}'+('' if x[k+1]=='Yes' else f' <em>{x[k+1]}</em>')+'</li>' for x in CMP if x[k+1])+'</ul></div>' for k,p in enumerate(PK))+'</div></details>'
steps=''.join(f'<li><b>{i+1:02d}</b><span><strong>{t}</strong> {d}</span></li>' for i,(t,d) in enumerate([('Call','We talk about what you need.'),('Plan','You get a clear scope, price and date.'),('Build','We create, you review.'),('Launch','Your business goes online.')]))
def over(n,d,k,cat,w,h,cls): return f'<article class="over {cls} rv">{im(k,"",w,h)}<div><h3>{e(n)}</h3><p>{e(d)}</p>{btn(n,cat,cls="glass")}</div></article>'
brand=''.join(over(n,d,k,'Branding',720,960,'') for (n,d),k in zip(BR,BK))
sites=''.join(f'<article class="site s{i} rv"><figure>{im(k)}</figure><div class="ci"><h3>{n}</h3><p>{d}</p>{chips(l)}{btn(n,"Website",cls="glass")}</div></article>' for i,(n,d,l,k) in enumerate(SITES))
extras=''.join(f'<article class="mini rv"><figure>{im(k,"",560,420)}</figure><h3>{e(n)}</h3><p>{e(d)}</p>{btn(n,"Web")}</article>' for (n,d),k in zip(WEB,WK))
stage=''.join(f'<div class="pane{" on" if i==0 else ""}">{im(k)}</div>' for i,k in enumerate(VK))
vis=''.join(f'<li class="vrow{" on" if i==0 else ""}" data-i="{i}"><div class="vart">{im(VK[i])}</div><div><h3>{e(n)}</h3><p>{e(d)}</p></div>{btn(n,"Visibility")}</li>' for i,(n,d) in enumerate(VIS))
vids=''.join(over(n,d,k,'Video and content',720,960,'reel') for (n,d),k in zip(VID,DK))
import json
JP=json.load(open('assets/img/jp/sizes.json'))
strips=''.join(f'<article class="strip" tabindex="0" data-g="{k}">{im(k,"",720,960)}<h3>{n.replace(" photography","")}</h3><div class="in"><p>{e(d)}</p><span class="gl">See the gallery {AR}</span>{btn(n,"Photography",cls="glass")}</div></article>' for (n,d),k in zip(PH,HK))
gals='<div class="pgal" id="pgal" hidden><div class="ghd"><p class="caps" id="gcap"></p><div class="gnav"><button type="button" class="gp" aria-label="Scroll left">&larr;</button><button type="button" class="gn" aria-label="Scroll right">&rarr;</button></div></div>'+''.join(f'<div class="gal" data-g="{k}" data-t="{n.replace(" photography","")}" hidden>'+''.join(f'<button type="button" class="gi" data-l="assets/img/jp/{k}-{j}-l.webp" data-w="{w}" data-h="{h}" aria-label="Open photo {j+1}"><img data-src="assets/img/jp/{k}-{j}.webp" alt="{n.replace(" photography","")} photo by Jean-Paul Kieffer" width="480" height="480" loading="lazy"></button>' for j,(w,h) in enumerate(JP[k]))+'</div>' for (n,d),k in zip(PH,HK))+'</div><dialog id="lb" aria-label="Photo"><img alt=""><button type="button" class="lx" aria-label="Close">&times;</button><button type="button" class="lp" aria-label="Previous">&larr;</button><button type="button" class="ln2" aria-label="Next">&rarr;</button></dialog>'

mq=''.join(f'<span>{x}</span>' for x in ['Branding','Websites','SEO','Google Ads','Meta Ads','TikTok Ads','AI search','Video','Photography','Motion design','Local press'])
def sv(k,c,alt): return f'<figure class="ph {c} vid"><video muted loop playsinline preload="none" width="640" height="640" poster="assets/img/studio-v{k}.webp" aria-label="{alt}"><source src="assets/studio-{k}.mp4" type="video/mp4"></video></figure>'
def sp(src,c,alt,w,h): return f'<figure class="ph {c}"><img src="assets/img/{src}.webp" alt="{alt}" width="{w}" height="{h}" loading="lazy"></figure>'
photos=sp('studio-r2','f0','Modern studio building with a dark facade',1100,483)+sv('a','f1','Behind the scenes of a fashion shoot in the studio')+sv('b','f2','Photos shown on a laptop during a group shoot')+sp('studio-r1','f3','Yoga shoot in the studio with the photos on a laptop',900,900)+sp('studio-5','f4','Leica camera and lens',720,497)+sp('studio-6','f5','Two Canon cameras on tripods',720,497)
FAQ=[('Is every website ready in one week?','One week is our target for a standard website with a clear scope. Larger sites need more time. We agree on the date before we start.'),('Can I order only one service?','Yes. Add any service to your order. Packages cost less than the same services booked one by one.'),('Can my website be in several languages?','Yes. Tell us which languages your clients speak.'),('Do you come to our office?','Yes. We bring our equipment to your company or event. You can also come to the studio.'),('How do I start?','Book a Discovery Call. Tell us what you need and we will send you a quote.')]
faq=''.join(f'<details class="rv"><summary>{q}<i></i></summary><p>{a}</p></details>' for q,a in FAQ)
V=lambda f:hashlib.md5(open(f,'rb').read()).hexdigest()[:6]
CTA=f'<a class="btn {{}}" href="#order" data-pick="Discovery call">Book a Discovery Call {AR}</a>'
fl=LOGO
for x in '123': fl=fl.replace('g'+x,'h'+x)
NAV=[('services','Services'),('packages','Packages'),('work','Portfolio'),('studio','Studio'),('faq','FAQ')]
k1=head('SERVICES','Everything your business needs online.','We are a fast, creative digital studio powered by AI, for small businesses, startups and independent professionals in Luxembourg.')
k2=kick('PACKAGES');
k4=head('BRANDING','Look like one company everywhere.','From your website to your business card.')
k5=head('WEB','Choose your website.','Standard sites with a clear scope take about a week. Larger sites need more time.')
k6=head('PORTFOLIO','Our work.','Websites we are proud of.')
WORK=[('byborg','Byborg Enterprises','Online entertainment','A company with a story.','Company website with cinematic visuals and one guided story from top to bottom.',['Company website','Motion'],'www.byborgenterprises.com','https://www.byborgenterprises.com/',('#141a3c','#c2352f'),(800,773)),
('cyberr','Cyberr','Cyber and tech network','A network made for tech.','Website for a professional network where tech people meet, learn and find work.',['Website','Online community'],'cyberr.ai','https://cyberr.ai/',('#17102f','#5b2fd0'),(1200,1160)),
('devfest','DevFest Luxembourg','Tech conference','One page for the whole event.','Conference website with the schedule, speakers, partners and tickets in one place.',['Conference website','Tickets'],'DevFest Luxembourg 2027','',('#0d2a4f','#2f7bea'),(1200,1078))]
works=''.join(f'<article class="pj" style="--k:{i};--a:{c[0]};--b:{c[1]}"><div class="pt"><p class="pn0"><i></i><b>{i+1:02d}</b> / {len(WORK):02d}</p><p class="caps">{n} <i>/</i> {f}</p><h3>{t}</h3><p>{d}</p>{chips(l)}'+(f'<a class="btn iv" href="{u}" target="_blank" rel="noopener">View the project {AR}</a>' if u else '')+f'</div><div class="pv"><div class="mon"><p><i></i><i></i><i></i><span>{dom}</span></p><img src="assets/img/w/{k}.webp" alt="{n} website on a computer" width="{z[0]}" height="{z[1]}" loading="lazy"></div><div class="tel"><img src="assets/img/w/{k}-m.webp" alt="{n} website on a phone" width="440" height="960" loading="lazy"></div></div><span class="sh"></span></article>' for i,(k,n,f,t,d,l,dom,u,c,z) in enumerate(WORK))
k7=head('VISIBILITY','Be seen by the right people.','Choose one service or combine several.')
k8=head('VIDEO AND CONTENT','Stories people watch.','We film and photograph in the studio, at your event or in your office.')
k9=head('PHOTOGRAPHY','Photo packages.','Our photographer is Jean-Paul Kieffer. He has more than 30 years of experience and works in his own studio in Luxembourg.')
k10=kick('STUDIO');k11=head('INSIDE THE STUDIO','Bright, large and ready.','White walls and professional equipment.')
k12=kick('FAQ');k13=kick('CONTACT')
H=f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>BELVAL DIGITAL | Your Business Online. In Just One Week.</title>
<meta name="description" content="Fast, creative, AI-driven digital studio for small businesses, startups and independent professionals in Luxembourg.">
<meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#05070d"><link rel="icon" href="assets/logo.svg" type="image/svg+xml"><link rel="preload" as="font" type="font/woff2" crossorigin href="assets/fonts/manrope.woff2"><link rel="stylesheet" href="styles.css?{V('styles.css')}"><script>document.documentElement.className='js'</script></head><body id="top">
<header><div class="wrap bar0"><a class="logo" href="#top">{LOGO}<span>BELVAL DIGITAL</span></a><nav id="nav" aria-label="Main">{''.join(f'<a href="#{i}">{t}</a>' for i,t in NAV)}<a class="btn bl mcall" href="#order" data-pick="Discovery call">Book a Discovery Call</a></nav><a class="btn iv" href="#order" data-pick="Discovery call">Book a call {AR}</a><button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span></button></div></header>
<main>
<section class="hero" id="hero"><canvas id="silk" aria-hidden="true"></canvas><div class="veil"></div><div class="wrap hin"><p class="caps">Belval Digital <i>/</i> Digital studio <i>/</i> Luxembourg</p>
<h1 aria-label="Your Business Online. In Just One Week.">{letters('Your Business','l1')}{wheel([('Online.','a'),('In Just One Week.','wk'),('On Google.','s'),('On social media.','s'),('On video.','s'),('In AI search.','s')])}</h1>
<div class="hlow"><div><p class="lead">From concept to a professional digital presence, powered by AI and creative thinking.</p><div class="row">{CTA.format('iv')}<a class="btn out" href="#packages">See the packages</a></div></div>
<div class="gcard" id="gcard"><span class="tag">FAST / CREATIVE / VISIBLE</span><div class="gv"><video id="gv" muted loop playsinline preload="none" width="640" height="784" poster="assets/img/glass.webp" aria-label="A hand holding a block of glass with the Belval Digital logo inside"><source src="assets/glass.mp4" type="video/mp4"></video></div><div class="stat"><b>1</b><span>week: our target for standard websites with a clear scope</span></div></div></div></div>
<div class="wrap hfoot"><span class="scr caps"><i></i>Scroll down</span><ul><li>Websites and branding</li><li>Google and AI search</li><li>Photo and video studio</li><li>Technoport, Belval</li></ul></div></section>
<section id="services"><div class="wrap">{k1}</div><div class="mq" aria-hidden="true"><div>{mq}{mq}</div></div><div class="wrap"><div class="cats">{cats}</div><div class="how rv"><p class="caps">How it works</p><ol>{steps}</ol></div></div></section>
<section id="packages" class="blue"><div class="wrap"><div class="two"><div class="rv lined"><div class="ln"></div>{k2}<h2>Four packages. One team.</h2><p class="lead">Each bundle costs less than the same services booked one by one.</p><ul class="cks"><li>{CK}Clear list of what you get</li><li>{CK}You can add any other service</li><li>{CK}One contact from start to finish</li></ul><div class="row">{CTA.format('iv')}<a class="tl" href="#compare">Compare packages {AR}</a></div></div><div class="nums">{nums}</div></div><div class="packs">{packs}</div><div id="compare">{table}</div></div></section>
<section id="branding" class="night"><div class="wrap">{k4}<div class="three">{brand}</div></div></section>
<section id="websites"><div class="wrap">{k5}<div class="bento">{sites}</div><h3 class="sub">Add to your website</h3><div class="minis">{extras}</div></div></section>
<section id="work" class="ivory"><div class="wrap">{k6}<div class="stack">{works}</div></div></section>
<section id="visibility"><div class="wrap">{k7}<div class="vgrid"><div class="stage" aria-hidden="true">{stage}</div><ul class="vlist">{vis}</ul></div></div></section>
<section id="video" class="night"><div class="wrap">{k8}</div><div class="reels" tabindex="0" role="region" aria-label="Video and content services">{vids}</div></section>
<section id="photo"><div class="wrap">{k9}<div class="strips">{strips}</div>{gals}</div></section>
<section id="studio" class="studio"><div class="sbg" aria-hidden="true"><canvas id="stars"></canvas><img class="pn n1" alt="" data-src="assets/img/planet1.webp"><img class="pn n2" alt="" data-src="assets/img/planet2.webp"><img class="pn n3" alt="" data-src="assets/img/planet3.webp"><img class="pn n4" alt="" data-src="assets/img/planet4.webp"></div><div class="wrap"><div class="txt">{k10}<h2>A fully equipped photo and video studio</h2><p class="lead">A large white studio with professional cameras and lights. Come for portraits, product photos or video.</p><a class="btn iv" href="#order" data-pick="Studio: Studio session">Book the studio {AR}</a></div></div><canvas id="cam" role="img" aria-label="3D camera that turns towards your cursor"></canvas></section>
<section><div class="wrap">{k11}<div class="photos">{photos}</div><div class="gear"><div><h3>Leica and Canon</h3><p>Professional cameras and lenses.</p></div><div><h3>Large white space</h3><p>Room for teams and products.</p></div><div><h3>Studio lighting</h3><p>Soft or dramatic, set up for you.</p></div><div><h3>Laptop on set</h3><p>See your photos during the shoot.</p></div></div></div></section>
<section id="faq" class="ivory"><div class="wrap two top"><div class="rv lined"><div class="ln"></div>{k12}<h2>Good to know.</h2></div><div class="faq">{faq}</div></div></section>
<section id="order" class="blue"><div class="wrap two top"><div class="rv lined"><div class="ln"></div>{k13}<h2>Book a Discovery Call.</h2><p class="lead">Tell us what you need and when you can talk. We will reply with a time and a quote.</p><a class="mail" href="mailto:{EMAIL}">{EMAIL}</a><div class="office"><p class="caps">Our office</p><address>{OFFICE}</address><a class="tl" href="{MAP}" target="_blank" rel="noopener">Open in Google Maps {AR}</a></div></div>
<form id="f"><div><strong>Your order</strong><div class="picked" id="picked" aria-live="polite"></div></div><label>Name<input name="name" autocomplete="name" required></label><label>Email<input name="email" type="email" autocomplete="email" inputmode="email" required></label><label>Your project<textarea name="msg"></textarea></label><button class="btn bl">Write the email {AR}</button><small>This opens your email app with the message ready to send.</small></form></div></section>
</main>
<footer><div class="wrap"><div class="ftop"><div class="fbig"><a class="fmark" href="#top">{LOGO}<span>Belval<br>Digital</span></a><i></i><p>Your business online<b>.</b></p></div><div class="fcols"><div><h4>Services</h4><a href="#websites">Websites</a><a href="#branding">Branding</a><a href="#visibility">Google and AI search</a><a href="#video">Video and content</a><a href="#photo">Photography</a></div><div><h4>Packages</h4><a href="#packages">All packages</a><a href="#compare">Compare</a><a href="#order">Your order</a></div><div><h4>Studio</h4><a href="#studio">Photo studio</a><a href="#photo">Our photographer</a></div><div><h4>Agency</h4><a href="#work">Portfolio</a><a href="#faq">FAQ</a><a href="#order">Contact</a></div></div></div><div class="frow"><div><h4>Write to us</h4><a href="mailto:{EMAIL}"><b>{EMAIL}</b></a></div><div><h4>Find us</h4><a href="{MAP}" target="_blank" rel="noopener">Technoport<br>9 avenue des Hauts-Fourneaux<br>L-4362 Esch-sur-Alzette</a></div><div><h4>Talk to us</h4><a href="#order" data-pick="Discovery call">Book a Discovery Call {AR}</a></div></div><div class="fbot caps"><span>Belval Digital / 2026 / Luxembourg</span><a href="#top">Back to top</a></div></div></footer>
<div class="bar" id="bar"><span id="n"></span><a class="btn iv" href="#order">Order</a></div>
<script src="app.js?{V('app.js')}" data-cam="./camera.js?{V('camera.js')}" data-mail="{EMAIL}" defer></script></body></html>"""
open('index.html','w').write(H);open('assets/logo.svg','w').write(LOGO.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" '))
