"""Builds index.html. Edit the text here, then run: python3 build.py"""
import html,hashlib
OFFICE='Technoport<br>9, avenue des Hauts-Fourneaux<br>L-4362 Esch-sur-Alzette, Luxembourg'
MAP='https://www.google.com/maps/search/?api=1&amp;query=Technoport+9+avenue+des+Hauts-Fourneaux+Esch-sur-Alzette'
# phone country codes: Luxembourg is preselected, neighbours next, then A to Z
_CC='LU Luxembourg 352|BE Belgium 32|FR France 33|DE Germany 49|AT Austria 43|BG Bulgaria 359|HR Croatia 385|CY Cyprus 357|CZ Czechia 420|DK Denmark 45|EE Estonia 372|FI Finland 358|GR Greece 30|HU Hungary 36|IS Iceland 354|IE Ireland 353|IT Italy 39|LV Latvia 371|LI Liechtenstein 423|LT Lithuania 370|MT Malta 356|MC Monaco 377|NL Netherlands 31|NO Norway 47|PL Poland 48|PT Portugal 351|RO Romania 40|RS Serbia 381|SK Slovakia 421|SI Slovenia 386|ES Spain 34|SE Sweden 46|CH Switzerland 41|TR Turkey 90|UA Ukraine 380|AE United Arab Emirates 971|GB United Kingdom 44|US United States, Canada 1'
def _cco(i,x):
    iso,r=x.split(' ',1);n,c=r.rsplit(' ',1);f=''.join(chr(127397+ord(l)) for l in iso)
    return f'<option value="+{c}" data-f="{f}"{" selected" if i==0 else ""}>{f} {n} +{c}</option>'
CCS=''.join(_cco(i,x) for i,x in enumerate(_CC.split('|')))
PHONE='''<div class="fld"><label for="ph"><span>Phone <em>(optional)</em></span></label><div class="phone"><span class="pcc"><span class="pshow" aria-hidden="true"></span><svg viewBox="0 0 12 12" aria-hidden="true"><path d="M2.5 4.5 6 8l3.5-3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg><select name="cc" aria-label="Country code">'''+CCS+'''</select></span><input id="ph" name="phone" type="tel" autocomplete="tel" inputmode="tel" placeholder="621 000 000" aria-describedby="phn"></div><small class="phn" id="phn">Add your phone number and we will call you.</small></div>'''

EMAIL='hello@belvaldigital.lu'
# Formspree form id: requests go to the owner's inbox without the address being on the site
FORMSPREE='xwlbndkn'
SLOT='<fieldset class="slots" data-slots><legend>Pick a time for a 30-minute call <em>(optional)</em></legend><div class="sdays" role="group" aria-label="Day"></div><div class="stimes" role="group" aria-label="Time" hidden></div><p class="snote" aria-live="polite">Luxembourg time. We confirm by email with a video call link.</p><input type="hidden" name="slot"></fieldset>'
e=html.escape
def btn(n,cat,label='Add to order',cls=''):
    return f'<button class="add {cls}" type="button" aria-pressed="false" data-k="{e(cat+": "+n,True)}" data-label="{label}" aria-label="{label}: {e(n,True)}">{label}</button>'
CALL='<a class="btn {}" href="#order" data-pick="Discovery call">Book a Discovery Call</a>'
PK=[('Digital Starter','Get online quickly.','web',['Landing page or simple website','Basic branding','Responsive design','Basic SEO'],'Target: about one week'),
('Business Presence','Look professional and easy to find.','branding',['Business website','Brand identity','Professional photography','Google Business Profile'],'Timeline agreed with you'),
('Digital Growth','Turn visitors into customers.','visibility',['Website','SEO','Paid advertising','Conversion tracking','Social media content'],'Timeline agreed with you'),
('Full Brand Experience','Your whole brand, made by one team.','content',['Branding','Website','Professional photography','Video','Social media content','SEO','Advertising'],'Timeline agreed with you')]
CMP=[('Website','Simple','Business','Yes','Yes'),('Branding','Basic','Full identity','','Yes'),('SEO','Basic','','Yes','Yes'),('Google Business Profile','','Yes','',''),('Photography','','Yes','','Yes'),('Video','','','','Yes'),('Social media content','','','Yes','Yes'),('Advertising','','','Yes','Yes'),('Conversion tracking','','','Yes','')]
def add(n,cat):
    k=e(f'{cat}: {n}',True)
    return f'<button class="add" type="button" aria-pressed="false" data-k="{k}" aria-label="Add {e(n,True)}">Add to order</button>'
