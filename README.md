# threads-playbook

The Faceless Threads Playbook — editorial luxury sales site (Ivory · Espresso · Rose-gold).

- **Korean (default):** https://csmin0718.github.io/threads-playbook/
- **English:** https://csmin0718.github.io/threads-playbook/en/
- **/ko/ redirect:** https://csmin0718.github.io/threads-playbook/ko/

## Multi-tier value ladder (Polar · FormD Wire org)

| Tier | Product | Price | Checkout link |
|---|---|---|---|
| Free | 10-Hook & Thread Starter Kit | $0 | `free/10-Hook-Thread-Starter-Kit-KO.pdf` · `free/10-Hook-Thread-Starter-Kit.pdf` |
| $19 | The Threads Hook & AI Prompt Mini-Pack | $19 one-time | https://buy.polar.sh/polar_cl_FfuyOazgYN5q8rrRtJBKKUEP0G4LDPUl28eA5331bG5 |
| $47 | The Faceless Threads Playbook | $47 one-time | https://buy.polar.sh/polar_cl_eklcXoEMQUH1gKuVuMHYboETPuLKMnkAI0Se50WvSF1 |
| $97 | The Faceless Threads VIP System | $97 one-time | https://buy.polar.sh/polar_cl_jEFlsD4Cch8IAipqDREUxLQKgUUNXP6LKlXqC0xBS0d |
| $79/mo | FormD Wire Pro (recurring data feed) | $79/month | https://buy.polar.sh/polar_cl_94qrL5skWYoasAPBpHsh6MpaH4aSLd1tAEhYg4LIr9c |

- Polar `FormD Wire` org (id `8c33f820-3e46-430d-abf9-94e7ab1b8566`) · NH농협 settlement.
- Product IDs: Mini-Pack `96f68c57-e58d-4a6f-9483-5e26bec69399`, VIP `7ecbfc3b-fc95-4db9-bc9e-814e0495b07f`, Playbook `8a097f45-9ad4-4727-a7ff-f54c12496fd8`.
- Owner (Scott Choi, csmin0718@gmail.com) has manual benefit grants for the Playbook, Mini-Pack and VIP System + the FormD Wire Pro license.
- Partner program (“The Circle”, 30% commission): `#partner` section, apply via csmin0718@gmail.com with subject `PARTNER`.

## Files

- `index.html` — Korean page (default). Auto-redirects non-Korean / non-Seoul visitors to `./en/` unless `localStorage.tp_lang === 'ko'` or `?lang=ko`.
- `en/index.html` — English page.
- `ko/index.html` — redirect to `../`.
- `master` hub (`?master=1` / `#master` / key `SCOTT-MASTER-VIP` → `localStorage.tp_master = 1`): owner-only section listing every tier, Polar portal links, free kit downloads, promo assets and copy-paste checkout links.
- `site_styles.css` — shared editorial theme; `build_site.py` builds both pages from one template.
- `make_cards.py` — generates all PNG cards:
  - `og-card.png` (1200×630 EN), `og-card-ko.png` (1200×630 KO — root default OG)
  - `card-editorial-en.png` (1080×1080 EN social), `card-ko-promo.png` (1080×1080 KO promo), `card-formd-week.png` (1080×1080 data card)
- `free/` — free Starter Kit (KO + EN, PDF + MD).
- `ko/promo-copy-ko.md` — Korean promo copy pack (Threads/Instagram/community/Disquiet) + channel rules + EN appendix.
- `og-card.png`, `card-formd-week.png` — also used inside the page previews.

## Bundles (sources outside this repo)

- `$19` → `/workspace/downloads/The-Threads-Hook-AI-Prompt-Mini-Pack.zip` (source `/workspace/mini-pack-src/`)
- `$97` → `/workspace/downloads/The-Faceless-Threads-VIP-Bundle.zip` (source `/workspace/vip-bundle-src/` + `/workspace/playbook-bundle/`)
- `$47` → `/workspace/downloads/The-Faceless-Threads-Playbook.zip` (source `/workspace/playbook-bundle/`)
- Builder: `/workspace/build_packages.py`

## Notes

- Educational & workflow toolkit only — not investment advice. No income guarantees, no fake testimonials.
- GitHub Pages serves this repo from `main` (root, `.nojekyll`).
