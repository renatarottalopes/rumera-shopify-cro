# Rumera — Shopify CRO & Storefront Engineering

Design-and-build work for **Rumera**, a Shopify CRO consultancy for small e-commerce brands.
This repository is the **code side** of the project: the Shopify theme customizations, analytics
instrumentation, transactional emails, and coded presentation decks I designed **and shipped in code**.

> I'm a Senior Product Designer who builds and ships UI with code (HTML/CSS/JS, Shopify Liquid,
> Python) and AI-assisted coding — not just static mockups. This repo is a curated, code-only slice
> of a larger project (design files, images and video are left out on purpose).

## What's here

| Folder | What it is | Stack |
|---|---|---|
| [`site-tema/`](site-tema/) | Shopify storefront theme customizations across iterations (v3 → v5): sections, snippets, templates, FAQ, landing-page blocks | **Liquid**, JSON templates, CSS, JS |
| [`site-tema/*/pixel/`](site-tema/) | Custom **GA4** event instrumentation via Shopify Customer Events (leads, purchases, consent modes, before/after) | JavaScript |
| [`emails-transacionais/`](emails-transacionais/) | Transactional email templates (order confirmation, project delivered, X-ray reply) in PT/EN | **Liquid**, HTML |
| [`abordagem/`](abordagem/) | Interactive sales decks built in code — inline-editable fields saved to `localStorage`, one-click PDF export | HTML, CSS, **JS** |
| [`primeiros-passos/`](primeiros-passos/) | Client onboarding flows (GA4 / Clarity setup) as coded pages + a reusable GA4 pixel model | HTML, JS, Markdown |
| [`loja-do-zero/`](loja-do-zero/) · [`raio-x-modelo/`](raio-x-modelo/) | Coded templates for store blueprints and the free "X-ray" audit deliverable | HTML |
| [`video-canais/`](video-canais/) · [`campanha-youtube/`](campanha-youtube/) | Scene scripts and a Python helper for channel videos | HTML, **Python**, Markdown |
| `BP-Rumera_*.html` · `Trilha-Rumera-10-dias_*.html` | Coded business-plan and 10-day-sprint documents | HTML |

## Highlights

- **Shopify Liquid theme engineering** — real storefront sections, snippets and templates, iterated
  across five versions, with before/after (`orig__*`, `prev__*`) kept for traceability.
- **Analytics by hand** — GA4 measurement wired through Shopify Customer Events (lead and purchase
  tracking, consent modes), not a plug-in.
- **Design that ships** — presentation decks and client-facing documents built as living HTML/CSS/JS,
  including a self-contained inline editor and PDF export.
- **Automation** — small Python scripts to build pages and assets.

## Note

Rumera is my own consultancy brand. Media (images, video), internal business material (ad budgets,
prospecting, competitor research) and generated PDFs are intentionally excluded — this is a code
portfolio, not the full project archive.

---
*Renata Rotta Lopes — Senior Product Designer · builds & ships UI with code and AI-assisted coding.*
*[linkedin.com/in/renatarottalopes](https://www.linkedin.com/in/renatarottalopes/) · [portfolio](https://renatarottalopes.myportfolio.com)*