LOGO='''<svg viewBox="0 0 48 48" fill="none" aria-hidden="true"><defs><linearGradient id="g1" x1="8" y1="6" x2="14" y2="42" gradientUnits="userSpaceOnUse"><stop stop-color="#2a8cff"/><stop offset="1" stop-color="#7a35ff"/></linearGradient><linearGradient id="g2" x1="12" y1="8" x2="40" y2="22" gradientUnits="userSpaceOnUse"><stop stop-color="#7a35ff"/><stop offset="1" stop-color="#ff3fa4"/></linearGradient><linearGradient id="g3" x1="12" y1="40" x2="42" y2="26" gradientUnits="userSpaceOnUse"><stop stop-color="#ff2a6d"/><stop offset="1" stop-color="#ffab4a"/></linearGradient></defs><path d="M14 40h14.5a8.5 8.5 0 0 0 0-17H20" stroke="url(#g3)" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M12 8h14a7.5 7.5 0 0 1 0 15h-6" stroke="url(#g2)" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/><path d="M11 8v32" stroke="url(#g1)" stroke-width="8" stroke-linecap="round"/></svg>'''
logo=f'<a class="logo" href="#top">{LOGO}<span>BELVAL DIGITAL</span></a>'
SITES=[('Landing page','One page with one goal: a sale, a sign-up or a call.',['One long page','Sign-up form','Ready for ads'],'landing'),('Small business website','For a shop, restaurant, salon or local company.',['Up to eight pages','News or menu','Google setup'],'shop2'),('CV and portfolio website','Your work, skills and experience together in one link.',['Project gallery','CV to download','Contact button'],'cv'),('Conference website','Everything guests need before and during your event.',['Schedule and speakers','Tickets','Partner pages'],'conf'),('Services website','A clear page for every service you offer your clients.',['A page per service','Request form','Reviews, FAQ'],'services4')]
WEB=[('Website redesign','A fresh, modern look for the site you already have.'),('Multilingual Website Creation','Your site in the languages your clients speak.'),('Online Booking and Lead Generation','Let people book a visit or ask for a quote online.'),('Analytics and Lead Tracking','See which pages and ads bring you new clients.'),('Hosting and Domain','Your domain, fast hosting and updates, all handled.'),('Cybersecurity and Data Protection','Backups, safe logins and GDPR basics for your site.')]
VIS=[('SEO','Want to be first in Google search? We help you get there.'),('Google Business Profile','Get calls and visits from people who find you on Google Maps.'),('GEO / AI Search Visibility','Clients ask ChatGPT for advice. Help it recommend you.'),('Google Ads','Reach people who are ready to buy and pay only when they click.'),('Meta Ads','Turn people who scroll Facebook and Instagram into your clients.'),('LinkedIn Ads','Put your offer in front of the managers who make decisions.'),('TikTok Ads','Get discovered by young buyers with short videos they enjoy.'),('Email Marketing and Automation','Bring past clients back with emails that send themselves.'),('Articles in local media and newspapers','We write your story and pitch it to the local press.')]
VID=[('Professional video','A film about your company, product or team.'),('Event video','The best moments of your event, filmed and edited.'),('Social media content','Posts, photos and captions for your pages.'),('Short social videos','Short vertical videos for your pages.'),('Motion design','Moving graphics that explain your idea.'),('Professional photoshoot','Portraits, products and food.'),('Studio photoshoot','Photos in a fully equipped studio.'),('Photoshoot at your company','We come to you with our professional equipment.')]
BR=[('Logo','A mark people recognise, in every format you need.'),('Brand identity','Logo, colours, fonts and simple rules for using them.'),('Print and graphic design','Business cards, flyers, posters and shop signs.')]
BX=[('Social media templates','Ready post and story designs in your colours.'),('Presentation design','Slides that tell your story to clients and partners.'),('Packaging design','Boxes, bags and labels that carry your brand.')]
PH=[('Portrait photography','Portraits for people, teams and artists.'),('Event photography','Conferences, parties and company events.'),('Aerial photography','Buildings, places and events seen from above.'),('Architecture photography','Buildings, interiors and construction sites.'),('Movie photography','Still photos on a film set.'),('Advertising photography','Images for campaigns, products and brands.')]

WK='redesign5 lang4 booking5 analytics6 hosting4 cyber5 logo4 identity6 print6 social7 deck7 pack7'.split();BK='logo2 identity2 print2'.split();PKK='p1 p2 p3 p4'.split()
VK='seo10 local10 geo2 gads10 meta10 linkedin10 tiktok10 email10 press10'.split();DK='film evideo socialp2 reel motion shoot3 studiop company'.split();HK='portrait pevent aerial arch movie pads'.split()
assert (len(WEB),len(VIS),len(VID),len(PH))==(6,9,8,6),(len(WEB),len(VIS),len(VID),len(PH))

import hashlib
V=lambda f:hashlib.md5(open(f,'rb').read()).hexdigest()[:6]
def im(k,alt='',w=900,h=675,cls='',eager=False): return f'<img class="{cls}" src="assets/img/p/{k}.webp?{V("assets/img/p/"+k+".webp")}" alt="{e(alt,True)}" width="{w}" height="{h}" '+('fetchpriority="high">' if eager else 'loading="lazy" decoding="async">')
_n=0
def kick(t):
    global _n;_n+=1;return f'<p class="kick"><b>{_n:02d}</b>{t}</p>'
