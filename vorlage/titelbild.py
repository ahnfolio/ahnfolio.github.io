# erzeugt vorlage/titelbild.{de,en}.svg ; Handschrift als Pfade
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
import glob
F=TTFont(glob.glob('/tmp/npm/x-*tangerine*/package/files/*latin-400-normal.woff2')[0])
gs=F.getGlyphSet();cm=F.getBestCmap();u=F['head'].unitsPerEm
def schrift(t,x,y,g):
    s=g/u;d=''
    for c in t:
        n=cm.get(ord(c),'space');p=SVGPathPen(gs,ntos=lambda v:f'{v:.1f}'.rstrip('0').rstrip('.'))
        gs[n].draw(TransformPen(p,(s,0,0,-s,x,y)));d+=p.getCommands();x+=gs[n].width*s
    return d
def haus(x,w,h,dach,wand,dachf,nr=None,licht=False,y=560):
    o=y-h;f='#f6cf6b' if licht else '#3c5668'
    s=f'<path fill="{wand}" d="M{x} {o}h{w}v{h}h-{w}z"/><path fill="#1c3a2a" opacity=".16" d="M{x+w*.62:.0f} {o}H{x+w}V{y}H{x+w*.62:.0f}z"/>'
    s+=f'<path fill="{dachf}" d="M{x-9} {o+4}L{x+w*.2:.0f} {o-dach}H{x+w*.8:.0f}L{x+w+9} {o+4}z"/><path fill="#000" opacity=".14" d="M{x+w*.62:.0f} {o+4}V{o-dach}H{x+w*.8:.0f}L{x+w+9} {o+4}z"/>'
    n=max(2,int(w//38));a=w/n
    for i in range(n):
        if nr and i==n//2: continue
        s+=f'<path fill="{f}" stroke="#fbf6e6" stroke-width="3" d="M{x+a*i+a/2-9:.0f} {o+20}h18v24h-18z"/>'
    tx=x+a*(n//2)+a/2
    s+=f'<path fill="#5b3a2c" d="M{tx-12:.0f} {y}v-34a12 12 0 0 1 24 0v34z"/>'
    if nr: s+=f'<rect x="{tx-22:.0f}" y="{o+14}" width="44" height="27" rx="4" fill="#fff" stroke="#2f5d73" stroke-width="2.5"/><text x="{tx:.0f}" y="{o+34}" text-anchor="middle" font-size="20" font-weight="600" fill="#1e2624">{nr}</text>'
    return s
Z=['Den 3ten Maerz 1878 ist getauft','Anna, eheliche Tochter des','Georg Beispiel, Bauer, No. 12','und der Maria Probe, dessen','Ehefrau. Pathin: Katharina','Muster von hier.']
def bild(l):
    t={'de':('Foto','Abschrift','Haus Nr. 12','Georg Beispiel, Bauer','Taufbuch 1878','Vom Foto einer alten Handschrift über die Abschrift bis zum Haus Nr. 12, in dem Georg Beispiel wohnte.'),
       'en':('Photo','Transcription','House No. 12','Georg Beispiel, farmer','Baptisms, 1878','From the photo of an old manuscript to the transcription to house no. 12, where Georg Beispiel lived.')}[l]
    s=f'<svg class="titelbild" viewBox="0 0 760 600" role="img" aria-label="{t[5]}" xmlns="http://www.w3.org/2000/svg">'
    s+='<defs><linearGradient id="pg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#f4e8cc"/><stop offset="1" stop-color="#dcc79c"/></linearGradient></defs>'
    s+='<path fill="#3f7553" d="M-90 562C-30 500 40 452 130 452C230 452 330 408 440 415S640 400 1600 440V600H-90z"/><path fill="#5c9068" d="M-40 560C100 480 300 510 450 490S660 480 1600 530V600H-40z"/>'
    # Häuserzeile
    s+=haus(24,92,74,44,'#e9dcc3','#a54a3e')+haus(138,80,92,40,'#d9c6a5','#8a3b32')+haus(244,104,70,48,'#efe6d3','#a54a3e')
    s+=haus(474,132,104,58,'#fdf6e3','#b9503f','12',True)+haus(640,92,78,44,'#dfceb0','#8a3b32')
    # Kirche
    s+='<path fill="#e4d8c0" d="M376 440h42v120h-42z"/><path fill="#1c3a2a" opacity=".16" d="M400 440h18v120h-18z"/><path fill="#3c5668" d="M370 442l27-84 27 84z"/><path fill="#3c5668" d="M390 462a7 7 0 0 1 14 0v18h-14z"/>'
    s+='<path fill="#cfdfe6" d="M-2000 562C-900 552 200 548 420 558S900 550 2400 560V602H-2000z"/><path fill="#fff" opacity=".45" d="M60 575h90v3H60zM300 584h120v3H300zM560 574h80v3h-80z"/>'
    # Pergament
    s+='<g transform="rotate(-3 200 170)"><path fill="#12291c" opacity=".35" d="M34 34h380v300H34z"/><path fill="url(#pg)" d="M22 22h380v300l-14 0-8-6-22 6H22z"/><path fill="#b99f6d" opacity=".35" d="M22 22h26v300H22z"/>'
    s+='<path fill="#f3c64f" opacity=".75" d="M58 126h330v41H58z"/>'
    s+=f'<path fill="#3a2a1c" d="'+''.join(schrift(z,64,70+i*44,35.5) for i,z in enumerate(Z))+'"/></g>'
    # Verbindung
    s+='<path fill="none" stroke="#f3c64f" stroke-width="4" stroke-linecap="round" d="M392 134C430 128 440 150 440 172M560 300C560 330 541 340 541 372"/><circle cx="541" cy="378" r="6" fill="#f3c64f"/>'
    # Karte mit Abschrift
    s+='<path fill="#12291c" opacity=".35" d="M378 184h360v128H378z"/><rect x="368" y="172" width="360" height="130" rx="9" fill="#fff"/>'
    s+=f'<text x="390" y="203" font-size="17" fill="#5a6561">{t[4]}</text><rect x="384" y="216" width="328" height="34" rx="5" fill="#fff1c9"/><text x="390" y="240" font-size="22" font-weight="600" fill="#1e2624">{t[3]}</text><text x="390" y="279" font-size="22" fill="#1f4252">{t[2]}</text>'
    return s+'</svg>'
for l in('de','en'): open(f'vorlage/titelbild.{l}.svg','w').write(bild(l))
