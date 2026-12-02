// GA4 Rumera (G-TWTER0DD2Y) via Eventos do cliente do Shopify
const GA_ID = 'G-TWTER0DD2Y';
const s = document.createElement('script');
s.src = 'https://www.googletagmanager.com/gtag/js?id=' + GA_ID;
s.async = true;
document.head.appendChild(s);
window.dataLayer = window.dataLayer || [];
function gtag(){ dataLayer.push(arguments); }
// Modo de consentimento v2 (LGPD): comeca negado e so libera cookies quando a pessoa aceita no banner.
// Negado: o Google recebe sinais sem cookie (sem ID de usuario). Aceito: medicao completa.
// O pixel precisa estar como "Nao obrigatorio" em Privacidade do cliente para carregar antes do aceite.
function rxConsent(c){
  c = c || {};
  var a = c.analyticsProcessingAllowed ? 'granted' : 'denied';
  var m = c.marketingAllowed ? 'granted' : 'denied';
  return { analytics_storage: a, ad_storage: m, ad_user_data: m, ad_personalization: m };
}
gtag('consent', 'default', Object.assign(rxConsent(init.customerPrivacy), { wait_for_update: 500 }));
api.customerPrivacy.subscribe('visitorConsentCollected', function(ev){
  gtag('consent', 'update', rxConsent(ev.customerPrivacy));
});
gtag('js', new Date());
// page_location real em todos os eventos (o pixel roda num sandbox com outra URL).
// O page_view é enviado por nós; no GA4, a medição otimizada de "mudanças de histórico" fica DESLIGADA.
var rxPage = {
  page_location: init.context.document.location.href,
  page_referrer: init.context.document.referrer,
  page_title: init.context.document.title,
  language: init.context.navigator.language
};
gtag('set', rxPage);
gtag('config', GA_ID, Object.assign({ send_page_view: false }, rxPage));

function pageOf(e){
  var d = (e && e.context && e.context.document) || init.context.document;
  return { page_location: d.location.href, page_referrer: d.referrer, page_title: d.title };
}

analytics.subscribe('page_viewed', function(e){
  var p = pageOf(e);
  gtag('set', p);
  gtag('event', 'page_view', p);
});

analytics.subscribe('cart_viewed', function(e){
  var c = e.data.cart;
  gtag('event', 'view_cart', Object.assign(pageOf(e), {
    currency: c && c.cost ? c.cost.totalAmount.currencyCode : 'BRL',
    value: c && c.cost ? c.cost.totalAmount.amount : undefined,
    items: items(c ? c.lines.map(function(l){ return { title: l.merchandise.product.title, quantity: l.quantity, variant: { product: l.merchandise.product, price: l.cost.totalAmount } }; }) : [])
  }));
});

analytics.subscribe('product_added_to_cart', function(e){
  var l = e.data.cartLine;
  gtag('event', 'add_to_cart', Object.assign(pageOf(e), {
    currency: l.cost.totalAmount.currencyCode,
    value: l.cost.totalAmount.amount,
    items: [{ item_id: l.merchandise.product.id, item_name: l.merchandise.product.title, price: l.merchandise.price.amount, quantity: l.quantity }]
  }));
});

function items(lines){
  return (lines || []).map(function(l){
    return {
      item_id: l.variant && l.variant.product ? l.variant.product.id : '',
      item_name: l.title || (l.variant && l.variant.product ? l.variant.product.title : ''),
      price: l.variant && l.variant.price ? l.variant.price.amount : undefined,
      quantity: l.quantity
    };
  });
}

analytics.subscribe('product_viewed', function(e){
  var v = e.data.productVariant;
  gtag('event', 'view_item', {
    currency: v.price.currencyCode,
    value: v.price.amount,
    items: [{ item_id: v.product.id, item_name: v.product.title, price: v.price.amount }]
  });
});

analytics.subscribe('checkout_started', function(e){
  var c = e.data.checkout;
  gtag('event', 'begin_checkout', {
    currency: c.currencyCode,
    value: c.totalPrice ? c.totalPrice.amount : undefined,
    items: items(c.lineItems)
  });
});

analytics.subscribe('payment_info_submitted', function(e){
  var c = e.data.checkout;
  gtag('event', 'add_payment_info', {
    currency: c.currencyCode,
    value: c.totalPrice ? c.totalPrice.amount : undefined,
    items: items(c.lineItems)
  });
});

analytics.subscribe('checkout_completed', function(e){
  var c = e.data.checkout;
  gtag('event', 'purchase', {
    transaction_id: c.order ? c.order.id : c.token,
    currency: c.currencyCode,
    value: c.totalPrice ? c.totalPrice.amount : undefined,
    items: items(c.lineItems)
  });
});

// Home em dois modos (tem_loja / sem_loja): evento publicado pelo tema (snippet rx-lz-home).
// home_mode_view: ao carregar a home (mode_source: padrao, link ?loja=nao ou sessao).
// home_mode_switch: quando a pessoa troca de modo (mode_trigger: formulario, seletor_pacotes, menu, rodape, fim_da_pagina).
var rxHomeMode = '';
analytics.subscribe('rumera_home_mode', function(e){
  var d = e.customData || {};
  rxHomeMode = d.modo || '';
  var p = { page_location: init.context.document.location.href, home_mode: d.modo || '', language: d.idioma || '' };
  if (d.acao === 'switch') { p.mode_trigger = d.gatilho || 'outro'; gtag('event', 'home_mode_switch', p); }
  else { p.mode_source = d.origem || 'padrao'; gtag('event', 'home_mode_view', p); }
});

// Formulários do site: Raio-X grátis e Contato viram lead
analytics.subscribe('form_submitted', function(e){
  var el = e.data.element || {};
  var url = e.context.document.location.href;
  // So conta lead nos formularios de pedido (Raio-X/Loja do Zero, Contato e Canais, PT e EN).
  // Seletor de idioma, busca e outros formularios nao viram lead.
  if (!/^(rx-raiox-form|rx-canal-form|contact_form)(-en)?$/.test(el.id || '')) return;
  // Campo-armadilha preenchido = robo: nao conta como lead.
  var hp = (el.elements || []).filter(function(x){ return x && x.name === 'contact[website_url]' && x.value; });
  if (hp.length) return;
  // Loja do Zero usa o mesmo formulário do Raio-X; a etiqueta escondida (contact[tags]) separa os dois.
  var tags = (el.elements || []).filter(function(x){ return x && x.name === 'contact[tags]'; }).map(function(x){ return x.value || ''; }).join(',');
  var origem = /loja-do-zero/.test(tags) ? 'loja_do_zero' : (/site-canal/.test(tags) ? 'site_canal' : (/raiox/i.test(el.id || '') ? 'raio_x' : (/contato/.test(url) ? 'contato' : 'outro')));
  var ev = { form_id: el.id || '', lead_source: origem, page_location: url };
  // Lead enviado da home: leva o modo em que a home estava (tem_loja ou sem_loja).
  if (rxHomeMode) ev.home_mode = rxHomeMode;
  gtag('event', 'generate_lead', ev);
});

// Cliques no botão flutuante do WhatsApp (evento publicado pelo tema)
analytics.subscribe('rumera_whatsapp_click', function(e){
  gtag('event', 'contact_whatsapp', { page_location: init.context.document.location.href, link_page: (e.customData && e.customData.page) || '' });
});