def head(k,t,p,x=''): return f'<div class="head rv {x}"><div class="ln"></div><div>{kick(k)}<h2>{t.rstrip(".")}</h2></div><p class="lead">{p}</p></div>'
AX='<svg class="ar ax" viewBox="0 0 20 20" aria-hidden="true"><path d="M6 14 14 6M7.5 6H14v6.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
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
CATS=[('cweb','websites','Websites','A clear site that brings you clients and works on every phone.',['Landing pages', 'Business sites', 'Conferences', 'Portfolios', 'Online booking'],'A laptop lit in blue, violet and orange'),
('brandkit4','addons','Branding','One look everywhere, from your logo to your business card.',['Logo', 'Brand identity', 'Colours and fonts', 'Business cards', 'Flyers and posters'],'Belval Digital branded notebook, business cards, pens and stickers'),
('cvis','visibility','Visibility','Be found on Google, on social media and in AI search.',['SEO', 'Google Maps', 'Google and Meta Ads', 'AI search', 'Local press articles'],'An eye in pink and blue light'),
('cvid','video','Video and content','Films and posts people want to watch and share with friends.',['Company films', 'Event videos', 'Short videos', 'Motion design', 'Social media posts'],'A cinema camera in neon light'),
('cpho','photo','Photography','Photos of people, events, products and places.',['Portraits', 'Event photos', 'Architecture', 'Aerial photos', 'Advertising campaigns'],'A camera in violet light')]
cats=''.join(f'<a class="cat c{i} rv" href="#{h}"><figure>{im(k,alt)}</figure><div class="ci"><h3>{n}</h3><p>{d}</p>{chips(c)}<span class="ex">Explore {AR}</span></div></a>' for i,(k,h,n,d,c,alt) in enumerate(CATS))
total=len(SITES)+len(WEB)+len(BR)+len(BX)+len(VIS)+len(VID)+len(PH)
nums=''.join(f'<div class="num rv"><p><b data-n="{n}">{n}</b><span>{u}</span></p><p>{t}</p></div>' for n,u,t in [(1,'week','our target for a<br>standard website'),(4,'packages','of services,<br>ready to order'),(total,'services','you can order<br>one by one'),(30,'+ years','of experience<br>behind our camera')])
PIC=['<path d="M12 3c3.5 2 5 5.5 5 9.5L14.5 16h-5L7 12.5C7 8.5 8.5 5 12 3z"/><circle cx="12" cy="9.5" r="1.8"/><path d="M9.5 16l-2 4 3-1.5M14.5 16l2 4-3-1.5"/>','<path d="M4 9l1.5-5h13L20 9"/><path d="M4 9c0 1.7 1.3 3 3 3s2.7-1.3 2.7-3c0 1.7 1.3 3 2.3 3s2.3-1.3 2.3-3c0 1.7 1 3 2.7 3s3-1.3 3-3"/><path d="M5 12v8h14v-8M10 20v-5h4v5"/>','<path d="M4 20V4M4 20h16"/><path d="M7 15l4-4 3 3 5-6"/><path d="M15 8h4v4"/>','<path d="M12 3l2.2 5.8L20 11l-5.8 2.2L12 19l-2.2-5.8L4 11l5.8-2.2z"/><path d="M19 3v4M17 5h4M5 17v3M3.5 18.5h3"/>']
PSHORT=['Starter','Presence','Growth','Full Brand']
def pv(i): return f'<figure class="pkv pkv{i+1}" aria-hidden="true"><i></i><i></i><i></i><i></i><b><svg viewBox="0 0 24 24">{PIC[i]}</svg></b></figure>'
packs=''.join(f'<article class="pack pk{i+1} rv">{pv(i)}<div class="body"><h3>{n}</h3><p>{t}</p><ul>{"".join(f"<li>{CK}{x}</li>" for x in l)}</ul><p class="time">{w}</p>{btn(n,"Package","Choose package","full")}</div></article>' for i,(n,t,_,l,w) in enumerate(PK))
cell=lambda v:f'<td>{CK}<span class="sr">Included</span></td>' if v=="Yes" else (f'<td><span class="tx">{v}</span></td>' if v else '<td class="no"><span aria-hidden="true">–</span><span class="sr">Not included</span></td>')
table='<details class="cmp"><summary><h3 class="cmph">Compare the packages</h3></summary><table><thead><tr><td></td>'+''.join(f'<th scope="col" class="c{i+1}"><span class="f">{p[0]}</span><span class="s" aria-hidden="true">{PSHORT[i]}</span></th>' for i,p in enumerate(PK))+'</tr></thead><tbody>'+''.join(f'<tr><th scope="row">{x[0]}</th>'+''.join(cell(v) for v in x[1:])+'</tr>' for x in CMP)+'</tbody></table></details>'
steps=''.join(f'<li style="--i:{i}"><i class="nd"><b>{i+1:02d}</b></i><span><strong>{t}</strong> {d}</span></li>' for i,(t,d) in enumerate([('Call','We talk about what you need.'),('Plan','You get a clear scope, price and date.'),('Build','We create, you review.'),('Launch','Your business goes online.'),('Grow','We track the results and bring you more clients.')]))
def over(n,d,k,cat,w,h,cls): return f'<article class="over {cls} rv">{im(k,"",w,h)}<div><h3>{e(n)}</h3><p>{e(d)}</p>{btn(n,cat,cls="glass")}</div></article>'
brand=''.join(over(n,d,k,'Branding',720,960,'') for (n,d),k in zip(BR,BK))
sites=''.join(f'<article class="site s{i} rv"><figure>{im(k)}</figure><div class="ci"><h3>{n}</h3><p>{d}</p>{chips(l)}{btn(n,"Website",cls="glass")}</div></article>' for i,(n,d,l,k) in enumerate(SITES))
extras=''.join(f'<article class="mini rv" data-i="{i}"><figure>{im(k,"",560,420)}</figure><h3>{e(n)}</h3><p>{e(d)}</p>{btn(n,cat)}</article>' for i,((n,d,cat),k) in enumerate(zip([(n,d,'Web') for n,d in WEB]+[(n,d,'Branding') for n,d in BR+BX],WK)))
vis=''.join(f'<article class="mini vcard rv{" vmore" if i>=6 else ""}"><figure>{im(VK[i],"",560,420)}</figure><h3>{e(n)}</h3><p>{e(d)}</p>{btn(n,"Visibility")}</article>' for i,(n,d) in enumerate(VIS))
vids=''.join(over(n,d,k,'Video and content',720,960,'reel') for (n,d),k in zip(VID,DK))
import json
JP=json.load(open('assets/img/jp/sizes.json'));CR=json.load(open('assets/img/jp/credits.json'))
strips=''.join(f'<article class="strip" tabindex="0" data-g="{k}">{im(k,"",720,960)}<h3>{n.replace(" photography","")}</h3><div class="in"><p>{e(d)}</p></div></article>' for (n,d),k in zip(PH,HK))
gals='<div class="pgal" id="pgal" hidden><div class="ghd"><p class="caps" id="gcap"></p><div class="gnav"><button type="button" class="gp" aria-label="Scroll left">&larr;</button><button type="button" class="gn" aria-label="Scroll right">&rarr;</button></div></div>'+''.join(f'<div class="gal" data-g="{k}" data-t="{n.replace(" photography","")}" hidden>'+''.join(f'<button type="button" class="gi" data-l="assets/img/jp/{k}-{j}-l.webp?{V(f"assets/img/jp/{k}-{j}-l.webp")}" data-w="{w}" data-h="{h}"{(' data-c="'+e(CR[k][j],True)+'"') if CR[k][j] else ""} aria-label="Open photo {j+1}"><img data-src="assets/img/jp/{k}-{j}.webp?{V(f"assets/img/jp/{k}-{j}.webp")}" alt="{n.replace(" photography","")} photo" width="480" height="480" loading="lazy"></button>' for j,(w,h) in enumerate(JP[k]))+'</div>' for (n,d),k in zip(PH,HK))+'</div><dialog id="lb" aria-label="Photo" tabindex="-1" autofocus><img alt=""><p class="lcap" id="lcap"></p><button type="button" class="lx" aria-label="Close">&times;</button><button type="button" class="lp" aria-label="Previous">&larr;</button><button type="button" class="ln2" aria-label="Next">&rarr;</button></dialog>'

