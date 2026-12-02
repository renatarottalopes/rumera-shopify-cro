import json, re
SVG='<svg viewBox="0 0 300 20" preserveAspectRatio="none" aria-hidden="true"><path d="M2 14 C 60 4, 140 4, 298 12" fill="none" stroke="#8EB648" stroke-width="5" stroke-linecap="round"/></svg>'
lz=open('ref__rx-lz-page.liquid').read()
en_body=lz[lz.index('<section class="rx-sec">',6900):lz.index('{%- else -%}',15000)]
pt_body=lz[lz.index('<section class="rx-sec">',18700):lz.rindex('{%- endif -%}',0,27703)]
def clean(b):
    b=b.rstrip()
    assert b.endswith('</div>'); b=b[:-6].rstrip()   # tira o </div> do .rx-page
    b=b.replace('id="como"','id="como-zero"').replace('href="#plano"','href="#raiox-form"')
    b=b.replace('<a class="rx-path" href="{{ rt }}/" data-rx>','<a class="rx-path" href="{{ rt }}/#raiox" data-rx data-rx-set="tem">')
    return b
def split(b,mark):
    i=b.index(mark); i=b.rindex('<section',0,i); return b[:i],b[i:]
pt_top,pt_end=split(clean(pt_body),'<span class="rx-k">Dúvidas</span>')
en_top,en_end=split(clean(en_body),'<span class="rx-k">Questions</span>')
assert 'id="como-zero"' in pt_top and 'href="#raiox-form"' in pt_end and 'data-rx-set="tem"' in pt_end
assert 'id="como-zero"' in en_top and 'href="#raiox-form"' in en_end and 'data-rx-set="tem"' in en_end
css=lz[lz.index('<style>')+7:lz.index('</style>')]
css='\n'.join(l for l in css.splitlines() if 'rx-lz-hero' not in l and 'rx-lz-ba' not in l and 'rx-lz-ck' not in l and 'rx-lz-mcta' not in l and l.strip())
story=f'''{{%- comment -%}} Rumera · Home em dois modos (17/11/2026). part: 'init' (CSS dos modos + lê ?loja=nao antes de pintar), 'top' (Para quem é, O que recebe, Como funciona, Preços) e 'end' (Dúvidas e Próximo passo). Conteúdo espelha a página /pages/loja-do-zero: ao mudar lá, mudar aqui também. {{%- endcomment -%}}
{{%- assign en = false -%}}{{%- if request.locale.iso_code == 'en' -%}}{{%- assign en = true -%}}{{%- endif -%}}
{{%- assign rt = routes.root_url -%}}{{%- if rt == '/' -%}}{{%- assign rt = '' -%}}{{%- endif -%}}
{{%- case part -%}}
{{%- when 'init' -%}}
<script>(function(){{try{{var q=new URLSearchParams(location.search).get('loja'),s=null;try{{s=sessionStorage.getItem('rxModo')}}catch(e){{}}if(q==='nao'||(q!=='tem'&&s==='nao'))document.documentElement.classList.add('rx-nao')}}catch(e){{}}}})();</script>
<style>
html.rx-nao [data-m="tem"],html:not(.rx-nao) [data-m="nao"]{{display:none!important}}
html.rx-nao .rx-mswap,html:not(.rx-nao) .rx-mswap{{animation:rxMs .45s ease both}}
@keyframes rxMs{{from{{opacity:0;transform:translateY(6px)}}to{{opacity:1;transform:none}}}}
@media (prefers-reduced-motion:reduce){{.rx-mswap{{animation:none!important}}}}
.rx-sr{{position:absolute!important;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}
{css}
</style>
<p class="rx-sr" aria-live="polite" id="rx-modo-msg"></p>
{{%- when 'top' -%}}
<div data-m="nao">
{{%- if en -%}}
{en_top}
{{%- else -%}}
{pt_top}
{{%- endif -%}}
</div>
{{%- when 'end' -%}}
<div data-m="nao">
{{%- if en -%}}
{en_end}
{{%- else -%}}
{pt_end}
{{%- endif -%}}
</div>
{{%- endcase -%}}
'''
open('snippets__rx-lz-story.liquid','w').write(story)

