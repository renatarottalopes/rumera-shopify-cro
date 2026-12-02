# Checklist interno · Montar GA4 e Clarity para um cliente

> Uso: quando o cliente recebeu o deck **"Primeiros passos (sem GA4)"**.
> Conta que cria tudo: **contato@rumera.com.br** (precisa ser conta Google).
> Tempo: cerca de 1h30 de trabalho, que entregamos em até 1 dia útil.
> Testado ponta a ponta com a loja Nuvi Beauty em 13/11/2026 (pedido de colaborador, convite GA4, convite Clarity).
> Modelo do pixel: `pixel-ga4-modelo.js`, nesta pasta. É o mesmo código que roda na Rumera, validado em 13/11/2026.

---

## 0. Antes de começar (confira tudo)

- [ ] O cliente mandou o **código de colaborador** e você enviou o pedido em **dev.shopify.com › Request a collaboration** (organização Rumera, ID 247392430). Na 1ª vez, a Shopify pede **verificação de identidade** (botão Verify).
- [ ] **Permissões a marcar no pedido** (o lojista só aprova ou recusa; ele não edita):
  - Home
  - Products: View · Create and edit · Export
  - Discounts: View, create, and delete
  - Content: Menus · Metaobject definitions/entries (View, Create and edit) · Files (View, Create, Edit)
  - Checkout and customer accounts: View and edit
  - Analytics: Reports · Overviews
  - Online store: Themes · Edit code · Blog posts and pages
  - Store settings: View customer events · Manage and add custom pixels
  - Apps and channels: Manage and install apps and channels
  - **Nunca marcar:** Orders, Drafts, Customers, Companies, Gift cards, Finance, Domains, Approve app charges.
  - Mensagem do pedido: "Olá! Aqui é a Renata, da Rumera. Este é o acesso combinado para o projeto. Qualquer dúvida, me chama no WhatsApp (11) 99535-9553." 
- [ ] O cliente **aceitou o pedido** e você abre o admin da loja dele.
- [ ] Você tem estas permissões: Loja virtual, Produtos, Arquivos, Descontos, Relatórios, Apps, Checkout e **Eventos do cliente**.
- [ ] O cliente mandou o **e-mail da loja** e ele já é conta Google. Se não for, peça para ele seguir o passo 3 do deck.
- [ ] Anote: nome da loja, domínio principal, moeda e fuso (em Shopify › Configurações › Geral).

## 1. Criar o Google Analytics (15 min)

Entre em **analytics.google.com** logada como `contato@rumera.com.br`.

- [ ] **Administrador › + Criar › Conta**. Nome da conta: **nome da loja**. Deixe o compartilhamento de dados no padrão.
- [ ] **Propriedade**: nome `[Loja] · site`, fuso **(GMT-03:00) São Paulo**, moeda **Real (R$)**.
- [ ] **Detalhes da empresa**: setor "Compras" e o tamanho real da loja.
- [ ] **Objetivos**: "Gerar leads" e "Gerar vendas on-line".
- [ ] Aceite os termos, incluindo os de processamento de dados.
- [ ] **Fluxo de dados › Web**: URL = domínio principal (sem www, se for o caso), nome "Site".
- [ ] Em **Medição otimizada**, deixe tudo ligado **menos "Mudanças de página com base em eventos do histórico do navegador"** (fica desligado, porque o pixel já manda o page_view).
- [ ] Copie o **ID da métrica** (`G-XXXXXXXXXX`).

## 2. Ligar o GA4 na loja pelo pixel (10 min)

Na Shopify do cliente: **Configurações › Eventos do cliente › Adicionar pixel personalizado**.

- [ ] Nome: `GA4 [Loja]`.
- [ ] Cole o conteúdo de `pixel-ga4-modelo.js` e **troque `G-XXXXXXXXXX`** pelo ID do passo 1.
- [ ] Ajuste o bloco de **formulários** (lead) aos formulários do cliente. Se não houver, pode deixar como está.
- [ ] Apague o bloco opcional do WhatsApp, se o tema não publicar esse evento.
- [ ] **Privacidade do cliente › Permissão**: "Análises" (respeita o aviso de cookies).
- [ ] **Venda de dados**: "Os dados coletados não se qualificam como venda".
- [ ] **Salvar › Conectar**.
- [ ] Confira se **não existe outra tag do GA4** no tema (`theme.liquid`) nem no app Google & YouTube com o mesmo ID. Isso contaria tudo em dobro.

## 3. Configurar o GA4 (15 min)

- [ ] **Eventos principais**: crie `purchase` e `generate_lead` (Admin › Eventos principais › Novo evento principal; dá para fazer antes de existirem dados).
- [ ] **Indicações indesejadas** (Fluxo › Configurar tag › Mostrar mais › Listar indicações indesejadas): `myshopify.com`, `checkout.shopify.com`, `paypal.com`, `mercadopago`.
- [ ] **Retenção de dados**: eventos em **14 meses**.
- [ ] **Dimensão personalizada**: "Origem do lead", escopo Evento, parâmetro `lead_source`.
- [ ] **Tráfego interno**: crie a regra com o **IP da Rumera** (e do cliente, se ele quiser). Deixe o filtro **em Teste** até terminar o passo 6. Ative só depois.
- [ ] **Vínculos**: Google Ads (se o cliente tiver; ele precisa aprovar do lado do Ads) e Search Console (se o site estiver verificado).