mq=''.join(f'<span>{x}</span>' for x in ['Branding','Websites','SEO','Google Ads','Meta Ads','TikTok Ads','AI search','Video','Photography','Motion design','Local press'])
def sv(k,c,alt): return f'<figure class="ph {c} vid"><img src="assets/img/studio-first-{k}.webp" alt="{alt}" width="640" height="640"><video muted loop playsinline preload="none" width="640" height="640" aria-hidden="true"><source src="assets/studio-{k}.mp4" type="video/mp4"></video></figure>'
def sp(src,c,alt,w,h): return f'<figure class="ph {c}"><img src="assets/img/{src}.webp" alt="{alt}" width="{w}" height="{h}" loading="lazy"></figure>'
photos=sp('studio-gear','f0','Studio lights with softboxes on stands',720,316)+sv('a','f1','Behind the scenes of a fashion shoot in the studio')+sv('b','f2','Photos shown on a laptop during a group shoot')+sp('studio-r1','f3','Yoga shoot in the studio with the photos on a laptop',900,900)+sp('studio-5','f4','Leica camera and lens',720,497)+sp('studio-6','f5','Two Canon cameras on tripods',720,497)
FAQ=[('Is every website ready in one week?','One week is our target for a standard website with a clear scope. Larger sites need more time. We agree on the date before we start.'),('Can I order only one service?','Yes. Add any service to your order. Packages cost less than the same services booked one by one.'),('Can my website be in several languages?','Yes. Tell us which languages your clients speak.'),('Do you come to our office?','Yes. We bring our equipment to your company or event. You can also come to the studio.'),('How do I start?','Book a Discovery Call. Tell us what you need and we will send you a quote.')]
faq=''.join(f'<details class="rv"><summary>{q}<i></i></summary><p>{a}</p></details>' for q,a in FAQ)
CTA=f'<a class="btn {{}}" href="#order" data-pick="Discovery call">Book a Discovery Call {AR}</a>'
fl=LOGO
for x in '123': fl=fl.replace('g'+x,'h'+x)
CART='<a class="cart" id="cart" href="order.html" aria-label="Your order"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 8h14l-1.2 11.1a2 2 0 0 1-2 1.9H8.2a2 2 0 0 1-2-1.9z"/><path d="M9 10V7a3 3 0 0 1 6 0v3"/></svg><span class="cn" id="cn" hidden>0</span></a>'
NAV=[('services','Services'),('packages','Packages'),('work','Portfolio'),('studio','Studio'),('faq','FAQ')]
k1=head('SERVICES','Everything your business needs online.','We are a fast, creative digital studio powered by AI, for small businesses, startups and independent professionals in Luxembourg.')
k2=kick('PACKAGES');
k5=head('WEB','Choose your website.','Standard sites with a clear scope take about a week. Larger sites need more time.')
k6=head('PORTFOLIO','Our work.','Websites we are proud of.')
WORK=[('byborg2','Byborg Enterprises','Online entertainment','A company with a story.','Company website with cinematic visuals and one guided story from top to bottom.',['Company website','Motion'],'www.byborgenterprises.com','https://www.byborgenterprises.com/',('#141a3c','#c2352f'),(800,709)),
('cyberr3','Cyberr','Cyber and tech network','A network made for tech.','Website for a professional network where tech people meet, learn and find work.',['Website','Online community'],'cyberr.ai','https://cyberr.ai/',('#17102f','#5b2fd0'),(1400,1193)),
('devfest2','DevFest Luxembourg','Tech conference','One page for the whole event.','Conference website with the schedule, speakers, partners and tickets in one place.',['Conference website','Tickets'],'DevFest Luxembourg 2027','https://devfest.lu',('#0d2a4f','#2f7bea'),(1200,994))]
SHORT={'byborg2': 'A cinematic company website that tells one story.', 'cyberr3': 'A website where tech people meet, learn and find work.', 'devfest2': 'Schedule, speakers, partners and tickets in one place.'}
works=''.join(f'<article class="pj" style="--k:{i};--a:{c[0]};--b:{c[1]}"><div class="pt"><p class="pn0"><i></i><b>{i+1:02d}</b> / {len(WORK):02d}</p><p class="caps">{n} <span class="fl"><i>/</i> {f}</span></p><h3>{t.rstrip(".")}</h3><p class="dl">{d}</p><p class="ds">{SHORT[k]}</p>{chips(l)}'+(f'<a class="btn pjl" href="{u}" target="_blank" rel="noopener" aria-label="View the project: {n} (opens in a new tab)">View the project {AX}</a>' if u else '')+f'</div><div class="pv"><img class="pvi" src="assets/img/w/{k}.webp" alt="{n} website, first screen" width="{z[0]}" height="{z[1]}" loading="lazy"></div><span class="sh"></span></article>' for i,(k,n,f,t,d,l,dom,u,c,z) in enumerate(WORK))
GTA_IN=(''
'<div class="xsb" id="xsb"><div class="xlogo-col"><div class="xlogo" role="img" aria-label="Belval Hustle"><span class="xl1" aria-hidden="true">Belval</span><span class="xl2" aria-hidden="true">Hustle</span></div>'
'<div class="xcast" role="group" aria-label="Choose your player">'+''.join(f'<button type="button"><img src="assets/img/gta/p-{k}.webp?{V("assets/img/gta/p-"+k+".webp")}" alt="" loading="lazy"><span>{n}</span></button>' for k,n in [('cafe','Marco'),('salon','Nadia'),('therapist','Sophie'),('conf','Léa')])+'</div></div>'
'<div class="xtxt"><div class="xkick"><i></i>Belval Hustle · Small business edition</div><div class="xstars" role="img" aria-label="Wanted level 5 of 5"><b></b><b></b><b></b><b></b><b></b></div>'
'<h2>Wanted:<br><span>more clients</span></h2><p>Welcome to Belval, Luxembourg. The rent is high, the rivals are online, and the clients went to whoever showed up on Google first. Four locals. One week. Time to take back the city.</p>'
'<button type="button" class="xgo" id="xgo"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 4l14 8-14 8z"/></svg>Press start</button><span class="xmeta">5 steps · 3 min</span>'
'<div class="xload" aria-live="polite"><div class="xlrow"><span>LOADING</span><span id="xpc">0%</span></div><div class="xlbar"><i id="xlb"></i></div><div class="xtip" id="xtip">Tip: no Google profile? Even the cops can\'t find you.</div></div></div></div>'
'<div class="xsp" id="xsp"><div><div class="xgame"><iframe id="xgame" title="Belval Hustle, the game" allow="autoplay; fullscreen; web-share; clipboard-write" allowfullscreen></iframe></div></div></div>'
'')
# The game banner lives in its own file, loaded by app.js in the browser; robots.txt keeps search engines away from it and from /game/.
import os as _os;_os.makedirs('gta',exist_ok=True);open('gta/banner.html','w').write('<!doctype html><meta charset="utf-8"><meta name="robots" content="noindex,nofollow">'+GTA_IN)
GTA=f'<section id="play" class="gta" aria-label="Interactive game" hidden><div class="wrap" id="gtaslot" data-src="gta/banner.html?{V("gta/banner.html")}"></div></section>'
k7=head('VISIBILITY','Be seen by the right people.','Choose one service or combine several.')
k8=head('VIDEO AND CONTENT','Stories people watch.','We film and photograph in the studio, at your event or in your office.')
k9=head('PHOTOGRAPHY','Photo packages.','We work with the best photographers and professional studios in Luxembourg.')
k10=kick('STUDIO');k11=head('INSIDE THE STUDIO','Bright, large and ready.','White walls and professional equipment.')
k12=kick('FAQ');k13=kick('CONTACT')
# footer social icon: without an address it is a plain icon, put the profile URL in the second argument to make it a link
def SOC(n,u,i): return f'<a href="{u}" target="_blank" rel="noopener" aria-label="Belval Digital on {n} (opens in a new tab)">{i}</a>' if u else f'<span aria-hidden="true">{i}</span>'

