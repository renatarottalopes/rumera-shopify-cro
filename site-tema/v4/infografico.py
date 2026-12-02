import re
I=dict(
 key='<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.6-6 8-6s8 2 8 6"/>',
 box='<path d="M3 7.5 12 3l9 4.5-9 4.5z"/><path d="M3 7.5v9L12 21l9-4.5v-9"/><path d="M12 12v9"/>',
 doc='<rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/>',
 pay='<rect x="2.5" y="5.5" width="19" height="13" rx="2"/><path d="M2.5 10h19M6.5 15h4"/>',
 chart='<path d="M4 20V11M10 20V5M16 20v-6M2 20h20"/>',
 ok='<circle cx="12" cy="12" r="9"/><path d="m8 12.5 2.8 2.8L16.5 9.5"/>',
 time='<circle cx="12" cy="12" r="9"/><path d="M12 7v5l3.2 2"/>',
 cal='<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4"/>')
def ic(n): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{I[n]}</svg>'
def tile(icon,big,lab,sub,hot=False):
    return f'<li class="rx-ig-t{" hot" if hot else ""}" data-rx>{ic(icon)}<b>{big}</b><span>{lab}</span><small>{sub}</small></li>'
PT=dict(k='O que você recebe',h='Loja que vende,<br>não só loja bonita.',lead='Tudo pronto para a primeira venda. Os padrões de conversão já entram no dia 1.',
 tiles=[('key','100%','no seu nome','conta, domínio e pagamentos',True),('box','20','produtos no ar','com fotos e descrição'),('doc','6','páginas prontas','Sobre, Dúvidas, Trocas…'),('pay','Pix','+ cartão + frete','e e-mails de pedido'),
        ('chart','3','ferramentas de dados','GA4, Clarity, Search Console'),('ok','1','compra real de teste','depois estornada'),('time','1h','de treinamento','para operar sem ajuda'),('cal','7','dias de ajustes','+ plano de 30 dias')],
 outk='Fica de fora',out=['Mensalidade e apps','Fotos de produto','Anúncios e redes','ERP e marketplace','+20 produtos: lote extra'],aria='O que entra na Loja do Zero')
EN=dict(k='What you get',h='A store that sells,<br>not just a pretty one.',lead='Everything ready for your first sale. Conversion patterns built in from day one.',
 tiles=[('key','100%','in your name','account, domain and payments',True),('box','20','products live','with photos and copy'),('doc','6','pages ready','About, FAQ, Returns…'),('pay','Pix','+ card + shipping','and order emails'),
        ('chart','3','data tools','GA4, Clarity, Search Console'),('ok','1','real test order','then refunded'),('time','1h','of training','to run it on your own'),('cal','7','days of tweaks','+ a 30-day plan')],
 outk='Not included',out=['Subscription and apps','Product photos','Ads and social','ERP and marketplaces','20+ products: extra batch'],aria='What Store from Scratch includes')
def block(L):
    tiles=''.join(tile(*t) for t in L['tiles'])
    chips=''.join(f'<li>{c}</li>' for c in L['out'])
    return (f'<section class="rx-sec" style="padding-top:0"><div class="rx-w">\n'
     f'<div class="rx-head" data-rx><div><span class="rx-k">{L["k"]}</span><h2 class="rx-h2">{L["h"]}</h2></div><p class="rx-lead" style="max-width:380px">{L["lead"]}</p></div>\n'
     f'<ul class="rx-ig" aria-label="{L["aria"]}">{tiles}</ul>\n'
     f'<div class="rx-ig-out" data-rx><span>{L["outk"]}</span><ul>{chips}</ul></div>\n'
     f'</div></section>')
CSS='''.rx-ig{list-style:none;margin:44px 0 0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:14px}
.rx-ig-t{position:relative;display:grid;grid-template-columns:auto minmax(0,1fr);grid-template-areas:"i b" "l l" "s s";align-items:center;column-gap:12px;row-gap:4px;padding:22px 22px 20px;border-radius:var(--rx-r);background:#fff;border:1px solid var(--rx-ln)}
.rx-ig-t svg{grid-area:i;width:40px;height:40px;padding:9px;border-radius:12px;background:rgba(142,182,72,.16);fill:none;stroke:#4f7d1c;stroke-width:1.8;stroke-linecap:round;stroke-linejoin:round}
.rx-ig-t b{grid-area:b;justify-self:end;font-family:"Inter Tight",Inter,sans-serif;font-weight:800;font-size:clamp(30px,3vw,40px);line-height:1;letter-spacing:-.02em;color:#0E3B2E}
.rx-ig-t span{grid-area:l;margin-top:14px;font-weight:700;font-size:16px;line-height:1.25;color:#0E3B2E}
.rx-ig-t small{grid-area:s;font-size:13px;line-height:1.35;color:rgba(14,59,46,.62)}
.rx-ig-t.hot{background:#0E3B2E;border-color:#0E3B2E}
.rx-ig-t.hot b,.rx-ig-t.hot span{color:#F7F6F1}.rx-ig-t.hot small{color:rgba(217,225,206,.75)}
.rx-ig-t.hot svg{background:rgba(142,182,72,.22);stroke:#C6E58C}
.rx-ig-out{margin-top:16px;display:flex;flex-wrap:wrap;align-items:center;gap:10px 14px;padding:14px 18px;border-radius:16px;border:1px dashed rgba(14,59,46,.22)}
.rx-ig-out>span{font-size:12px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:rgba(14,59,46,.55)}
.rx-ig-out ul{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.rx-ig-out li{font-size:13px;padding:5px 11px;border-radius:999px;background:rgba(14,59,46,.06);color:rgba(14,59,46,.75);text-decoration:line-through;text-decoration-color:rgba(14,59,46,.3)}
@media(max-width:1080px){.rx-ig{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:520px){.rx-ig{gap:10px}.rx-ig-t{padding:16px 14px;grid-template-columns:minmax(0,1fr);grid-template-areas:"i" "b" "l" "s"}.rx-ig-t b{justify-self:start;margin-top:10px;font-size:30px}.rx-ig-t span{margin-top:4px;font-size:14px}.rx-ig-t small{font-size:12px}.rx-ig-t svg{width:36px;height:36px;padding:8px}}'''
pat=re.compile(r'<section class="rx-sec" style="padding-top:0"><div class="rx-w">\s*<div class="rx-head" data-rx><div><span class="rx-k">(O que você recebe|What you get)</span>.*?</section>',re.S)
def apply(fn, css_anchor):
    s=open(fn).read()
    hits=pat.findall(s); assert len(hits)==2, (fn,hits)
    s=pat.sub(lambda m: block(PT if m.group(1)=='O que você recebe' else EN), s)
    assert s.count(css_anchor)==1,(fn,'css'); s=s.replace(css_anchor, CSS+'\n'+css_anchor,1)
    open(fn,'w').write(s); print(fn,len(s))
import shutil
shutil.copy('prev__snippets__rx-lz-story.liquid','snippets__rx-lz-story.liquid')
shutil.copy('orig__snippets__rx-lz-page.liquid','snippets__rx-lz-page.liquid')
apply('snippets__rx-lz-story.liquid','</style>\n<p class="rx-sr"')
apply('snippets__rx-lz-page.liquid','</style>\n{%- if request.locale')