## 4. Criar o Clarity (10 min)

Entre em **clarity.microsoft.com** com o Google de `contato@rumera.com.br`.

- [ ] **Novo projeto**: nome da loja, URL do domínio principal, categoria "Comércio eletrônico".
- [ ] **Instalar**: escolha a integração com a **Shopify** (app oficial do Microsoft Clarity, modo "Clarity only"). Alternativa: tag no `theme.liquid`, carregando só com consentimento de análises.
- [ ] **Configurações › Integrações › Google Analytics**: vincule à propriedade do passo 1.
- [ ] **Mascaramento**: "Equilibrado" (padrão). Confira se e-mail, telefone e CPF ficam escondidos nas gravações.
- [ ] **Bloqueio de IP**: IP da Rumera.

## 5. Testar (15 min) · não pule

Abra a loja numa janela anônima do Chrome, com o aviso de cookies **aceito**.

- [ ] GA4 › **Tempo real** (ou DebugView): `page_view` na home e no produto, `view_item`, `add_to_cart`, `view_cart`, `begin_checkout`.
- [ ] Envie um formulário de teste e veja o `generate_lead` com `lead_source`.
- [ ] Clarity: a sessão de teste aparece em **Gravações** (pode levar até 2 horas).
- [ ] Recusando os cookies, **nada** deve ser enviado.
- [ ] Só agora: **ative o filtro de tráfego interno** (Admin › Filtros de dados › Internal Traffic › Ativo).

> Dica: o modo invisível (headless) de ferramentas de teste não carrega os pixels da Shopify. Teste num Chrome normal.

## 6. Passar a chave (5 min)

- [ ] **GA4 › Administrador › Gerenciamento de acesso à CONTA** (não só à propriedade) › + › e-mail da loja › **Administrador**.
- [ ] **Clarity › Configurações › Equipe › Adicionar membro** › e-mail da loja › **Admin**.
- [ ] Mande ao cliente:

> "Tudo pronto! 🎉 Criamos o Google Analytics e o Clarity da [Loja] e colocamos o e-mail [e-mail da loja] como Administrador. Agora é só fazer os passos 4 e 5 do guia (5 minutinhos). A primeira conversa fica marcada para [data/hora]."

## 7. No fim do projeto (entrega final)

- [ ] Confira que o e-mail da loja continua **Administrador** no GA4 (conta) e no Clarity.
- [ ] GA4: mude `contato@rumera.com.br` para **Editor** (se houver acompanhamento) ou **remova**.
- [ ] Clarity: **Sair da equipe** (ou mude para Membro).
- [ ] Shopify: remova a loja em **Shopify Partners › Lojas** (ou peça ao cliente para remover o colaborador).
- [ ] Mande por escrito:

> "Projeto entregue! Como combinado, removemos nossos acessos à sua loja, ao Google Analytics e ao Clarity. Tudo continua no e-mail [e-mail da loja], como Administrador. Qualquer coisa, é só chamar."

---

### Por que fazemos assim

- **A conta é da loja.** No GA4 e no Clarity não existe um "dono" único: quem é Administrador tem o mesmo poder. Por isso a chave fica de verdade com o cliente.
- **Pixel da Shopify, não app nem tema.** Não depende da conta Google de ninguém e sobrevive a troca de tema. Também respeita o aviso de cookies.
- **Nunca pedimos senha.** Tudo é por convite: colaborador na Shopify, usuário no GA4, membro no Clarity.


---

## Rotina da Rumera ao receber acessos (deck 1, cliente que já tem GA4 e Clarity)

1. **Shopify:** dev.shopify.com › Request a collaboration › endereço `loja.myshopify.com` + código de 4 números › permissões da lista › mensagem › **Request access**.
   - ⚠️ **Não use "Select all"** em cliente real. Marque item por item e confira o contador de cada grupo (Orders e Finance precisam ficar em `0/…`).
   - Se der erro "contato@rumera.com.br must be verified", reenvie a verificação em Organization settings. (Já verificado em 13/11.)
   - O cliente recebe "Solicitação de acesso à loja de Rumera" e aceita. Do lado dele, a Rumera aparece como **"Rumera Collaborator"**.
   - Para entrar na loja dele, faça login na Shopify com `renatarottalopes+rumera@gmail.com` (dono da organização Rumera).
2. **GA4:** não precisa aceitar nada. Chega o e-mail "Você recebeu acesso a uma propriedade…" e a loja já aparece em analytics.google.com, logada como `contato@rumera.com.br`.
3. **Clarity:** o convite fica **"Pendente"** até a Rumera aceitar. Abra o e-mail "Invitation … to join Clarity project" e clique em **Join** num Chrome logado como `contato@rumera.com.br` (de preferência num perfil do Chrome só da Rumera, para não aceitar com a conta pessoal).

> Dica: crie um **perfil do Chrome "Rumera"** com a conta Google `contato@` e a Shopify `+rumera`. Assim os aceites e logins não se misturam com as contas pessoais.