H=f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>BELVAL DIGITAL | Your Business Online. In Just One Week.</title>
<meta name="description" content="Fast, creative, AI-driven digital studio for small businesses, startups and independent professionals in Luxembourg.">
<meta name="theme-color" content="#05070d"><link rel="icon" href="assets/logo.svg" type="image/svg+xml"><link rel="preload" as="font" type="font/woff2" crossorigin href="assets/fonts/manrope.woff2"><link rel="stylesheet" href="styles.css?{V('styles.css')}"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bowlby+One&display=swap" media="print" onload="this.media='all'"><script>document.documentElement.className='js'</script></head><body id="top">
<header><div class="wrap bar0"><a class="logo" href="#top">{LOGO}<span>BELVAL DIGITAL</span></a><nav id="nav" aria-label="Main">{''.join(f'<a href="#{i}">{t}</a>' for i,t in NAV)}<a class="btn bl mcall" href="#order" data-pick="Discovery call">Book a Discovery Call</a></nav>{CART}<a class="btn iv hc" href="#order">Contact us</a><button class="burger" type="button" aria-label="Menu" aria-expanded="false" aria-controls="nav"><span></span><span></span></button></div></header>
<main>
<section class="hero" id="hero"><canvas id="silk" aria-hidden="true"></canvas><div class="veil"></div><div class="wrap hin"><p class="caps">Digital studio <i>/</i> Luxembourg</p>
<h1 aria-label="Your Business Online in Just One Week">{letters('Your Business','l1')}{wheel([('Online','a'),('In Just One Week','wk'),('On Google','s'),('On social media','s'),('On video','s'),('In AI search','s')])}</h1>
<div class="hlow"><div><p class="lead">From concept to a professional digital presence, powered by AI and creative thinking.</p><div class="row">{CTA.format('iv')}</div></div>
<div class="gcard" id="gcard"><span class="tag">FAST / CREATIVE / VISIBLE</span><div class="gv"><canvas id="gl3" role="img" aria-label="3D glass block with the Belval Digital logo. Drag to turn it."></canvas><div class="gfb">{LOGO}</div></div><div class="stat"><b>1</b><span>week: our target for standard websites with a clear scope</span></div></div></div></div>
<div class="wrap hfoot"><span class="scr caps"><i></i>Scroll down</span><ul><li>Websites and branding</li><li>Google and AI search</li><li>Photo and video studio</li><li>Technoport, Belval</li></ul></div></section>
<section id="services"><div class="wrap">{k1}</div><div class="mq" aria-hidden="true"><div>{mq}{mq}</div></div><div class="wrap"><div class="cats">{cats}</div><div class="how rv"><p class="caps">How it works</p><ol>{steps}</ol></div></div></section>
<section id="packages" class="blue"><div class="wrap"><div class="two"><div class="rv lined"><div class="ln"></div>{k2}<h2>Choose your package</h2><p class="lead">Each bundle costs less than the same services booked one by one.</p><ul class="cks"><li>{CK}Clear list of what you get</li><li>{CK}You can add any other service</li><li>{CK}One contact from start to finish</li></ul><div class="row">{CTA.format('iv')}<a class="tl" href="#compare">Compare packages {AR}</a></div></div><div class="nums">{nums}</div></div><div class="packs">{packs}</div><div id="compare">{table}</div></div></section>
<section id="websites"><div class="wrap">{k5}<div class="bento">{sites}</div><h3 class="sub" id="addons">Add to your website</h3><div class="minis" id="minis" data-n="4">{extras}</div><div class="vmorebar mmorebar"><button class="btn bl" type="button" id="mmore">Load more add-ons</button></div></div></section>
<section id="work" class="ivory"><div class="wrap">{k6}<div class="stack">{works}</div></div></section>
{GTA}
<section id="visibility"><div class="wrap">{k7}<div class="vcards" id="vcards">{vis}</div><div class="vmorebar"><button class="btn bl" type="button" id="vmore">Load more services</button></div></div></section>
<section id="video" class="night"><div class="wrap">{k8}</div><div class="reels" tabindex="0" role="region" aria-label="Video and content services">{vids}</div></section>
<section id="photo"><div class="wrap">{k9}<div class="strips">{strips}</div>{gals}</div></section>
<section id="studio" class="studio"><div class="sbg" aria-hidden="true"><canvas id="stars"></canvas><img class="pn n1" alt="" data-src="assets/img/planet1.webp"><img class="pn n2" alt="" data-src="assets/img/planet2.webp"><img class="pn n3" alt="" data-src="assets/img/planet3.webp"><img class="pn n4" alt="" data-src="assets/img/planet4.webp"></div><div class="wrap"><div class="txt">{k10}<h2>A fully equipped photo and video studio</h2><p class="lead">A large white studio with professional cameras and lights. Come for portraits, product photos or video.</p><a class="btn iv" href="#order" data-pick="Studio: Studio session">Book the studio {AR}</a></div></div><canvas id="cam" role="img" aria-label="3D camera that turns towards your cursor"></canvas></section>
<section><div class="wrap">{k11}<div class="photos">{photos}</div><div class="gear"><div><h3>Leica and Canon</h3><p>Professional cameras and lenses.</p></div><div><h3>Large white space</h3><p>Room for teams and products.</p></div><div><h3>Studio lighting</h3><p>Soft or dramatic, set up for you.</p></div><div><h3>Laptop on set</h3><p>See your photos during the shoot.</p></div></div></div></section>
<section id="faq" class="ivory"><div class="wrap two top"><div class="rv lined"><div class="ln"></div>{k12}<h2>The questions we get asked</h2><p class="lead">Short answers, without jargon. For the rest, a 30 minute call is enough.</p></div><div class="faq">{faq}</div></div></section>
<section id="order" class="blue"><div class="wrap two top"><div class="rv lined"><div class="ln"></div>{k13}<h2>Book a call</h2><p class="lead">Tell us what you need and when you can talk. We will reply with a time and a quote.</p><a class="cmail" href="{MAP}" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5a7 7 0 0 1 14 0C19 14.8 12 21 12 21z"/><circle cx="12" cy="9.5" r="2.5"/></svg>Technoport, Belval · 9, avenue des Hauts-Fourneaux, Esch-sur-Alzette</a><div class="office"><figure class="ofig"><img src="assets/img/office-technoport3.webp" alt="The Technoport entrance in Belval, with Belval Digital on the list of companies" width="1586" height="992" loading="lazy" decoding="async"><a class="omap" href="{MAP}" target="_blank" rel="noopener">Open in Google Maps {AR}</a></figure></div></div>
<form id="f"><div><strong>Your order</strong><div class="picked" id="picked" aria-live="polite"></div></div><label>Name<input name="name" autocomplete="name" placeholder="Your name, e.g. Marie Schmit" required></label><label>Email<input name="email" type="email" autocomplete="email" inputmode="email" placeholder="you@company.lu" required></label>{PHONE}{SLOT}<label>Your project<textarea name="msg" rows="3" placeholder="For example: a one-page site for my bakery and a Google Business Profile."></textarea></label><input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true"><button class="btn bl">Send request {AR}</button><small class="freply">We reply within 48 hours.</small></form></div></section>
</main>
<footer><div class="wrap"><div class="ftop"><div class="fbig"><a class="fmark" href="#top">{LOGO.replace("0 0 48 48","7 4 34 40")}<span>Belval<br>Digital</span></a><p>Fast! Creative! Visible!</p><div class="fsoc"><a href="https://www.linkedin.com/company/belval-digital/" target="_blank" rel="noopener" aria-label="Belval Digital on LinkedIn (opens in a new tab)"><svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M4.98 3.5a2.2 2.2 0 1 1 0 4.4 2.2 2.2 0 0 1 0-4.4zM3.1 9.4h3.76V21H3.1zM9.2 9.4h3.6V11h.05c.5-.95 1.73-1.95 3.56-1.95 3.8 0 4.5 2.5 4.5 5.76V21h-3.75v-5.5c0-1.3-.03-3-1.83-3-1.83 0-2.11 1.43-2.11 2.9V21H9.2z"/></svg></a><a href="https://www.instagram.com/belval.digital/" target="_blank" rel="noopener" aria-label="Belval Digital on Instagram (opens in a new tab)"><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.9"><rect x="3" y="3" width="18" height="18" rx="5.2"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.2" cy="6.8" r="1.25" fill="currentColor" stroke="none"/></svg></a>{SOC("Bluesky","",'''<svg viewBox="-1.5 -1.5 27 27" aria-hidden="true" fill="currentColor"><path d="M12 10.8c-1.087-2.114-4.046-6.053-6.798-7.995C2.566.944 1.561 1.266.902 1.565.139 1.908 0 3.08 0 3.768c0 .69.378 5.65.624 6.479.815 2.736 3.713 3.66 6.383 3.364.136-.02.275-.039.415-.056-.138.022-.276.04-.415.056-3.912.58-7.387 2.005-2.83 7.078 5.013 5.19 6.87-1.113 7.823-4.308.953 3.195 2.05 9.271 7.733 4.308 4.267-4.308 1.172-6.498-2.74-7.078a8.741 8.741 0 0 1-.415-.056c.14.017.279.036.415.056 2.67.297 5.568-.628 6.383-3.364.246-.828.624-5.79.624-6.478 0-.69-.139-1.861-.902-2.206-.659-.298-1.664-.62-4.3 1.24C16.046 4.748 13.087 8.687 12 10.8Z"/></svg>''')}{SOC("X","",'''<svg viewBox="-3 -3 30 30" aria-hidden="true" fill="currentColor"><path d="M18.901 1.153h3.68l-8.04 9.19L24 22.846h-7.406l-5.8-7.584-6.638 7.584H.474l8.6-9.83L0 1.154h7.594l5.243 6.932ZM17.61 20.644h2.039L6.486 3.24H4.298Z"/></svg>''')}</div></div><div class="fcols"><div><h4>Services</h4><a href="#websites">Websites</a><a href="#addons">Branding</a><a href="#visibility">Google and AI search</a><a href="#video">Video and content</a><a href="#photo">Photography</a></div><div><h4>Packages</h4><a href="#packages">All packages</a><a href="#compare">Compare</a><a href="#order">Your order</a><a href="#faq">FAQ</a><a href="#order">Contact</a></div></div></div><div class="fbot caps"><span>© Belval Digital 2026</span></div></div><a class="totop" href="#top" aria-label="Back to top"><svg viewBox="0 0 20 20" aria-hidden="true"><path d="M10 16V4M5 9l5-5 5 5" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg></a></footer>
<div class="bar" id="bar"><span id="n"></span><a class="btn iv" href="order.html">Your order</a></div>
<script type="module" src="glass.js?{V('glass.js')}"></script><script src="send.js?{V('send.js')}" data-key="{FORMSPREE}" defer></script><script src="slots.js?{V('slots.js')}" defer></script><script src="app.js?{V('app.js')}" data-cam="./camera.js?{V('camera.js')}" data-mail="{EMAIL}" defer></script></body></html>"""

# thumbnails for the order list: picture of each item, packages get their icon
import json as _j,re
def _thumbs(h):
    m={}
    for x in re.finditer(r'data-k="([^"]+)"',h):
        k=x.group(1);p=x.start();a=max(h.rfind('</article>',0,p),h.rfind('</figure></a>',0,p),0)
        pk=re.findall(r'class="pack pk(\d)',h[a:p])
        k=html.unescape(k)
        if pk: m[k]='pk'+pk[-1];continue
        im_=re.findall(r'(?:src|data-src|poster)="(assets/img/[^"]+\.(?:webp|jpg|png)(?:\?[^"]*)?)"',h[a:p])
        if im_: m[k]=im_[-1]
    return m
_T=_thumbs(H);_P={f'pk{i+1}':PIC[i] for i in range(len(PIC))}
# Discovery call has no picture: a phone icon on the brand gradient
_T['Discovery call']='pkc';_miss=[k for k in {html.unescape(x) for x in re.findall(r'data-k="([^"]+)"',H)} if k not in _T];assert not _miss,('no order thumbnail for',_miss);_P['pkc']='<path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2"/>'
_S='<script id="thumbs" type="application/json">'+_j.dumps({'t':_T,'p':_P}).replace('</','<\\/')+'</script>'
H=H.replace('</body>',_S+'</body>',1)
open('index.html','w').write(H);
import re as _re
_head=H[:H.index('<body')].replace('<title>BELVAL DIGITAL | Your Business Online. In Just One Week.</title>','<title>Your order | BELVAL DIGITAL</title>')
_hdr=_re.search(r'<header>.*?</header>',H,_re.S).group(0).replace('href="#top"','href="index.html"').replace('href="#','href="index.html#').replace('<a class="cart" id="cart"','<a class="cart on" id="cart" aria-current="page"')
_ftr=_re.search(r'<footer>.*?</footer>',H,_re.S).group(0).replace('href="#','href="index.html#').replace('"index.html#top" aria-label="Back','"#top" aria-label="Back')
O=_head+'<body id="top" class="opage">'+_hdr+f'''<main><section class="blue osec"><div class="wrap"><div class="ohead"><p class="caps">Your order</p><h1>Your order</h1><p class="lead">Check the services you picked. Send the list and we reply within one working day with a clear quote, a date and a payment link.</p></div>
<div class="ogrid"><div class="ocard"><div class="otop"><strong>Selected services</strong><span id="ocount"></span></div><ul class="olist" id="olist" aria-live="polite"></ul><div class="oempty" id="oempty" hidden><p>Your order is empty.</p></div><a class="btn iv obrowse" href="index.html#services">Browse services {AR}</a></div>
<form class="ocard oform" id="of"><strong>Request a quote</strong><label>Name<input name="name" autocomplete="name" placeholder="Your name, e.g. Marie Schmit" required></label><label>Email<input name="email" type="email" autocomplete="email" inputmode="email" placeholder="you@company.lu" required></label><label><span>Company <em>(optional)</em></span><input name="company" autocomplete="organization" placeholder="Your company name"></label>{PHONE}{SLOT}<label>Anything we should know?<textarea name="msg" rows="3" placeholder="For example: I want a one-page business card site for my bakery, ready in two weeks."></textarea></label><input type="checkbox" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true"><button class="btn bl" id="osend">Send request {AR}</button><small class="freply">We reply within 48 hours.</small></form></div>
<ol class="osteps"><li><b>01</b><span>Send your order</span></li><li><b>02</b><span>Get a quote within a day</span></li><li><b>03</b><span>Pay online by secure link</span></li><li><b>04</b><span>We start</span></li></ol></div></section></main>'''+_ftr+f'<script src="send.js?{V("send.js")}" data-key="{FORMSPREE}" defer></script><script src="slots.js?{V("slots.js")}" defer></script><script src="order.js?{V("order.js")}" data-mail="{EMAIL}" defer></script></body></html>'
O=O.replace('</body>',_S+'</body>',1);open('order.html','w').write(O);open('assets/logo.svg','w').write(LOGO.replace('<svg ','<svg xmlns="http://www.w3.org/2000/svg" '))