# ---------- home (index.json) ----------
raw=open('orig__templates__index.json').read()
head=raw[:raw.index('*/')+2]; d=json.loads(raw[len(head):])
def dual(a,b): return f'<span data-m="tem">{a}</span><span data-m="nao">{b}</span>'
def edit(key, L):
    s=d['sections'][key]['settings']['custom_liquid']; n0=len(s)
    def rep(old,new,count=1):
        nonlocal s
        assert s.count(old)==count,(key,old[:60],s.count(old)); s=s.replace(old,new)
    wtag=re.search(r'<div class="rx rx-page"[^>]*>',s).group(0)
    rep(wtag, "{% render 'rx-lz-story', part: 'init' %}\n"+wtag)
    # hero
    rep(f'<span class="rx-pill"><i></i>{L["pill"]}</span>', f'<span class="rx-pill"><i></i>{dual(L["pill"],L["zpill"])}</span>')
    h1_old=re.search(r'<h1>.*?</h1>',s,re.S).group(0)
    inner=h1_old[4:-5]
    rep(h1_old, f'<h1><span data-m="tem">{inner}</span><span data-m="nao">{L["zh1"]}</span></h1>')
    lead_old=f'<p class="rx-lead">{L["lead"]}</p>'
    rep(lead_old, f'<p class="rx-lead" data-m="tem">{L["lead"]}</p><p class="rx-lead" data-m="nao">{L["zlead"]}</p>')
    alt=re.search(r'<div class="rx-hero-alt">.*?</div>',s).group(0)
    rep(alt, alt.replace('<div class="rx-hero-alt">','<div class="rx-hero-alt" data-m="tem">')+L['zalt'])
    for cls,z in (('rx-fc1',L['zfc1']),('rx-fc2',L['zfc2'])):
        m=re.search(rf'<div class="rx-fc {cls}"><b>(.*?)</b>',s); rep(m.group(0), f'<div class="rx-fc {cls}"><b>{dual(m.group(1),z)}</b>')
    m=re.search(r'(<div class="rx-fc rx-fc1"><b>.*?</b>)(<ul>.*?</ul>)',s); rep(m.group(0), m.group(1)+m.group(2).replace('<ul>','<ul data-m="tem">')+L['zfc1ul'])
    # ticker
    tk=re.search(r'<div class="rx-tk"[^>]*>.*?</div></div>',s,re.S).group(0)
    ztk=''.join(f'<span>{x}</span>' for x in L['ztk'])+''.join(f'<span aria-hidden="true">{x}</span>' for x in L['ztk'])
    rep(tk, tk.replace('<div class="rx-tk"','<div data-m="tem" class="rx-tk"',1)+f'<div data-m="nao" class="rx-tk" aria-label="{L["ztkl"]}"><div class="rx-tk-t">{ztk}</div></div>'+"\n{% render 'rx-lz-story', part: 'top' %}")
    # seções do fluxo "tem"
    for k in L['secs_tem']:
        i=s.index(k); j=s.rindex('<section',0,i); 
        tag_end=s.index('>',j); open_tag=s[j:tag_end]
        assert 'data-m' not in open_tag
        s=s[:j]+open_tag+' data-m="tem"'+s[tag_end:]
    faq=f"{{% render '{L['faq']}', rt: rt %}}"
    rep(faq, "{% render 'rx-lz-story', part: 'end' %}\n<div data-m=\"tem\">"+faq+'</div>')
    # band da Loja do Zero (render) e fim do fluxo tem
    rep("{% render 'rx-lz-home', part: 'band' %}", "{% render 'rx-lz-home', part: 'band' %}")
    i=s.index('<section class="rx-sec rx-end rx-dark">'); s=s[:i]+'<section data-m="tem" class="rx-sec rx-end rx-dark">'+s[i+len('<section class="rx-sec rx-end rx-dark">'):]
    d['sections'][key]['settings']['custom_liquid']=s
    print(key,n0,'->',len(s))
PT=dict(pill='Exclusivo para lojas Shopify',zpill='Para quem ainda não tem loja',
 zh1=f'Sua primeira loja Shopify, <em>pronta para vender{SVG}</em> em até 10 dias.',
 lead='A Rumera descobre o que trava suas vendas e conserta: loja pronta para vender, marca com cara nova e números para decidir. Tudo em 10 dias úteis.',
 zlead='Para quem já vende pelo Instagram, pelo WhatsApp ou em marketplace. A Rumera monta a sua loja com Pix, frete e medição prontos e entrega tudo no seu nome.',
 zalt='<div class="rx-hero-alt" data-m="nao"><a class="rx-btn rx-btn-ghost" href="#precos">Ver preços <span class="rx-ar">→</span></a><a class="rx-lk" href="/pages/contato#agenda">ou marque uma conversa</a></div>',
 zfc1='Plano da sua loja',zfc1ul='<ul data-m="nao"><li>Estrutura e menu</li><li>Custo mensal real</li><li>O que separar para começar</li></ul>',
 zfc2='Sua primeira venda online',
 ztk=['Loja no seu nome','7 ou 10 dias úteis','Preço na mesa','Só 2 reuniões','Pix, cartão e frete prontos','Analytics desde o dia 1','Marca e loja juntas'],ztkl='Diferenciais da Loja do Zero',
 secs_tem=['<span class="rx-k">O problema</span>','<span class="rx-k">O que a Rumera faz</span>','<span class="rx-k">Como funciona</span>','<span class="rx-k">Pacotes e preços</span>','<span class="rx-k">Veja um case da Rumera</span>'],faq='rx-faq-pt')
EN=dict(pill='For Shopify stores only',zpill='For sellers without a store yet',
 zh1=f'Your first Shopify store, <em>ready to sell{SVG}</em> in up to 10 days.',
 lead='Rumera finds what is holding your sales back and fixes it: a store built to sell, a refreshed brand and the numbers to decide. All in 10 business days.',
 zlead='For people already selling on Instagram, WhatsApp or a marketplace. Rumera builds your store with payments, shipping and tracking ready, all in your name.',
 zalt='<div class="rx-hero-alt" data-m="nao"><a class="rx-btn rx-btn-ghost" href="#precos">See pricing <span class="rx-ar">→</span></a><a class="rx-lk" href="{{ rt }}/pages/contato#agenda">or book a call</a></div>',
 zfc1='Your store plan',zfc1ul='<ul data-m="nao"><li>Structure and menu</li><li>Real monthly cost</li><li>What to prepare</li></ul>',
 zfc2='Your first online sale',
 ztk=['In your name','7 or 10 business days','Upfront pricing','Only 2 meetings','Payments and shipping set','Analytics from day 1','Brand and store together'],ztkl='Store from Scratch highlights',
 secs_tem=['<span class="rx-k">The problem</span>','<span class="rx-k">What Rumera does</span>','<span class="rx-k">How it works</span>','<span class="rx-k">Packages and pricing</span>','<span class="rx-k">See a Rumera case</span>'],faq='rx-faq-en')
edit('custom_liquid_RiEqqF',PT); edit('custom_liquid_KdmEa6',EN)
out=head+'\n'+json.dumps(d,ensure_ascii=False,indent=2)+'\n'
open('templates__index.json','w').write(out)
