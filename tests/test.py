"""Browsertest af Tidslinje-værksted. Kræver Python-pakken playwright og Chrome. Kør: python3 tests/test.py"""
from playwright.sync_api import sync_playwright
T="""4. april 2024
Skolens første besøg giver ingen anledning til kritik.

3. april 2025: Prøverne viser igen for høje værdier, og arbejdet er forsinket. Det koster 10.000 kroner.
8. januar 2025\tPrøverne viser for høje værdier.
6. februar 2025
Kommunen følger op på besøget den 8. januar 2025. Denne gang er der ingen anmærkninger."""
import tempfile,pathlib
APP=(pathlib.Path(__file__).parent.parent/'index.html').as_uri()
O=tempfile.mkdtemp()+'/'
import os,json; os.makedirs(O,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome'); c=b.new_context(viewport={'width':1300,'height':950}); g=c.new_page(); err=[]
    g.on('pageerror',lambda e:err.append(str(e))); g.on('console',lambda m:m.type=='error' and err.append(m.text))
    g.goto(APP); g.screenshot(path=O+'tom.png')
    assert g.is_disabled('#export')
    assert g.is_checked('[data-s=streg]') and g.locator('#paper path[stroke-width="2.5"]').count()==2
    g.click('#ind'); g.fill('#indtekst',T); g.click('#indok'); g.click('#sorter')
    P=g.evaluate('s.punkter'); print([(q['d'],q['t'][:25]) for q in P]); assert [q['d'][-4:] for q in P]==['2024','2025','2025','2025'] and P[1]['d'].startswith('8.') and P[3]['d'].startswith('3.')
    for i,k in enumerate(['glad','neutral','glad','sur']):
        g.click(f'#punkter>li[data-n="{i}"] .sym'); 
        if i==1: g.screenshot(path=O+'valg.png')
        g.click(f'[data-ikon={k}]')
    g.screenshot(path=O+'lodret.png')
    def gem(e,n):
        with g.expect_download() as d: g.click(f'[data-gem={e}]')
        d.value.save_as(O+n)
    for e in ['svg','png','pdf','html','json']: gem(e,'lodret.'+e)
    # perioder, årstider og årtier i "Indsæt fra tekst" og sortering
    assert g.evaluate("t=>læs(t).map(q=>q.d+'|'+q.t)","2016-2018: a\n2016–2018: b\n1990'erne: c\nsommeren 2023 – d\n2016 – 2018\ne\nJuni 2014: f\n2014: g\n2014 – h\n2024-04-04: i\n2020\tj")==['2016-2018|a','2016–2018|b',"1990'erne|c",'sommeren 2023|d','2016 – 2018|e','Juni 2014|f','2014|g','2014|h','2024-04-04|i','2020|j']
    assert g.evaluate("l=>l.map(t=>nøgle(t).n).every((v,i,a)=>!i||v>a[i-1])",["1990'erne",'2016–2018','sommeren 2023','maj 2024'])
    # pulserende symbol: bevæger sig i browseren, men er ikke med i PNG og PDF
    assert g.locator('.tv-puls').count()==0 and g.is_hidden('#ftempo')
    g.check('#punkter>li[data-n="3"] [data-p=puls]'); g.select_option('[data-s=tempo]','hurtig')
    R="new Promise(ok=>{let e=document.querySelector('.tv-puls'),a=getComputedStyle(e).transform;setTimeout(()=>ok(a!==getComputedStyle(e).transform),150)})"
    assert g.evaluate(R) or g.evaluate(R)
    assert '1.2s' in g.locator('.tv-puls').get_attribute('style')
    assert 'puls' not in g.evaluate('stille(tegnAlt().t)') and g.evaluate("tjek(JSON.parse(JSON.stringify(s))).punkter[3].puls")
    g.emulate_media(reduced_motion='reduce'); assert g.evaluate("getComputedStyle(document.querySelector('.tv-puls')).animationName")=='none'; g.emulate_media(reduced_motion='no-preference')
    g.evaluate("document.getAnimations().forEach(a=>{a.pause();a.currentTime=500})"); g.screenshot(path=O+'puls_lodret.png')
    g.click('[data-r=vandret]'); g.evaluate("document.getAnimations().forEach(a=>{a.pause();a.currentTime=500})"); g.screenshot(path=O+'vandret_app.png')
    for e in ['png','pdf','html']: gem(e,'vandret.'+e)
    g.click('#export'); codes=[]
    for i in range(3):
        g.select_option('#format',index=i); codes.append(g.input_value('#code'))
    g.click('#copy'); g.wait_for_timeout(200); print(g.inner_text('#copy'), g.inner_text('#info')); g.screenshot(path=O+'modal.png'); g.click('#close')
    h=c.new_page()
    for w in (375,760):
        h.set_viewport_size({'width':w,'height':900}); h.set_content('<body style="margin:0">'+codes[0]); 
        print(w,h.evaluate('[...document.querySelectorAll("svg")].map(e=>getComputedStyle(e).display+e.clientWidth)')); h.screenshot(path=O+f'embed{w}.png')
    open(O+'iframe.html','w').write('<!doctype html><meta charset=utf-8>'+codes[2]); h.close()
    # overløb i alle former, ikoner, rækker
    g.evaluate("()=>{s.punkter=Object.keys(IKON).map((k,i)=>({d:(i+1)+'. maj 2025',t:'Speciallægepraksisplanlægningsstabiliseringsperiode og '+IKON[k][0],i:k}));s.kilde='Kilde: Fødevarestyrelsen & Næstved Kommune';s.legend='En forklaring <b>';s.streg=true;sync();commit()}")
    for fo in ['smal','bred','vandret']:
        bad=g.evaluate("fo=>{let d=document.createElement('div');d.style.width=FORM[fo].w+'px';d.innerHTML=tegnAlt(fo).t;document.body.append(d);let w=FORM[fo].w,h=+d.firstChild.getAttribute('viewBox').split(' ')[3];let r=[...d.querySelectorAll('svg>text,svg>g>text')].filter(t=>{let b=t.getBBox();return b.x<40||b.x+b.width>w-40||b.y+b.height>h}).map(t=>t.textContent);d.remove();return r}",fo); assert not bad,(fo,bad); assert g.evaluate("linjer('den 8. januar 2025 og 10.000 kroner kl. 14.30',90,19).some(l=>/8\\.$|10\\.000$|kl\\.$/.test(l))") is False
        g.evaluate("fo=>{s.retning=fo==='vandret'?fo:'lodret';if(fo!=='vandret')s.bredde=fo;sync()}",fo); gem('png','alle_'+fo+'.png'); 
    gem('pdf','alle.pdf')
    g.click('#undo'); g.reload(); assert len(g.evaluate('s.punkter'))==g.evaluate('Object.keys(IKON).length')
    g.set_input_files('#file',O+'lodret.json'); g.wait_for_timeout(200); assert g.evaluate('s.punkter[3].i')=='sur' and g.evaluate('s.retning')=='lodret'
    print(g.evaluate("['maj 2025','2024','kl. 14.30','fredag den 3. okt. 2025 kl. 8','1/2-24','ukendt'].map(nøgle)"))
    m=b.new_page(viewport={'width':375,'height':800}); m.goto(APP); m.click('#eks'); m.screenshot(path=O+'mobilapp.png'); assert m.evaluate('document.documentElement.scrollWidth')<=375
    # en gammel fane i browseren må ikke skrive oven i en nyere
    q=b.new_context(); a1=q.new_page(); a1.goto(APP); a1.fill('[data-s=title]','Gammel'); a1.wait_for_timeout(700); a2=q.new_page(); a2.goto(APP); a1.fill('[data-s=title]','Nyeste'); a1.wait_for_timeout(700); a2.close(run_before_unload=True); a1.wait_for_timeout(300); assert a1.evaluate("Object.values(localStorage).some(v=>v.includes('Nyeste'))"); q.close()
    assert not err,err; b.close(); print('Alle test bestået. Filer:',O)
