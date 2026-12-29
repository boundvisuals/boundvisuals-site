# Vítor Hugo · Bound Visuals — operations repo

Source of truth for the rebrand, the website and the content automation.
Master plan (Claude Doc): https://claude.ai/artifact/CiMZbhepRpkE2qYCfgMwCw
LIVING DOSSIER (Claude Doc, PT): https://claude.ai/artifact/SSokUsyAh7x3PpswQvWo6k (doc id ce0edf0a-9970-4cf6-8e2b-82f7f036437d, body node a618e0cb-54b3). Vítor's rule: update it after EVERY decision/progress (Agora, Tarefas, Registo de decisões, Projetos…) and remind him of his tasks ahead of time. Reminder set: 2026-11-06 10:00 delete plugins. REMINDER CHANNEL (decided 2026-11-02): Claude app push notifications via scheduled tasks (Vítor has the app). Test push 2026-11-02 22:23 RECEIVED by Vítor ✅ (one-off trigger, self-disabled). Planned recurring tasks once approval page exists: Sunday evening (week to approve + his tasks), Mon/Wed/Fri evening (daily-study brief for next day), launch −2 days, queue < 7 days warning.
Talk to Vítor in European Portuguese. Generation prompts in English.
RULE (Vítor, 2026-11-02): explain every step he must do in tiny, click-by-click detail ("como se eu fosse muito burro"): exact URL, exact button names, what he should see.
RULE (Vítor, 2026-11-03): DO every Claude-side task proactively without waiting to be told; report when ready.
RULE (Vítor, 2026-11-03): crops were bad — review every crop at FULL size, composition-first (no meaningless fragments); he may supply his own crops.
CREDITS: chat got expensive; new chats start from Project doc claude/COMECA-AQUI.md + this file.
RULE (Vítor, 2026-11-02): when he answers only part of a message, end EVERY reply with what is still open/unanswered from before ("Ficou por responder/fazer"), repeating the open questions in full.
RULE (Vítor, 2026-11-19): the "Ficou por fazer/responder" list is ALWAYS NUMBERED (1, 2, 3…) so he can answer by number; or use an interactive question card (AskUserQuestion) for open questions.
RULE (Vítor, 2026-11-19): end EVERY reply with the useful links, incl. the Painel link WITH the key (?k=…). The key is NOT in this public repo: it is in the Project memory (preferences.md) and in Vítor’s old chat "VITOR HUGO | BOUND VISUALS | 2".

## Identity (decided)
- Display name everywhere: `Vítor Hugo • Bound Visuals`. Instagram handle: `@vitorhugo_boundvisuals` (changed 2026-10-31).
- Person = Vítor Hugo; studio = Bound Visuals. Communication in 1st person ("eu"), never "nós".
- Bound Visuals logo and brand are NOT to be changed. No personal logo. Signature = two lines: "Vítor Hugo" / "Bound Visuals" in the brand typeface.
- Positioning line: 3D Artist (ArchViz · Product · CGI Generalist) · AI Image & Video Specialist · Performance Ads Designer. Tools: ComfyUI · Seedance 2.5 · FloraAI · Nano Banana · Unreal · Corona/3ds Max.
- Goals: get hired (main archviz role + AI Power User), win clients, and stay visibly active/modern (public diary of work).
- Avatar: Vítor chose the GPT Image 2 half-photo/half-clay portrait (2026-10-31).
- Behance: keep both accounts (criativovitorhugo + boundvisuals), cross-credited.

## Website (decided)
- WordPress on PTServidor (cPanel user `boundvis`, IP 185.32.190.7, SSH port pending from support). Public key `claude-boundvisuals` imported in cPanel.
- Keep the current WordPress backend structure (content types, fields, admin) exactly; refresh design/SEO on top. Everything stays 100% editable in wp-admin. Theme code lives in Git; edit content in wp-admin, code via repo.
- Start from the CURRENT theme: audit its code first; evolve if lean, otherwise rebuild with same look/logic.
- Menu: Work (home: showreel + grid of auto-playing video loops, keep as today) · Lab · Services · Info.
- Images: lightbox loads original resolution with LOSSLESS compression only (pixel-identical, verified). Grid thumbnails may be sized.
- Video: thumbnail loops self-hosted; any video with a player comes from YouTube (lite facade). No paid CDN.
- Staging on subdomain, deploy via GitHub Actions. EN primary, PT secondary. Full SEO plan in the master doc (8 keyword groups).

## Current site audit (2026-10-31, via FTP read-only)
- Docroot /public_html. Theme: Stockholm 8.10 (Select Themes, commercial, 18 MB) + empty child theme → all customisation lives in theme options / page-builder content.
- Plugins: WPBakery (js_composer) AND Elementor + Qi addons, LayerSlider, Revolution Slider, Jetpack, ACF Pro (folder "advanced-custom-fields-pro-master" — check licence/updates), 3 separate custom-CSS plugins, right-click/inspect blockers, Wordfence, Limit Login, Really Simple SSL, CF7, PixelYourSite, Google Sitemap Generator, stockholm-core (portfolio post type).
- Uploads: 3.0 GB.
- Verdict: not lean → build a new lightweight custom theme that keeps the same content (portfolio post type slug, ACF fields, pages, URLs) so wp-admin stays familiar; retire builders/sliders after migration.
- Content (XML export 2026-10-31): 5 pages (Work=home, Info, Get my budget, Obter o meu orçamento, Privacy) + 36 portfolio_page items, ALL built with Elementor (WPBakery unused → removable). 12 real project pages (one per project, URL /portfolio_page/<slug>/) + 24 extra grid thumbnails that redirect to their project page via the page-links-to plugin (_links_to meta) — keep this behaviour, grid loops via post-featured-video plugin (27 mp4 in uploads). Categories: Image, Architectural, Marketing, Product, Design, Film/Animation, Concept, Digital Art, Automotive. Every portfolio item has the same SEO title "3D - Bound Visuals" (leftover SEOPress/qode meta, plugin gone) → major SEO fix.
- FTP: account claude@boundvisuals.com (home dir), secrets FTP_HOST/FTP_USER/FTP_PASS in GitHub. SSH: port 44222 exists but firewalled from outside.

## Content program (decided)
- Vítor sends: MEGA link to a project's FINALS subfolder + a one-line note. Nothing else.
- One image per post. 4:5 → single slide. Any other ratio → carousel: auto 4:5 detail crops, last slide = whole image on WHITE 4:5 (Vítor's own habit).
- Finals detection: folders named final/finals/finais/final export(s)/publicar/publish; Vítor shares the project (or a finals) folder link. Shots with numbered stage subfolders ("1 - ai…", "4 - SeedVr2 Upscale", "5 - final export"): take only the highest-numbered stage that has images (Gondomar 2 → "4 - SeedVr2 Upscale", 18 images).
- Rotate projects (A, B, C, A…); each project opens with its best image; one auto reel per project.
- 1 image post/day, reel every other day, 3–5 stories/day. Queue ~2 weeks; warn when < 7 days.
- Daily approval page before anything publishes.
- Publish order on launch day: site + Behance + CG platforms first, then Instagram/Facebook/Pinterest/LinkedIn linking back.
- Auto via API: Instagram, Facebook, Pinterest, YouTube, LinkedIn personal. Manual kit (Vítor uploads): Behance, Chaos CG Connect (CGArchitect/CG Awards no longer exist, 09/11), Indústria Criativa, LinkedIn company page until API approval.

## Brand architecture (decided 2026-10-31)
- Bound Visuals = 3D (all 3D, as since day one). Vítor Hugo = the person behind it all: all 3D of any kind + literally everything else (AI image/video, performance ads, image, video, film…) (confirmed 2026-11-02).
- ONE site, two doors: boundvisuals.com (studio: Work, Services) + boundvisuals.com/vitorhugo (AI, video, ads, Lab, CV). No subdomain, no second domain.
- Instagram is Vítor's (person-first bio, mentions the studio).

## Publishing model (decided 2026-11-02)
- MANUAL by Vítor, whenever a project is ready (robot prepares a kit): website, Behance, Chaos CG Connect (CGArchitect/CG Awards no longer exist, 09/11), Indústria Criativa (+ LinkedIn company page until API approval).
- AUTOMATIC (robot, after one-time connections): Instagram (1 post/day, reel every 2 days, 3–5 stories/day, hashtags in first comment), Facebook Page (mirror), Pinterest (pin → project URL), YouTube Shorts (reels), LinkedIn personal (2–3/week). Staggered best times, not simultaneous.
- Vítor says "project X is ready" → robot automatically prepares the manual-platform kit (images per platform + texts) and notifies him; he publishes on site/Behance/CG platforms himself.
- Something must go out EVERY day (at least a story). Need an endless-content plan (quick images/projects, series).
- QUALITY: always maximum ("extreme high quality", "chocar a malta") — never ship soft crops, banding, wrong colour space or over-compressed files on any platform.
- Approval: WEEKLY batch (Vítor approves next 7 days at once). Nothing publishes without ✅.
- Ad-hoc posts: Vítor can post himself anytime (queue unaffected) or ask Claude to publish now.
- Plan: queue builder (manifests → rotation A,B,C) → approval page on his server (/public_html/bv-fila, token, noindex; images there also serve as public URLs for the APIs) → publisher robot (GitHub Actions hourly cron, Meta Graph API via System User token, secret META_TOKEN).

## Publishing system (BUILT 2026-11-03)
- queue/week-NN.yml (date, time Lisbon, project, slides from reports/<p>/ig, caption_en/pt, approved) → .github/workflows/publish.yml (cron */30 + dispatch mode run|check) uploads used slides to /public_html/bv-fila/<project>/ (noindex) and scripts/publish.py publishes approved+due items: IG carousel + hashtags as 1st comment + FB page multi-photo. State: queue/published.json; logs reports/publish/.
- Week 1: crops REDONE BY HAND 2026-11-03 (config/crops.yml = [cx,cy,h] fractions per image; process_media.py uses them, otherwise auto crops flagged "auto-unreviewed" in process.log). Reviewed at full size, one by one. APPROVED by Vítor 2026-11-03 18:03 (all 7 days, approved: true).
- Week 1 (3–9 Nov, 19:00 daily, 7 carousels VDI/Cête/GV; 3–4 slides each) preview for approval (v2, new crops): https://claude.ai/artifact/BA2KNFmzt1a2MgLyHzJqh1. Re-run CHECK after the crop change. Approve = set approved: true in queue/week-01.yml.
- Not yet: stories, reels, server approval page, weekly push reminders, Pinterest/YouTube/LinkedIn.

## Captions (decided 2026-11-02)
- Always bilingual: EN first (hook in first ~125 chars), then PT below a separator. 14 mentions after the text. Hashtags in first comment.

## Content pillars (Vítor wants ALL, massive activity: posts, reels, stories, videos every day)
1 finals · 2 details/crops (auto) · 3 render→final slider reels (auto when base render exists) · 4 Daily study #NNN = REAL mini 3D projects (Vítor clarified 2026-11-02): Claude finds a free/licensed 3D model or scene (3D Warehouse/SketchUp near-ready models, Sketchfab CC, Vítor's own models — NO Chaos Cosmos, he doesn't have it; licence + credit checked), sends a full brief (model link, cameras, lighting/mood refs, render settings, AI/post steps, caption); Vítor does 3ds Max/Corona → AI → edit. ALWAYS 3D base + AI complement (never 3D-only, never AI-only): quick fixes on a near-ready model, his cameras, basic render, then AI + edit with full coherence between angles — "simple but beautiful" images. 3×/week (Tue/Thu/Sat), daily if easy. Styles VARY (Swiss look is NOT mandatory). MEGA: FREELANCER STUFF/3D/PORTFOLIO/Daily Study - 2026 = https://mega.nz/folder/b64hGZTD#IheHOIoJhFdssIbmGt5mUg (subfolders #001…) · 5 Seedance animated stills (near-auto) · 6 mood variations dawn/dusk/night/rain (near-auto) · 7 process/behind the scenes · 8 daily stories. Extras 9–15 APPROVED: slow zoom reels, render-or-photo, from-the-archive, colour palette carousels, weekly recap reel, then-vs-now, launch countdowns. Vítor will supply render base/clay/mask ID and animations (simple: LTX 2.5 in ComfyUI; storytelling: Kling 4.0/Seedance). Weekly calendar + 40 daily-study ideas + folder-name convention in the Dossier. Folder convention APPROVED: per shot, extra material in folders numbered 0 with keyword ("0 - render base"/raw/base, "0 - clay", "0 - mask id"), "video"/"anim" for animations, root folder "daily study/#NNN - …". Final = highest-numbered stage (ignore stage 0). Vítor: "faz tudo do teu lado e lembra-me com antecedência" — Claude prepares LITERALLY everything: calendar, texts, copy, captions, instructions, links, briefings.
- API limits to respect: polls/quiz/link stickers and Instagram-library music cannot be added via API → those stories are manual; reels get royalty-free audio baked in.

## Instagram hashtags (decided 2026-11-02)
- Caption stays clean (text + 14 mentions). Hashtags go in Vítor's FIRST COMMENT, posted by the robot right after publishing: 26 fixed + 4 rotating of 11 (max 30).

## Instagram crops (decided)
- Claude composes each carousel's detail crops by eye (composition-first: subject + context, no fragments) and writes them in config/crops.yml BEFORE an image enters the queue; any image without an entry gets auto crops that are NOT to be queued until reviewed. Auto picker (edge energy) produced meaningless fragments, do not trust it. If Vítor puts his own 4:5 crops in the finals folder, his win.

## Access (working, 2026-11-02)
- SSH not usable from GitHub (PTServidor whitelists fixed IPs only, port 1082). Path: FTP for files + WP REST API as user `claude-robot` (role Editor, Application Password; secrets WP_USER, WP_APP_PASS) — verified 200 by wp-check.yml. cPanel Terminal for rare manual commands.
- portfolio_page is NOT exposed in REST (stockholm-core) → small mu-plugin via FTP needed to expose it + ACF/meta.
- gh: use REST (`gh api .../dispatches`), GraphQL blocked; secrets list not readable.

## Done by Vítor (2026-11-02)
- Old handle replaced everywhere. LinkedIn: minimal changes, kept mostly as is for now (drafted texts stay in master doc §7, parked).

## Brand assets (received 2026-11-02, branch `assets`, folder brand/)
- Colours: #0b0c0c (black), #c5c1b7 (warm grey), #e5e5e3 (light). Typeface: Visby CF (woff2 in brand/fontes) + Poppins in the budget doc. Logo SVGs 01–21 (01/04/07/10/19 dark, 02/05/08/11/20 grey, 03/06/09/12/21 light).
- InDesign packages (IDML+INDD+PDF+links): orcamento, CV long + short (short "por editar info igual ao long"), cover letter 2025, portfolio 3D / AI / All 2025. Manual de identidade only as .ai/.pdf (49 MB).
- Robot: fetch-brand.yml (MEGA folders → assets branch).

## Site design (2026-11-02)
- Vítor rejected canvas A/B/C AND prototype v1 (https://claude.ai/artifact/VVfwDYmV3hBvQNZEcMy87f). DECIDED: the new site must look very close to the CURRENT live site — same look, rebuilt lean, then refined. Rule (Vítor): improve everything (faster, more beautiful) but keep the essence; any visible change must be justified ("better because X/Y") — list each change with its reason when showing staging. Reference = docs/current-site-spec.md (measured in Vítor's browser pane; GitHub headless screenshots hang on this site).

## Live changes log
- 2026-11-02 19:36 SEO mu-plugin bv-seo.php LIVE (/public_html/wp-content/mu-plugins). Verified titles/descriptions on home, Vivendas Cête, Corim. Undo: deploy-mu.yml action=remove-mu target=production.

- 2026-11-02 20:48 bv-seo.php home description updated to brand definition ("Vítor Hugo's 3D brand… architecture and product"). A broken upload was blocked by the robot's PHP syntax check; live verified OK.

## Housekeeping rule (Vítor, 2026-11-02)
- Always delete what is no longer needed (staging copies, parked theme files on the server, test files, robots that served once).

## DECISION 2026-11-02 19:02 — site stays as is
- Vítor keeps the current Stockholm/Elementor site and wp-admin exactly as today; he keeps editing it himself. New theme (theme/boundvisuals) is PARKED, not to be deployed to production.
- Claude only does important, invisible changes on the live site, each approved first: SEO (titles/descriptions/schema via a small mu-plugin, test on /novo first), speed/security cleanup (list for Vítor), no design changes.

## Staging + theme (2026-11-02, parked)
- Staging: https://www.boundvisuals.com/novo (Softaculous staging, DB boundvis_wp246, noindex on). Robot REST access verified there.
- Theme code: theme/boundvisuals (no builder on front end; reads portfolio_page + Elementor JSON blocks, pfv_featured_video_uploading video ids, _links_to redirects). Parked theme removed from staging server; deploy-theme robot deleted (code stays in git only).
- Changes vs current site to present with reasons: Visby CF for nav/body too (brand typeface, one font family less); header turns solid on scroll; loops play only when visible; lightbox with original file; prev/next project links; real SEO titles/descriptions + schema; Maionese credit removed (new theme); icon fonts/reCAPTCHA/builder CSS not loaded.

## Pinterest/YouTube/LinkedIn API facts (checked 2026-11-03)
- Pinterest: new apps start in Trial access; pins created are visible only to the app owner until Standard access is approved (screencast of OAuth + pin creation required, typically 1-2 weeks; community reports, confirm in Pinterest developer portal).
- YouTube Data API: videos.insert costs 1 unit of the uploads bucket, max 100 calls/day (per Google docs page); unverified-project private-upload rule not stated on that page, verify in console.
- LinkedIn personal posting: self-serve product Share on LinkedIn, scope w_member_social, no partner review, up to 4 images, no video, tokens last 60 days, no company page needed (third-party source, confirm on Microsoft Learn).

## Pending from Vítor
- Speed cleanup step 1: DONE on staging + LIVE 2026-11-02 (verified). Delete after a few days: WPBakery, LayerSlider, Slider Revolution, Select Twitter Feed, Select Instagram Feed, Disable Right Click Images, Inspect Element Console Blocker, WordPress Importer. Delete them after a few days without issues.
- Speed cleanup step 2: VERIFIED on staging 2026-11-02 (GA now 1×, Info icons intact) → DONE on live too: GA Google Analytics (same G-9CWHCJLG72 tag loaded twice → visits counted double), Simple Social Icons (Info icons come from Elementor), Health Check. KEEP: 360 panorama (1 widget), Qi addons (contact form widget), page-links-to, post-featured-video, CF7, cookie box.
- Findings: Stockholm itself loads 44 files/page; server nginx, no page cache; HTML takes ~1.6–1.8 s to generate. WP Super Cache: Vítor DECLINED (2026-11-02) — do not propose again unless he asks.
- MEGA links per project (sent: Vivendas Cête, Gold Village, Apartamentos Gondomar 2; in progress: School Building, 10 Moradias SFM, Corim, Vivendas Aveleda, Apartamentos Cete 2026, Casas Mouriz Respirar Arte).
- Meta app "Bound Visuals Publisher" CREATED 2026-11-02 (use cases: Instagram content + Page). CONNECTED 2026-11-02: META_TOKEN valid, never expires, scopes OK. Page 102995032197827 (Bound Visuals) ↔ IG 17841450386900546 (@vitorhugo_boundvisuals) — in config/program.yml. Pinterest/YouTube/LinkedIn integrations: Vítor wants them NOW (2026-11-03). Launch kit texts for VDI/Cête/GV in docs/kit-lancamento-3-projetos.md; Vítor publishing manual platforms on 2026-11-03. TOP PRIORITY for Vítor (2026-11-02: "calendarizar e começar a bombar").
- Rewrite all brand docs, portfolio documents and CV (1st person, new positioning).
- Instagram profile: done by Vítor (2026-11-02); highlight covers still to design.

## Parked (never forget — raise after current phase)
- AI Build Lab: analyse the 120 ideas (PDFs + xlsx) and pick ones that serve the portfolio.
- Themed viral/pleasant Instagram + TikTok accounts; YouTube/other revenue; fully automated revenue content; cross-alias linking to Vítor.
- TikTok for the main account.
- Paid teaching offer.
- Pinterest, Facebook, Indústria Criativa strategy.
- LinkedIn final texts (headline, About, experience) — Phase 1.

## Repo layout
- `projects/registry.yml` — one entry per project (MEGA link, note, publish flag, status).
- `config/program.yml` — the content program rules above, as data.
- `scripts/` — ingest (MEGA) and media processing.
- `.github/workflows/` — robots.

## RULES added 2026-11-03 21:20 (Vítor)
- EVERY reply ends with (1) list of links to all docs/pages created (Master plan, Dossier, approval pages, briefings, repo, MEGA) and (2) the FULL list of everything agreed and still open since the beginning. Vítor wants everything automated; he will NOT publish manually. Show produced work continuously (daily study briefs etc.).
- Links: Master plan https://claude.ai/artifact/CiMZbhepRpkE2qYCfgMwCw · Dossier https://claude.ai/artifact/SSokUsyAh7x3PpswQvWo6k · Week 1 feed approval https://claude.ai/artifact/BA2KNFmzt1a2MgLyHzJqh1 · Stories+reels week 1 https://claude.ai/artifact/4PK3eSRaENXSbapLzqkNT2 · Daily study briefs docs/daily-study-briefings.md · Daily Study MEGA https://mega.nz/folder/b64hGZTD#IheHOIoJhFdssIbmGt5mUg · Repo https://github.com/boundvisuals/boundvisuals-site

## INSTAGRAM BLOCK (2026-11-03 ~21:20) — OPEN
- Graph API returns code 4 / subcode 2207051 ("Restringimos determinadas atividades…", action blocked) on container creation WITH caption (single+caption error; carousel parent+caption returns id 0 / status error 2207032; children and no-caption parent OK). Cause: too many test containers/same captions from my check runs. Day-1 feed post (Duas Igrejas, due 19:00) NOT published.
- publish.yml DISABLED (manual disable via API) to stop further attempts. Re-enable with: gh api -X PUT repos/boundvisuals/boundvisuals-site/actions/workflows/publish.yml/enable
- Next: Vítor checks the Instagram app notice (Settings > Account status / "Ação bloqueada") and taps "Tell us if we made a mistake"; wait 24h; then ONE single test, never more check-mode runs. Do not run meta-check container tests again. publish.py now retries container creation (id 0) and shows error detail.
- Hand crops done for Gondomar 2 and second batches of VDI/Cête/GV (config/crops.yml); stories/reel generated for Gondomar 2 (reports/apartamentos-gondomar-2); Daily Study #001–#003 briefs in docs/daily-study-briefings.md.

## PAINEL (built 2026-11-03 23:30) — Vítor's single place for everything
- https://www.boundvisuals.com/painel/ (private: key link /painel/?k=KEY sets a 1-year cookie; repo holds only the sha256 in painel/config.php; the key was given to Vítor in chat). PWA: installable on Windows (Edge/Chrome → install) and phone (Add to home screen).
- Tabs: Hoje (alerts, KPIs, today, networks, robot log), Calendário (all feed/stories/reels; "Aprovar dia"/"Aprovar tudo" → api.php writes store/approvals.json.php), Tarefas (docs/tasks.yml; ticks stored server-side), Projetos (registry + counts), Links.
- Robot .github/workflows/painel.yml (push on queue/reports/tasks, cron */10, after each publish run): applies panel approvals to queue/*.yml, builds data (scripts/build_painel.py), uploads via FTP. Page polls every 15 s. No Claude credits needed to stay updated.
- RULE CHANGE (Vítor chose option A 2026-11-03): links + open lists live in the Painel; replies stay short and end with the Painel link + only what is new. Keep docs/tasks.yml as the master task list (update it whenever something is agreed/done).
- No repeated tests ever (Vítor 2026-11-03: "não faças testes… faz publicação direto"). Budget credits: heavy work in robots, not chat.

## STATE 2026-11-04 (read this first in autonomous sessions)
- STAND-BY: nothing publishes until 06/11 11:35 (cooldowns in queue/published.json). Calendar shifted +3 days; first post = Duas Igrejas front, 06/11 19:00 (approved). Everything else UNAPPROVED; Vítor reviews one by one in the Painel (crops must be accepted/edited before a single approve).
- Instagram: captions refused via API (account restriction after my tests). Fallback: post without caption, caption copy-ready in the Painel. Captions = EN — PT + 14 mentions + 5 hashtags (IG limit is 5/post since Dec 2025); other 25 hashtags as 5 comments of 5 (copy-ready in Painel; robot posts them spaced when API allows).
- Media URLs carry ?v=<sha1> (IG caches by URL). Ingest never wipes stories/reels; previews regenerated on ingest.
- Painel (painel/app.html + api.php, robot painel.yml): spaces Vítor Hugo / Bound Visuals; tabs Início, Ideias (numbered, filters, threads; hourly task answers), Projetos pessoais, Portfólio (+PDF button, scripts/build_portfolio.py, portfolio.yml), Oportunidades, Perfil, Tarefas, Links; BV: Marca (IG stats, feed preview), Calendário (approve/unapprove everywhere, crop editor 4:5 + 9:16 stories, caption editing, undo bars), Conteúdo (15 pillars, week, 40 ideas), Projetos, Estúdio (Daily Study). PT/EN switch. Instant robot via GitHub token saved by Vítor. Search Ctrl+K. Quick-capture + button.
- Reels: house style = scripts/reel_styles.py "series" (slow, 12 s per image, landscape pans edge to edge, whole project covered, 4 images per reel); new reels auto-scheduled (queue/social-week-90-reels.yml).
- Scheduled tasks: hourly "responder às Ideias" + "sessão automática" DISABLED 05/11 (Vítor: save credits). One-off reminders 06/11 kept. Robots (GitHub, free) keep running.
- NOTIFICATIONS (05/11): Painel Web Push (painel/push.php, VAPID keys created on the server in store/vapid.json.php; empty pushes, SW fetches push.php?a=notif). Robot painel.yml runs scripts/notify.py → store/notify.json.php → calls push.php?a=run (each id sent once; quiet 23–08). Vítor enables per device (Início → Ligar notificações).
- 05/11: notify.py also pushes "Publicado no Instagram: <projeto>" (last 6 h, from queue/published.json; says if it went without caption + where to copy it) and "Ainda não saiu" when an approved feed post is >45 min late. Ligar redes page = painel/ligar.php (OAuth tokens in store/oauth.json.php). Oportunidades: 'Onde procurar' + Claude leads in docs/opps-sources.yml; kits in docs/kits/<id>.md once Vítor adds opps (docs/opps.json pulled by painel.yml). Daily Study briefs written up to #039 (2 fev). 06/11 first post checked ready (3 slides 1080×1350, approved, publish.yml active).
- Vítor will also make his own videos (LTX 2.5 / Seedance / Kling) in a "video"/"anim" subfolder → TODO: assemble into reels.

## PERSONAL SITE + PRINT PORTFOLIO (2026-11-04)
- Vítor: two sites linked to each other. DECIDED (by Claude, Vítor delegated): boundvisuals.com/vitorhugo (static folder /public_html/vitorhugo, no subdomain → same domain authority, zero setup). Built by scripts/build_vitorhugo.py, deployed by portfolio.yml (also copies PDFs to /vitorhugo/files). noindex until Vítor approves. 3D Architecture links out to boundvisuals.com.
- Portfolios/CV: white print-friendly pages, images NEVER cropped, links everywhere (index with page numbers, tel/mail/web), no "Bound Visuals" branding (only as site/employer), all 14 full LinkedIn recommendations. Vítor: "faz o que achares melhor, nem me perguntes" — modern, attractive, different.

## CLAUDE TASKS (05/11 20:45, Vítor: "liga as tarefas, usa só o necessário")
- "Avisar o Claude" button REMOVED. Scheduled tasks back on: "responder às Ideias" hourly :56 on Sonnet (cheap); "sessão automática" every 3 h (08–23 Lisbon, :26) on Opus. Keep each run lean; stop early if nothing to do.
- Actions storage hit 90% (artifacts): ingest artifacts now kept 1 day; all old artifacts deleted 05/11.

## ACTIONS MINUTES (06/11) — free 2000 min/month EXHAUSTED 05/11 23:40 (≈2280 used; private repo). All jobs fail "spending limit". Vítor asked to pick: small budget / public repo / wait for cycle (task v-gh-minutes). Crons cut: publish only at queue slots (UTC = Lisbon winter; shift 1 h earlier on 29 Mar), painel 4×/day + dispatched by publish and api.php, stats 1×/day. Keep new robots minute-cheap.

## FREE ROBOTS (05/11, Vítor: "robôs mecânicos só, o máximo")
- .github/workflows/robots.yml (06:41 + 15:17 UTC): scripts/hunt_opps.py (RemoteOK, Arbeitnow, Jobicy, Himalayas, WWR → docs/opps-auto.yml + docs/kits/auto-*.md templated kits; shown in Painel Oportunidades), scripts/watchdog.py (sites, personal-site links, PDFs, SSL, Meta token, queue horizon → docs/watchdog.json; card in Início), Sunday backup of Painel store (no secrets) → backups/painel/, Monday PDF/site rebuild. notify.py pushes watchdog failures + new leads. No AI in robots (Vítor declined GitHub Models).

## NO REPEATS + APAGAR (05/11 23:00, Vítor)
- RULE (corrected 23:15): never publish IDENTICAL things — feed: same image never posted twice; stories: no visually identical story (dhash) and not the same image twice in one day; stories MAY reuse images from posts. Twins horizontal→vertical in config/twins.yml (Gondomar 2: 10→11, 14→17, 8→9): vertical used, horizontal never on IG. Teaser 'a' only when a real detail slide exists.
- Apagar: Painel 🗑 on posts/stories/reels and per slide → api.php?a=delete → store/deleted.json.php → docs/deleted.json → dedupe_queue.py removes from queue (undo supported).

## SERVER CLOCK (06/11) — publishing moved OFF GitHub Actions
- painel/cron.php runs on PTServidor via cPanel cron every 5 min (php -q /home/boundvis/public_html/painel/cron.php): publishes approved+due items from store/data.json.php (+ live approvals/deletions), IG feed (caption, fallback no-caption + 1st comment) + FB mirror, stories, reels, spaced extra hashtag comments, push notification, daily IG numbers (store/ig_stats.json.php), and starts the GitHub painel robot once 5 min after the last Painel click (store/robot_dirty). State store/published.json.php → merged into queue/published.json by painel.yml. api.php overlays server publish status.
- GitHub schedules removed (publish/painel/stats); robots.yml 1×/day. painel.yml uploads store/meta.json.php (token from secret), bv-fila media and cron.php.
- 06/11 09:57 SERVER ROBOT LIVE: ~/bv (micromamba env ~/bv/env py3.12+pillow+ffmpeg, repo clone ~/bv/repo via deploy key ~/.ssh/bv_deploy over ssh.github.com:443). cPanel cron every minute: bash $HOME/bv/repo/scripts/server_run.sh >> $HOME/bv/run.log 2>&1 (pull → apply Painel stores → dedupe/teasers → build Painel in place → copy bv-fila → php cron.php publish → push back). Meta token stored by Vítor in store/meta.json.php (195 chars). GitHub Actions no longer needed for the clock; Vítor refuses to pay anything.
- 06/11 10:40 server does EVERYTHING (GitHub only stores code): server_run.sh (every minute) + server_ingest.sh (MEGA via pure-Python scripts/mega_public.py → ~/bv/src/<id> JPEG q95 ≤5000px cache → slides/previews/stories/reels into ~/bv/outbox → merged by server_run) + server_rerender.sh (crop edits) + daily hunt_opps/watchdog/finals-cache + Monday server_portfolio.sh (Chromium via playwright with conda-forge libs, PW_LOWPROC single-process; 14 PDFs OK 10:37). Shared host caps threads: all libs single-threaded, ffmpeg -threads 2. Deploy key added by Vítor; meta token in store/meta.json.php.

## STORY RULE (Vítor approved 06/11 12:19) — scripts/make_teasers.py, enforced every minute from tomorrow on
- Every feed day: 10:00 HOJE·19:00 (detail of the post) · 12:00/15:00/17:30 up to 3 stories of the SAME project (different images, not the post image, each crop once, dedupe-aware) · 19:00 post · 20:30 NOVO NO FEED. Other-project stories removed from post days. Pool runs thin from ~21/11 (only 4 projects ingested) → more MEGA projects fill it automatically.
- 06/11 fix: cron.php refused php-cgi ("cli only") → nothing published until 11:49.
- 06/11 12:30 Vítor: NO archive/old images (portfolio is being renewed). Gaps filled by (a) colour-palette stories (auto, make_palette via make_teasers, one per image ever, after real crops run out) and (b) MORE story crops per image — DONE 06/11: 19 zero-story 4:5 finals got 2–3 hand crops each in config/story_crops.yml; make_social renders every story_crops entry (also for stems without post crops); server_run.sh re-renders projects whose story_crops changed in git (cache ~/bv/in/story_crops.last.yml).
- 06/11 12:45 Vítor: "quaisquer outras ideias, chuta e executa". MOTION STORIES: scripts/make_motion.py renders on the server (bg, flock, 1 per minute run) a 10 s 1080x1920 pan/push-in per final from ~/bv/src full-res → reports/<p>/story/motion-<stem>.mp4 + .jpg cover (git-ignored, server only). make_teasers fill order per post day: crops → motion → palette. cron.php posts .mp4 stories as video STORIES; Painel shows them as <video>.
- 07/11 Vítor: HOJE/NOVO NO FEED stories now have their own crop editor (Painel ✎ Editar enquadramento, 4:5) → api kind "teaser" → config/teaser_crops.yml {teaser-DATE-k: {stem, crop}} → make_teasers renders from full-res ~/bv/src (marker .<file>.crop avoids re-render). make_teasers now also processes TODAY (so edits apply same day).
- 07/11 RULE (Vítor): APPROVED = FROZEN. dedupe_queue and make_teasers never drop/move/replace an approved item (only Vítor's own deletions or his own crop edits change it). New content only fills unapproved/free slots. He can approve any time.

## RULE 09/11 (Vítor, explicit): NEW PROJECT ⇒ REBUILD THE CALENDAR
- Whenever Vítor hands over a new project (MEGA link), Claude ingests it, hand-composes crops, then REBUILDS everything not yet published from the next day (inclusive) so all projects are mixed in rotation (A,B,C,D…). Claude itself UNAPPROVES the affected future items (this overrides "APPROVED = FROZEN" only for this case, on Vítor's explicit standing order); Vítor then re-approves in the Painel. Never touch anything already published; today's remaining slots only if Vítor says so.
- School Building (Swiss-German part, WebP finals) announced 09/11 10:26: starts 10/11 as soon as the MEGA link arrives; if link arrives late, start at the next free day.

## RULE 09/11 (Vítor): PORTFOLIO PDFs ONLY ON REQUEST
- The weekly Monday portfolio rebuild is REMOVED for good (a hung Chromium blocked the server 5 h). When Vítor asks to update the portfolio/CV, Claude writes a new value (date/time) into config/portfolio_request.txt and pushes → server_run.sh runs server_portfolio.sh once (45-min hard stop).
- Before stopping any other recurring task Claude considers redundant, ask Vítor first (he said so 09/11).

## RULE 09/11 14:49 (Vítor): NO MORE PUBLISHING KITS
- Vítor does ALL manual-platform work himself (site, Behance, Chaos CG Connect, Indústria Criativa, LinkedIn company page). Claude no longer prepares kits, texts or image sets for them and does not offer to. Project kit files and the Painel "Kit para publicar" block were deleted. (Opportunity kits in docs/kits/ for the Oportunidades tab are a separate feature, untouched.)
- Earlier mentions of "Vítor says project X is ready → robot prepares the kit" are VOID. When he sends a MEGA link, Claude only ingests, hand-crops and rebuilds the calendar.

## 09/11 16:00 — REPO PUBLIC + HEAVY WORK ON GITHUB (Vítor approved)
- Repo is PUBLIC (Vítor accepted images/captions visible; history scanned: no secrets). Actions minutes are free/unlimited now.
- .github/workflows/heavy.yml = new projects (registry entry with MEGA link and no reports/<p>/ig), post/story crop changes (push of config/crops.yml or story_crops.yml, incl. Painel edits pushed by the server) and on-demand reels: runs scripts/server_ingest.sh on the runner and commits reports/. Dispatch: projects="id id" reels=1.
- PTServidor keeps ONLY: publishing (cron.php), Painel build + api, teaser/motion/palette stories (need ~/bv/src + env). server_rerender.sh is a no-op; server no longer auto-ingests. Server repo clone is shallow (--depth 1).
- Removed workflows: publish, meta-check, probe, stats, audit-site, painel, ingest, make-social, preview-finals. portfolio.yml is dispatch-only.
- Server crash causes fixed 09/11: git add with a missing pathspec (server never pushed), OOM in process_media (BV_LITE=1), hung Chromium 5 h (45-min cap, portfolio on request only).

## RULE 09/11 22:30 (Vítor): STRICT ROTATION — scripts keep projects mixed
- Feed calendar = strict cycle over ALL projects with posts left (SB, Gondomar 2, Duas Igrejas, Gold Village, Cête, repeat), never the same project two days running, each project keeps its own image order (best first). Reels also rotate (every other day, not the post's project). Rebuilt 09/11 22:30 for 10/11–27/12 (script logic in git history: /tmp/remix.py idea = cycle pointer skipping exhausted projects). Future stories/reels were wiped and regenerated by make_teasers for the new posts; store approvals reset (queue/approvals_reset.txt) so nothing stale stays approved. Re-do whenever a project is added/removed.

## 10/11 — alternative stories + live app
- make_teasers: every post day gets 1 ALTERNATIVE story (17:30; alternates motion video / colour palette; palette if no motion file yet), 2 crops at 12:00/15:00. Approved days stay frozen (Vítor unapproves a day to get it). When crops run out, extra slots fill with motion/palette.
- Painel: polls every 5 s + on focus; api.php sends app_v (mtime of app.html) and open apps reload themselves when the code changes (not while a modal is open). ALWAYS run a local `build_painel.py build` before pushing (a build crash = app frozen, happened 10/11).
- sync-slides keeps only slides of the current crop set; stale teaser_crops (stem of another project) are ignored.
- LinkedIn DAILY (Vítor 10/11, has traction): cron.php posts every day, weekdays ≥08:45, weekends ≥10:30 = the newest feed post already out on Instagram and not yet on LinkedIn (yesterday's 19:00 post). Old Tue/Thu/Sat rule void.
- LinkedIn captions (10/11): queue items carry caption_li (EN, 3–5 lines, 1st person, process/decision); cron.php uses it (falls back to caption_en); editable in the Painel post modal (api a=caption {key, li}). Write caption_li for every NEW feed post when a project is ingested. Only claim what is visible/true (no invented client facts).
- RULE (Vítor 10/11): recommendations ALWAYS complete, full text, verbatim, everywhere (PDFs, personal site, anywhere). 15th added 10/11: Jordan Summers (his direct supervisor at GrowthHit), first in docs/cv.yml. Site + PDFs only update on a portfolio request (config/portfolio_request.txt).

## IDEA 10/11 (Vítor): VIEWPORT STORIES
- Prints/screen recordings of the 3ds Max viewport (wireframe, clay, modelling, cameras) to drop into stories at random, as proof the 3D is really his. Pillar 7 (process/behind the scenes). Task v-viewport-captures in docs/tasks.yml; remind him on every Daily Study brief and when a project is handed over. Source: MEGA subfolder "viewport" (per project or FREELANCER STUFF/3D/PORTFOLIO/Viewport). TODO when files arrive: ingest as story pool (9:16, images 1080x1920 on dark #0b0c0c, videos ≤15 s), insert at random free story slots on non-post-heavy days, never identical twice; unapproved until Vítor approves. Stand-by for the 3 other auto stories still applies.

## 19/11 — ANTIVIRUS INCIDENT + PRIORITY (Vítor)
- 19/11 15:18: PTServidor's Imunify360 flagged painel/api.php as "php.dropper" (false positive; signature SMW-INJ-CLOUDAV-php.dropper.net-PHPTRP2-4) and "cleaned" it to 27 lines → Painel showed zeros, nothing published (also: approvals had run out on 18/11, nothing approved from 19/11). Fix: write_store() builds the "<?php exit; ?>" guard line at runtime; server_run.sh now self-heals api.php (<200 lines → restore from git, flag ~/bv/api_healed.flag → push alert). Vítor sent the whitelist ticket to PTServidor 19/11. Server clone ~/bv/repo is a FRESH clone since then.
- notify.py: new push "Faltam aprovações" when fewer than 2 days of feed posts are approved ahead.
- PRIORITY (Vítor 19/11): finish ALL projects ASAP. STAND-BY until then: mood variations, Daily Study (#001/#002…), viewport captures. Remind him once the projects are done. Typo "tequniques" in Jordan Summers' recommendation corrected to "techniques" on his instruction (19/11) — site/PDFs update on next portfolio request.
- Housekeeping: Vítor said ALWAYS delete what we do not need and takes much space. Old Softaculous backups already deleted by him; /novo staging (~3 GB) to be removed via Softaculous (his OK 19/11).
- 19/11 Vítor: FREE RULE — improve the Painel, the personal site and the robots proactively, WITHOUT asking. LinkedIn = normal posts only (no video/reels, his decision). Painel Calendário has "Aprovar próximos 7 dias". Open question left for him: personal site still noindex (ask once when he reviews it). MEGA folders named TODAS/TODOS/ALL (copies of all finals in one folder) are ignored by the ingest (mega_public.py pick); the 18 TODAS_* leftovers of Gondomar 2 were deleted 19/11 (Vítor: only what is scheduled or published matters).

## IDEA 20/11 (Vítor): ÂNGULOS FORA DA CAIXA (storytelling) — pillar "Signature angles"
- Vítor quer, ALÉM das imagens básicas/obrigatórias de cada projeto, criar ângulos e composições que mais ninguém faz (ser conhecido por isso) e fugir ao "tudo na internet parece AI". Exemplos dele: POV de dentro do carro a olhar/fotografar a casa; super wide de alguém que segura a câmara e se fotografa. É um ADICIONAL (não substitui as básicas).
- Estado: a DISCUTIR com ele (20/11). Stand-by de produção até acabar os projetos (prioridade 19/11). Quando arrancar: por projeto, 2–3 "signature shots" com brief (cena, câmara, lente, quem/o quê no quadro, luz) + prompt EN; base 3D + AI para coerência com o projeto; entram como pilar próprio (carrossel/post) e na secção Lab/Vítor Hugo do site. Task v-signature-angles em docs/tasks.yml.

## NOTAS 02/12 (Vítor, caderno) — ver docs/caderno-2026-12-02.md
- Daily Study: focar em imagens/vídeos FÁCEIS e/ou RÁPIDOS, atraentes, fora da caixa; incluir 3D de produto, filme e publicidade (imagem e vídeo). Aplicar quando o Daily Study sair de stand-by.
- Novas ideias (guardadas em Projetos pessoais, stage ideia): triagem + atualização de portfólios, animações de todos os projetos, portfólios de produto/automóvel/game assets (Blender) e Unreal (3 vertentes), UV/Substance, app de download+categorização de modelos 3D, script de câmaras 3ds Max, taxonomia "o que é o Vítor Hugo".
- Unknown Client Challenge (CGconnect, Veras): prazo prorrogado a 5/12; ver task v-unknown-client.

## IDEA 02/12 (Vítor): JOGOS INFINITOS COM AI
- Jogos de PC em formato de franquia em que a AI gera conteúdo sem fim. Exemplo dele: jogo de detetive de crimes; resolves um caso e a AI gera automaticamente novos crimes, locais e cenários, sempre diferentes. Estado: ideia (stage ideia, id jogos-infinitos em personal-projects.yml), stand-by. As outras ideias de AI (AI Build Lab, contas virais IG/TikTok, YouTube/revenue, vincular ou não ao criador) já estavam em "Parked".

## DECISÕES 03/12 (Vítor)
- TAXONOMIA FINAL "O que é o Vítor Hugo" (substitui as 7 categorias propostas a 02/12): 3 categorias. 3D → static, film. AI → film, advertising, animation, ads, image, video, audio. MULTIMEDIA → design, performance ads design, image, video, web, app, software. (Híbrido deixa de ser categoria.)
- CGconnect "The Unknown Client Challenge": CANCELADO. Não perguntar mais, não lembrar. Tarefa v-unknown-client removida.
- Script de câmaras 3ds Max: referência = CameraMax (Jake Denham): grelha de miniaturas ao vivo, troca com um clique, resolução memorizada por câmara, nomes organizados, overlays de composição. Stand-by.
- Modelos 3D: guardados no computador do Vítor (não servidor/MEGA). A app de download+categorização corre no PC dele.
- SITE PESSOAL (boundvisuals.com/vitorhugo): redesenhar super minimalista e super clean, bonito. Ver scripts/build_vitorhugo.py.

## RULE 03/12 (Vítor): MODELO E ESFORÇO EM CADA TAREFA
- Em cada resposta/tarefa, dizer qual modelo (Sonnet 5.5 ou Opus 5.5) e que esforço (baixo/médio/alto) são precisos para o passo SEGUINTE, sempre a pensar em poupar créditos/usage. Regra geral: Sonnet 5.5 para registar, atualizar listas/docs, publicar, ajustes pequenos; Opus 5.5 só para design/código novo complexo ou decisões difíceis.
- Referências do site pessoal (Vítor 03/12): danlemperle.com, borisov.design, julienpianetti.com. O WebFetch só dá texto: abrir SEMPRE no navegador do computador dele (Claude_Browser, request_access) para as ver. Estilo comum: grelha de imagens quase sem margens, cabeçalho minúsculo, pouco texto, + efeitos.

## ESTADO 03/12 (fim do chat 3 → chat 4) — SITE PESSOAL LIVE
- boundvisuals.com/vitorhugo (EN) e /pt/ estão LIVE com o desenho novo (claro por defeito, cabeçalho minúsculo, grelha masonry 3 colunas, loader, cursor, claro/escuro, relógio de Lisboa). noindex AINDA ligado (perguntar quando o Vítor aprovar).
- Grelha = 162 miniaturas, filtros Tudo / 3D ↗ / AI / Foto / Vídeo / Web / Design. 3D (55, só Bound Visuals) = links para boundvisuals.com (bv_url por projeto no registry quando houver URLs). AI (30), Foto (49), Web (13, 5 loops), Vídeo (12, 3 loops reais + 9 stills de vídeo do PDF), Design (3) abrem no próprio site (lightbox; vídeos tocam lá dentro).
- Fonte do conteúdo não-3D: docs/cv-source/media/mm/ (catalog.json = ficheiro, cat, legenda; loops .mp4 8 s sem som + .jpg de capa), extraído do "Portfolio_2023_ALL_en.pdf" e da pasta GROWTHHIT/A Usar do PC do Vítor (pasta "antigo/EN/PORTFOLIO + CV_en", ligada via ponte do dispositivo). O 3D ANTIGO nunca entra ("o 3D caga"); só o 3D recente da Bound Visuals.
- Deploy leve do site: escrever um valor novo em config/site_request.txt e push → server_run.sh arranca scripts/server_site.sh (sem PDFs/Chromium; estado em painel/files/site-status.txt). Demorou ~12 min na 1ª vez. PDFs continuam só com config/portfolio_request.txt.
- Pré-visualização antes de publicar: build para /tmp/vhN, copiar para /home/claude/vhprev, publish_files (mode patch) no artefacto ec9f42d6-195d-4316-a5a1-3aa675a9c4cb. O sandbox não chega a boundvisuals.com: verificar o live pelo navegador integrado (Claude_Browser, request_access).
- Vítor (03/12): Bound Visuals = marca (não empresa) só de 3D; Vítor Hugo = a pessoa por trás de tudo; DUAS portas, não é erro. Miniaturas de qualquer tipo dinâmicas (vídeos em loop). Próximo: lista de TUDO o que está no site para ele decidir "fica/sai", depois corrigir erros. Ainda NÃO revistos visualmente: versão PT, modo escuro, lightbox, secções de baixo (Sobre/Experiência/Docs/Recomendações/Contacto), mobile.
- Chat 4 = "VITOR HUGO | BOUND VISUALS | 4" dentro do Project BOUND VISUALS: começar por claude/COMECA-AQUI.md + este ficheiro.

## 03/12 14:30 (chat 4) — FICA/SAI aplicado + bug grave corrigido
- Página de revisão: https://claude.ai/artifact/XoqLBdr9pzmN2QJgcHnnug. Vítor tirou: cursor (E2), relógio (E5), TODAS as 30 imagens AI antigas e a foto T9 (mm-002, Aveleda). Controlo em config/vitorhugo.yml (ai_tiles: false, hide: [...]).
- BUG que partia o site live: uma linha JS (IntersectionObserver dos loops) estava dentro do <style> → a regra .lb deixava de valer → os botões prev/next do lightbox ficavam por cima da página e comiam todos os cliques (filtros, miniaturas) e os loops não tocavam. Corrigido no template.
- Recomendações: agora todas visíveis em 3 colunas, título "What they say about me." / "O que dizem sobre mim.". Nota minha removida do cargo da Jordan (docs/cv.yml). "3D studio" → "3D brand"/"A minha marca 3D". Grelha misturada proporcionalmente até ao fim; botões de filtro só para categorias com itens.
- EM ABERTO com o Vítor: ordem das secções "segundo os standards" (E6), texto final do About bravo e coerente em todo o lado (E14, E16), título/descrição SEO (E51/E52), foto 2026 dele (E15, falta o ficheiro), linha Bound Visuals na Experiência.

## 03/12 15:00 (chat 4) — ordem das secções + URLs 3D + decisões
- Nova ordem do site pessoal (Vítor: "faz como achares melhor"): Trabalho → Sobre (+Experiência) → Recomendações → CV e portfólios → Contacto. Categorias 3D/AI/Multimédia ficam no topo (hero).
- Miniaturas 3D abrem o projeto certo (bv_url no registry; slugs lidos em boundvisuals.com): duas-igrejas=vivendasduasigrejas, cête=vivendascete, gold-village=goldvillage, gondomar-2=apartamentosgondomar2, school-building=schoolbuilding. Os outros projetos (10 Moradias, Corim, Aveleda, Cete 2026, Mouriz) ainda não existem na Bound Visuals.
- Experiência: "3D Artist · Bound Visuals (my 3D brand) · Self-employed" (BV é marca, não empresa; sem "Founder"). Só o site; PDFs/LinkedIn atualizam a pedido.
- Textos existentes a reutilizar (Vítor: "temos isso tudo na app"): docs/profile.yml (bio_short/long, LinkedIn About/headline), docs/textos-1a-pessoa.md, docs/cv.yml. ATENÇÃO: profile.yml ainda diz "my 3D studio" → rever para "my 3D brand".
- 03/12 15:20 TEXTOS ESCOLHIDOS pelo Vítor (cartão de perguntas): Sobre = versão B "I make images that feel like photographs, and films that feel like cinema…"; "como trabalho" = "Brief, prototype, iterate, deliver. Open to art tests and proofs of concept. Based in Portugal, working with teams worldwide."; SEO = "Vítor Hugo — ArchViz & Product 3D Artist · AI Image & Video | Portugal". Estão no build_vitorhugo.py (EN) e docs/vitorhugo-pt.yml (PT); cv.yml/PDFs NÃO mudados (só a pedido). profile.yml: "studio" → "marca".
- 03/12 15:25 Foto 2026 do Vítor (B&W, fundo preto) instalada em docs/cv-source/media/portrait.jpg (2000px; site usa 900px, ~70 KB). PEDIDOS NOVOS por fazer (Opus 5.5, esforço alto, tudo de uma vez): (1) Work passa para página própria (/vitorhugo/work/ e /pt/work/), home fica curta com seleção de trabalhos + link; (2) vídeos da secção Vídeo têm de abrir o LINK que tinham no PDF original "Portfolio_2023_ALL_en.pdf" (está no PC do Vítor, não no repo; pedir-lhe o PDF para extrair os hiperlinks das páginas 42–44); (3) redesenho "muito mais moderno, clean, 2026" (referências danlemperle.com, borisov.design, julienpianetti.com — abrir no navegador integrado).
- 03/12 15:45 FEITO: Work em página própria (/vitorhugo/work/ e /vitorhugo/pt/work/; build_vitorhugo.py build(lang, pk="home"|"work"); home = hero + 12 miniaturas + link "All work" + Sobre/Recos/Docs/Contacto). Fix PT: poster/data-poster com prefixo. POR FAZER: vídeos→links do PDF 2023 (falta o PDF: nenhuma pasta ligada ao PC; pedir caminho/ficheiro), redesenho 2026.
- 04/12 11:50 REDESENHO 2026 FEITO (Vítor: "faz tudo sem perguntar"): template novo (sem loader/cursor/relógio; cabeçalho que fica sólido ao rolar; hero com "Disponível" + título + subtítulo de posicionamento + 2 botões + imagem grande 21:9; 01 Trabalho selecionado (12 curados: 5 3D, 2 foto, 2 vídeo, 2 web, 1 design; 8 no telemóvel) + "Ver todo o trabalho"; 02 O que faço (3 cartões 3D/AI/Multimédia + ferramentas); 03 Sobre (foto 2026, texto, como trabalho, experiência); 04 Recomendações (cartões, texto completo); 05 CV e portfólios; 06 Contacto). Página Work: título grande, filtros em pílulas fixos ao rolar. Textos EN/PT em TX no build_vitorhugo.py.
- 04/12 LINKS DO PDF 2023: catalog.json tem "url" para os 9 vídeos (YouTube/Facebook) e 8 sites (mm-062…069); essas miniaturas abrem o link original (↗). PDF lido de C:\MEGA\MATERIAL TECNICO\PORTFOLIO + CV\PORTFOLIO + CV\FORMATO FISICO E DIGITAL\antigo\EN\PORTFOLIO + CV_en\All.
- 04/12 12:40 Pedidos Vítor aplicados: favicon (retrato redondo, /vitorhugo/favicon-32/192 + apple-touch-icon); hero sem imagem; subtítulo mais amplo ("I work across 3D, AI and multimedia…"); "Work across 3D, AI and multimedia."; ferramentas em 6 grupos (3D, AI imagem, AI vídeo, AI áudio/assistentes, Adobe e edição, Ads e web); setas visíveis no lightbox; título sem letras cortadas.
- FOCO (Vítor 04/12): foco = 3D, AI, imagem, vídeo, design, anúncios de performance, web, app, software. SEM ênfase: fotografia, filmagem, sites tradicionais, posts de redes sociais. Solução: home e topo do Work só com 3D/AI; tudo o resto (catalog mm-*) vai para a secção "Archive · Before AI: photography, video and websites" no fim da página Work (2017–2023, "not my focus today, but proof of the craft"). Novo trabalho AI/ads entra no foco quando existir.
- 04/12 13:00 Filtros: Work tem filtros de foco (3D Arquitetura, 3D Produto, Imagem AI, Filme e vídeo AI, Animação, Anúncios de performance, Web e apps); os vazios aparecem tracejados "em breve" até haver conteúdo (data-c: 3d, p3d, aiimg, aivid, anim, ads, web). Arquivo tem filtros próprios (Fotografia, Vídeo, Sites, Design social). "Available for work" / "Disponível para trabalhar".
- 04/12 Vítor vai fornecer material já existente para lançar JÁ: GrowthHit (static ads, anúncios, conteúdo AI), teste de emprego PixieLabs e teste CapsLock (final + processo + prints FloraAI + documentação), outros testes/drafts. Quer DOCUMENTAR E MOSTRAR TUDO (processo, metodologia). Bíblia de projetos rápidos por área = Claude Doc https://claude.ai/artifact/5gevqn7Ct7etsAav4THApF (A1–A5 lançar já, P1–P8 3D produto, F1–F7 filme AI, I1–I7 imagem AI, N1–N6 animação archviz, D1–D6 ads, W1–W6 web/apps; 6 semanas a partir de 7/12, semana 1 = PixieLabs, CapsLock, Painel, site).
- 04/12 15:10 (Vítor): SEM FOCO em anúncios de performance (é o que mais tem da GrowthHit; não quer fazer mais). Filtro "Performance Ads" e menção no subtítulo removidos; chip fica no cartão Multimédia (taxonomia). Bíblia refeita sem a secção de anúncios.
- 04/12 Site: tipo de letra = Inter (variável, scripts/fonts/inter-latin-wght-normal.woff2, OFL), títulos 600. Experiência: "Founder & 3D Artist · Bound Visuals" (cv.yml + PT "Fundador e artista 3D"). NOINDEX DESLIGADO (Vítor: "bota isso no ar"): meta robots index,follow; /vitorhugo/sitemap.xml com hreflang; hreflang próprio nas páginas work/. Falta: Vítor submeter o sitemap no Google Search Console.
- 04/12 Vítor: material GrowthHit pode ser público (marcas incluídas); ele vai filtrar ~1000 GB e enviar. Não muda o @ do Instagram. Links PixieLabs/CapsLock: ainda não enviados (mensagem veio vazia).
- 04/12 PRÓXIMO GRANDE: CV + portfólios novos (Opus 5.5, esforço alto), para procura de emprego imediata.
- 04/12 16:00 CV + PORTFÓLIOS 2026 (Vítor: "dá o teu melhor"): scripts/build_portfolio.py reescrito. CV A4 vertical em fluxo (longo 6 p., curto 2 p.), portfólios A4 HORIZONTAL: Portfolio_All / _3D / _AI / _Multimedia / _Design (+ _light). Inter estático (scripts/fonts/inter-latin-{400..700}), imagens nunca cortadas (filas justificadas), links clicáveis, 15 recomendações completas em 3 colunas, verificação automática de overflow. cv.yml: título "3D Artist (ArchViz · Product · CGI) · AI Image & Video Specialist" + apresentação nova (sem foco em ads). Gerados no GitHub (portfolio.yml, dispatch) com originais do MEGA; nomes antigos (Portfolio_3D_Architecture_Visualization) apagados no servidor.
- 04/12 CASE STUDIES: docs/cases.yml + docs/cases/<id>/{finals,process,video}. Robô fetch-case.yml (dispatch link+name) descarrega pastas MEGA inteiras para o ramo `cases` (o sandbox não chega ao MEGA). PixieLabs FEITO: página /vitorhugo/work/pixielabs/ (vídeo, brief/abordagem/resultado da nota de processo do Vítor, 12 fotogramas, 10 prints de processo), miniatura animada no topo do Work (filtro "AI Film & Video"), páginas no portfólio AI/All. CapsLock: a descarregar.
- 04/12 PAINEL: Inter servido pelo próprio servidor (painel/fonts/inter.woff2; server_run.sh copia), hierarquia mais firme (títulos 650, KPIs maiores, cartões mais limpos), textos do separador Portfólio atualizados. docs/tasks.yml arrumado (fechadas as tarefas velhas, novas: CV review, Instagram bio, GrowthHit AI, case studies, Bíblia).
- 04/12 Filtro de foco "Web & Apps" usa data-c="app" (o "web" é do arquivo).
- 04/12 17:15 CapsLock FEITO: /vitorhugo/work/capslock/ (West Shore Home, 2 vídeos × 2 formatos, Linda AI, 21h30; textos das Submission Notes do Vítor). Páginas de case suportam `videos:` (lista [legenda, ficheiro]; 9x16 mostrado vertical). Os dois case studies abrem a seleção da home e o Work. PDFs "light" agora 1400 px q78 e o site liga às versões light (alta resolução no Painel).

## RULES 04/12 16:27–16:43 (Vítor)
- CLARIFY FIRST: in every message from now on, put doubts/suggestions to Vítor BEFORE executing what he asks.
- JOB TESTS (17:34, Vítor REVERSED the anonymisation: "mostramos tudo"): show EVERYTHING (names PixieLabs/CapsLock/West Shore Home, finals, dossier, process, drafts) with a clear SCOPE + CREDITS block on each case (job test for X, what is mine, what belongs to the brand/client). Never invent facts.
- Full experience (incl. HVAC technician 2011–2017) everywhere: CV long+short, site, portfolios (one summarised line in short versions).
- Painel becomes a portfolio case study (real data blurred).
- Site menu: Work · What I do · About me (+ Contact button), static, always visible, ☰ on mobile; About me compact with tabs (Story · Experience · Recommendations carousel, full texts · CV & portfolios) + contact. Fully responsive incl. ultra-wide. "Vítor Hugo" always links to /vitorhugo. Ken Burns animated thumbnails for now. Case pages in PT too.
- CV/portfolios must be show-off (huge images, never cropped, Inter, links everywhere), "best of the best" or more pages.
- 04/12 18:30 DONE + LIVE: site menu fixed (Work · Lab · What I do · About me + Contact; ☰ mobile), About tabs (story/experience/recommendations carousel/CV), full experience incl. HVAC, new texts/tools, up to 5 columns on ultra-wide, Ken Burns on still tiles, LAB PAGE /vitorhugo/lab/ (config/lab.yml, only publish:true; files docs/lab/), case Documentation section (case `docs:` [label, pdf, label_pt] + pre-rendered <pdf>-pages/*.jpg; PDFs at /vitorhugo/files/cases/), Painel case study (/work/painel/, cat app, blurred numbers), CV/portfolios show-off (dark cover/dividers/project pages, one image per page, CV strip + chips + timeline).
- LAB sources: AI https://mega.nz/folder/a3ACVAjC#LW_U2QNUOhj3818Dlz4vZg (fetch name "lab"; Vítor: publish ALL of "Working Processes" + seedance_2.5_legendado_PT (live)); 3D https://mega.nz/folder/WnJjULaT#6NlXnyVPi-jYvzXFfV3CaA (fetch "lab3d"; publish ONLY CrankBrothers Stamp 2 Large test renders; Vítor may add Blender wireframes). Anything else in Lab only when Vítor says.
- PENDING: CapsLock documentation (Submission Notes, Full Dossier, Creative Plan, Footage Log, V1/V2 plans, brief) into docs/cases/capslock/docs once fetch-case capslock finishes; Lab 3D + Working Processes after their fetches. fetch-case concurrency: only ONE pending run (extra dispatches get cancelled) — dispatch one at a time.

## 04/12 21:37 (chat 5) — NOTAS DO VÍTOR HUGO APLICADAS
- NOME: sempre "Vítor Hugo", nunca só "Vítor" (site, textos, docs). Citações das recomendações ficam verbatim.
- DESCRIÇÃO ÚNICA: docs/bio.yml (EN+PT, 4 parágrafos) = a mesma em todo o lado: site (Sobre), cv.yml presentation, profile.yml bio_long. Mistura o texto "Team" da Bound Visuals (paixão pelo 3D, mudança de carreira, aprender sempre) com o posicionamento 2026. O Vítor Hugo cola-a ele no WordPress da Bound Visuals e no LinkedIn.
- SITE COMPACTO: Inter mais pequena (corpo 14 px), espaços negativos reduzidos, frase de abertura larga (2 linhas), subtítulo novo por disciplina (3D / AI / Multimedia), "Multimedia" com M grande, "Available for work" sem Portugal, ferramentas com UM só grupo "AI", About numa só vista (foto + texto + experiência + CV e portfólios, sem separadores), recomendações em faixa horizontal (arrastar com o rato, trackpad, setas, barra visível), Arquivo = "Design, photography, video and websites" sem "2017–2023". Mobile: grelha a 2 colunas, tudo mais compacto.
- REGRA (Vítor Hugo 04/12): NUNCA publicar documentos de clientes (briefs com dados) — o brief vai em texto. Os documentos de método (Studio Bible, pipeline, consistência, frameworks, dossiers, planos) são o segredo do trabalho dele: ficam PRIVADOS e só aparecem como cartões `method:` em docs/cases.yml (título, nº de páginas, resumo curto, capa desfocada, "Privado · mostro a pedido"). PDFs desses foram apagados do repo e do servidor (server_site.sh e portfolio.yml limpam /vitorhugo/files/cases). ATENÇÃO: continuam no HISTÓRICO do repo público e no ramo `cases` — perguntar ao Vítor Hugo se quer limpar (ramo cases) / tornar privado.
- FLORA AI: campo `flora:` por case; botão destacado no topo do case, ao lado do Processo e no fim; etiqueta "Flora AI canvas" nas miniaturas. Links do Flora são só de visualização.
- DOARQ case study: /work/doarq/ (cat app). Prints via robô novo .github/workflows/shoot-site.yml + scripts/shoot_site.py (Playwright no GitHub, link de pré-visualização com cookie; o link NUNCA aparece no site). Mockups com scripts/mockups.py (browser + telemóveis). Textos dos 2 guias PDF do Vítor Hugo (não publicados).
- CV/portfólios: STAND-BY por ordem dele ("estão uma merda"). Regenerados 04/12 só para tirar as páginas privadas.
- Sitemap no Search Console: JÁ FEITO pelo Vítor Hugo — não voltar a pedir.

## RULE 05/12 (Vítor Hugo): LIMPEZA SEMPRE — COMPROMISSO DE CLAUDE
- Estado do PTServidor 05/12: 11,7 GB de 25,6 GB (public_html 5,7 · bv 4,8 · email 1,0 · BD 0,2). Fica tudo como está; nada migra para já.
- Sempre que mexermos em algo (projeto novo, site, Painel, robôs, PDFs), Claude no FIM do trabalho limpa o que ficou inútil: ficheiros de teste, versões antigas, previews, caches de projetos já publicados, artefactos e runs do GitHub, páginas/pastas parqueadas. Só apaga o que é recriável ou nunca esteve publicado; diz numa linha o que apagou e quanto libertou.
- Nunca apaga sem avisar: uploads do WordPress, imagens publicadas ou agendadas, aprovações, backups da Painel, qualquer coisa que o Vítor Hugo não possa recriar. Dúvida = pergunta.
- Cada sessão que mexa no servidor termina com: tamanho de ~/bv e do public_html (quando medível) e o que foi libertado.
- Nunca imprimir segredos em logs/relatórios (aprendido 05/12: um relatório FTP imprimiu a palavra-passe no repo público; palavra-passe mudada pelo Vítor Hugo). Mascarar com ::add-mask:: e filtrar saídas do lftp.
- server_clean.sh APROVADO e LIVE (05/12): domingos 1×, limpa cache micromamba, temporários, logs (últimas 2000 linhas), lixo git; escreve store/disk.json.php (tamanhos) → notify.py avisa a partir de 80% do plano. NUNCA toca em ~/bv/src, uploads, imagens publicadas/agendadas. Ramo `cases` APAGADO 05/12 (fetch-case e shoot-site recriam-no; o site lê docs/cases em main). O histórico de main ainda contém os PDFs privados antigos (só limpável com reescrita de histórico ou repo privado).

## 08/12 (chat 5) — SITE PESSOAL v3 + PÁGINAS LEGAIS (Vítor Hugo aprovou tudo e mandou executar)
- Frase: "I make images, films and digital work that people remember." / "Faço imagens, filmes e trabalho digital que ficam na memória." (também cv.yml headline). Subfrase nova com "performance" (fica em todo o lado); "No AI slop" removido de todo o lado.
- DESCRIÇÃO ÚNICA reescrita (docs/bio.yml, cv.yml presentation, profile.yml bio_long + LinkedIn about): abre com 6 anos como técnico de AVAC ("understand how things are built…"), perfeccionismo mostrado com factos (vê cada imagem em tamanho real, documenta cada projeto, construiu o próprio sistema), arquivo ("not my focus today, but the craft…") e convite para o Lab. SEM menção à Bound Visuals (recrutadores de estúdios archviz); a BV continua na Experiência e nos links. Lembrar Vítor Hugo de colar em: WordPress BV, LinkedIn, Behance x2, CG Connect, Indústria Criativa, Facebook, Pinterest, YouTube (task v-bio-paste). Instagram já feito por ele.
- Site: grelhas 3 colunas (2 tablet, 1 telemóvel), mais espaço; etiqueta Flora fora das miniaturas; Work e Arquivo e Lab mostram 12 + "Show more"; link "Jump to the archive"; menu mobile numa linha (Contact = botão com letra igual ao resto, língua + tema pequenos); "Some tools that I work with" em 2 faixas que correm; About = foto · texto · experiência + faixa de botões CV/portfólios; recomendações com a mesma altura, nome + função (verde) no topo; contacto "Got a brief that scares you? Bring me the hard one." + "I'll sweat the details nobody else will see."; letra 12.5 px (13 px telemóvel), entrelinha 1.7.
- Efeitos: view transitions entre páginas (miniatura de case → vídeo do case, view-transition-name hero), títulos palavra a palavra, imagens em cortina (clip-path), hover zoom (CSS scale, não mexe no Ken Burns), filtros FLIP, cabeçalho esconde ao descer, lightbox cresce da miniatura, prefers-reduced-motion desliga tudo. Loops continuam a tocar sozinhos (regra dele: miniaturas dinâmicas).
- LEGAL (DL 59/2021 telefone; DL 156/2005/74/2017 LRE; Lei 144/2015 RAL; RGPD): páginas /vitorhugo/legal/ e /pt/legal/ (identificação: Vítor Hugo Barros da Silva, NIF 237 021 153, Largo Santa Maria de Coreixas nº 76, 4560-173 Irivo, Penafiel; emails info@boundvisuals.com + vitorhugobs@hotmail.com; telemóvel com "Chamada para rede móvel nacional"), RAL = TRIAVE (competente para Penafiel desde 2023) + CNIACC; privacidade; cookies (o site não usa cookies, só localStorage vh-theme); direitos de autor. Rodapé: Legal · Privacy · Cookies · Livro de Reclamações em todas as páginas. Vítor Hugo já está registado no LRE e tem atividade aberta.
- BV site (WordPress): já tem LRE, nota do telefone e política de privacidade; faltam identificação (NIF/morada) e RAL, a política tem incoerências (funcionários, newsletter) e o Google Analytics (gtag G-9CWHCJLG72 + código antigo ga.js do tema Stockholm) corre e põe cookies ANTES do consentimento (consent-check 08/12; o pixel Meta não). Textos e passos em docs/bv-legal-textos.md (task v-bv-legal). Pergunta aberta: usa o Google Analytics? Se não, remover. Robôs só de leitura: fetch-pages.yml, consent-check.yml.

## 08/12 18:30 (chat 5) — correções do Vítor Hugo ao site v3
- REGRA: NUNCA cortar imagens/vídeos — ratio original sempre (grelhas tipo Pinterest). Removidos Ken Burns, zoom no hover (agora sobe 4 px + sombra) e o corte 4:5 do retrato.
- QUALIDADE MÁXIMA ao menor tamanho: imagens em WebP (miniaturas 1400 px q88, lightbox 3000 px q92) feitas a partir dos ORIGINAIS do MEGA. DEPLOY DO SITE = workflow GitHub `site.yml` (dispatch; descarrega originais, constrói, FTP mirror com --delete em i/ e v/). scripts/server_site.sh RETIRADO (o servidor só tem previews de 1400 px). config/site_request.txt já não faz nada.
- Vídeos de tour de sites: `site-tour.yml` + scripts/site_tour.py (frame a frame 1920x1080, x264 CRF 16 slow; URL em base64 e mascarada). DOarq refeito 08/12 (6,6 MB, 25 s).
- Lab: grelha própria (4 trilhas, vídeos/imagens horizontais ocupam 2, masonry por JS, ratio intacto). CV e portfólios dentro da coluna do texto, por baixo de "Brief, prototype…". Letra 12 px (12,5 telemóvel). Mobile: língua + claro/escuro ao lado do ☰, About em lista com foto grande. Nota do telefone só na língua da página. Página legal com noindex e fora do sitemap.
- Perguntas abertas: morada visível (lei exige endereço geográfico; opções dadas), rótulo "Case study", acesso ao WordPress da BV pelo navegador integrado (ele ofereceu; auditoria antes de mudar).
- 08/12 19:20: grelhas rodam a cada visita (Selected work escolhe 12 de todos os projetos/cases à vez; Work, Lab, Arquivo baralhados; JS no topo do template, data-shuffle/data-pick, data-g = projeto). Cabeçalho SEMPRE visível (sem esconder ao descer); nome "Vítor Hugo" maior, "3D · AI · Multimedia" menor. Links legais do rodapé minúsculos (9,5 px). Páginas de case com muito mais espaço (Brief/Approach/Result em linhas editoriais, secções afastadas) + "Next case" no fim. Sem caixa de cookies: o site não usa cookies (só localStorage do tema).

## 08/12 20:40 (chat 5) — BV WORDPRESS: auditoria + mudanças aprovadas APLICADAS
- Tudo editável em wp-admin (Elementor, SEOPress, SiteOrigin CSS, Widgets). Registo completo + originais: docs/bv-backups/2026-12-08-changes.md. Auditoria: docs/bv-auditoria-2026-12-08.md.
- Feito: GA antigo fora; GA4 só depois de "Accept" (barra de cookies SEOPress, cores da marca; plugin Cookie Consent Box apagado); formulários sem NIF/cartão de cidadão/morada do representante; página legal nova (identificação, RAL); reCAPTCHA só nas páginas de orçamento (mu-plugin bv-tweaks.php); plugins apagados: Simple CSS, Duplicate Page, Duplicate Menu, Google XML Sitemaps, Redirect 404, reCaptcha BestWebSoft, Cookie Consent Box; títulos/descrições SEOPress por página; 404 verdadeiro; ícone do site; H1 nos projetos (mesmo aspeto); Team = descrição única; gralhas.
- DESCOBERTO E CORRIGIDO: páginas de projeto estavam todas noindex (SEOPress, tipo Select Portfolio) e fora do sitemap (o Google XML Sitemaps engolia o sitemap do SEOPress) → agora index + 8 projetos no /sitemaps.xml. Ícones sociais do rodapé eram brancos sobre branco → só ícones brancos. robots.txt limpo (site-root/robots.txt, deploy-mu action=robots).
- Jetpack Site Accelerator: FICA LIGADO (serve WebP redimensionado 0,4–0,8 MB; desligado = originais de 4,9 MB). A minha nota "JPEG 8,4 MB" só valia para o URL em tamanho total.
- NÃO mexer (Vítor Hugo): ACF PRO (5), atualizações (6), "studio" no bv-seo (10).
- Site pessoal: recomendações com text_pt/role_pt (André Ferreira, Daniel Oliveira, Angelina Pereira) aparecem em PT na versão /pt/.

## 08/12 21:00 (chat 5) — CORREÇÕES BV (Vítor Hugo zangado, com razão)
- NUNCA APAGAR o plugin Simple CSS: guarda CSS POR PÁGINA (fundo preto dos projetos, título escondido, campos dos formulários, ícones do rodapé). Apaguei-o por engano (o campo global estava vazio) → faixas cinzentas, formulários preto sobre preto, ícones partidos. Reinstalado, tudo voltou. Antes de apagar qualquer plugin de CSS/código: verificar meta por página.
- H1 nos projetos REVERTIDO (título do tema escondido de propósito). Ícones sociais do rodapé = originais (pílulas brancas, ícone preto). Faixa "Webdesign by Maionese Design" removida. Sem botão "Cookie settings" flutuante. Team: "Founder & 3D Artist · 3D | AI | Multimedia".
- Design decidido: menu ganha "Vítor Hugo" → /vitorhugo/ (FEITO); formulários de orçamento CURTOS (FEITO, EN+PT); Visby CF em todo o lado (FEITO: SiteOrigin CSS + Google Fonts do Elementor desligadas). NÃO mexer: frase de entrada, filtros/projetos antigos (show off), páginas de projeto. Ponto 7 (nome no hover) ficou ambíguo → perguntar.

## 09/12 (chat 5) — HappyWan + Lab na home + dados legais
- Dados legais (nome, morada, NIF): Vítor Hugo decidiu MANTER como está nos dois sites (o art. 10.º do DL 7/2004 exige nome, morada geográfica, email e NIF). Não voltar a perguntar.
- Lab items podem apontar para um case (`case: <id>` em config/lab.yml) → miniatura = loop do case, abre página dedicada. Cases com `lab_only: true` não aparecem na grelha Work nem no "Next case".
- Case pages suportam `tested`/`tested_pt` (lista), `prompt` (bloco de texto, inglês) e `settings`/`settings_pt`.
- HappyWan teste 1 (docs/cases/happywan-test-1): loop de comparação passo 1→2→3 (etiqueta só à esquerda, entra com a barra), página com comparação + final + passos, brief/testes/prompt/fluxo. NUNCA nomear a plataforma (Kolbo AI), o upscaler nem os valores do Premiere (segredo dele).
- Home: nova secção 02 Lab (6 itens aleatórios do Lab + "Enter the Lab"); What I do = 03, About = 04, Contact = 05.
- 09/12 16:30 Personal site: dark mode by default (EN default already), home Lab section = big "Lab" title + lab_sub text + green glowing "Enter the Lab" button + 3-column lab grid (6 different items via data-g), more air between thumbnails, mobile captions wrap (never cut), lightbox arrows only as buttons (desktop at the sides outside the media, mobile at the bottom) + horizontal swipe.
- 09/12 BV WordPress: budget buttons removed from menu; "Vítor Hugo ↗ / 3D · AI · Multimedia" pill in menu (new tab); Info links to the personal site in 4 places; footer legal tiny; back-to-top fixed (Elementor smooth-scroll clash). Log: docs/bv-backups/2026-12-08-changes.md. BV has no light mode (always dark). Open: EN/PT translation method for BV (TranslatePress recommended vs Polylang).
- 09/12 17:10 BV round 2: footer col 4 = "Vítor Hugo" link; legal line in Footer Text bottom bar (Stockholm footer_text=yes); VH pill centred/bigger; thin 2-line mobile burger; mobile header returns on scroll up (bv-tweaks JS); Team button under text; images capped at w=2560 via bv-tweaks output filter (root cause: new 2026 uploads served at fit=original size). TranslatePress installed, pt_PT added UNPUBLISHED, floater off → NEXT: translate everything (menu, home, Info, budget forms, footer, cookie bar, legal, project pages), then publish PT + switcher; PT budget page 2893 becomes redundant (decide redirect to /pt/getmybudget/). Personal site: light default again (Vítor Hugo 09/12), role line visible on mobile, mobile menu right-aligned, Lab text mentions making-ofs/behind the scenes. BV light mode = later (toggle, dark default), after translation.
- 09/12 19:00 BV: images back to ORIGINAL resolution/quality (Vítor Hugo: never downsize) + lazy loading only. TranslatePress PT PUBLISHED (/pt/); hand translations in docs/bv-translations-pt.json (imported via TP AJAX trp_save_translations_regular from the editor page); SEO titles/meta/cookie panel/404 PT via bvtw_pt_fix in bv-tweaks; /pt/vitorhugo/* → /vitorhugo/pt/*; old PT budget page → /pt/getmybudget/; PT budget buttons removed from Info. Header has EN/PT + light/dark switch (dark default; light = html invert + media re-invert). New EN text on BV ⇒ add its PT in TranslatePress ("Traduzir página") or tell Claude. Personal site PT links → boundvisuals.com/pt/.
- 09/12 20:00 BV: ORIGINAL images for real (Jetpack photon OFF, srcset off, Elementor cache cleared; photon-cdn for static files stays). /work → / redirect (fixes "See all works"). No ↗ arrows anywhere on BV. Light mode REDONE without inversion (site-css/bv-light.css mirrored in SiteOrigin "MODO CLARO"; Vítor Hugo hated the invert hack). Mobile header: EN/PT + theme on the LEFT, small. PT translations tightened to keep EN line breaks (rule: PT must match EN layout as closely as possible). Phone note shows only the page language.
- 09/12 20:00 BV: NO lazy loading (everything loads at once, Vítor Hugo's choice); LIGHT is the default theme (dark = toggle, saved as bv-theme=dark); light footer = page bg; sticky header in light mode fixed (SiteOrigin dark rule header.fixed.scrolled .header_bottom overridden in MODO CLARO).
- 09/12 20:00 Personal site: ALL videos (case pages + lightbox) autoplay muted in loop; "Click for sound" pill; click = sound on + controls; at the end it loops by itself; leaving the view or closing the lightbox mutes it again and hides controls (template: sndable/quiet + IntersectionObserver cio).
- 10/12 BV home speed FIXED: grid uses sized WebP copies (bv-tweaks section 7, uploads/bv-thumbs, robot bv-thumbs.yml); everything else stays original. 139 MB → 4.2 MB. post_max_size 2G in .htaccess. OPEN: Stockholm 8.10 critical LFI (CVE-2024-34551) → theme update needs Vítor Hugo's ThemeForest licence/zip; Post Featured Video CSRF = low, keep. deploy-mu.yml actions: upload | remove-mu | robots | remove-theme | inspect | userini | postmax.
- 10/12 11:30 Stockholm 9.15.2 + Core 2.5.1 zip received (not in repo: commercial, repo is public). Backups in /bv-backups (theme zip, core zip, options json). Vítor Hugo installs via wp-admin upload; rollback deploy-mu action=restore-stockholm. post_max_size warning gone (confirmed by him). Full-res WebP re-encode test: bigger files → home grid keeps sized copies pending his decision.
- 10/12 12:00 BV grid v2 LIVE: full-resolution WebP ≤1 MB per tile (robot bv-grid.yml, cwebp; re-run after new projects), map.json in uploads/bv-thumbs; fetchpriority first 9. Home 46 MB / ~3.9 s. At 100% zoom texture is smoothed on heavy images → Vítor Hugo to choose (keep / 3000 px q90 / full-res q85). Stockholm 9.15.2 + Core 2.5.1 installed by Vítor Hugo (10/12). New portrait on personal site (10/12). LinkedIn headline: Vítor Hugo keeps his own version.
- 10/12 13:10 BV: home grid back to ORIGINAL files (Vítor Hugo's choice; sized copies + bv-grid/bv-thumbs robots deleted). Grid video loops fixed (pfv plugin lacked `muted` → autoplay blocked; bv-tweaks 1.5 adds it). RULE: never run two FTP robots at once (connection limit → timeouts).
- 10/12 Personal site: NO thumbnails — every image is the ORIGINAL resolution/quality (JPEG/WebP copied untouched, JPEG re-packed losslessly by jpegtran; PNG/TIFF masters → WebP q92 -m 6 -sharp_yuv at original size), same file for grid and lightbox; reel previews stream-copied. Portrait = Vítor Hugo's own WebP (docs/cv-source/media/portrait.webp). Site ~515 MB.
- 10/12 15:20 PERSONAL SITE DEPLOY = FAST PATH: site.yml (input method=pkg, default) builds, tars site/ into ONE release asset (release site-latest/vitorhugo-site.tar, public) and bumps config/site_request.txt; server_run.sh → scripts/server_site.sh downloads it from GitHub and swaps i/ v/ (status in painel/files/site-status.txt). First run: LIVE in 79 s on the server (FTP push of 515 MB took 45+ min and failed silently twice). method=ftp keeps the old push. Personal site now ~915 MB on the server (originals).
- 10/12 16:20 PROGRESSIVE IMAGES on BOTH sites (blank holes while huge originals downloaded): every grid tile shows a light preview first, then the ORIGINAL file replaces it (decoded before swap, 3 at a time, top/near-screen first). BV: bv-tweaks 1.6 section 7b (previews uploads/bv-thumbs/<rel>-p.webp, 1400 w / 1800 h, made by robot bv-previews-fast.yml with cwebp — run it after adding projects; server wp-cron fallback via REST bv/v1/previews). Personal site: build makes i/p/<stem>.webp previews, img src=preview + data-o=original, template script swaps near the screen. Lightbox / project pages / "open image in new tab" after swap = original.

## 10/12 18:10 — DESCRIÇÃO FINAL FECHADA (Vítor Hugo)
- Fonte única docs/bio.yml: "I'm Vítor Hugo, a creative who can't leave a detail alone. 3D is my obsession, AI runs through everything I make, and I design, edit and build the rest…" (4 parágrafos EN+PT; AVAC = seis anos, oficial). Eixo de tudo = 3D · AI · Multimedia ("Three disciplines, one eye").
- LIVE: site do Vítor Hugo (About + título Google "Vítor Hugo — 3D · AI · Multimedia | Portugal", "3D brand" em vez de "studio"); Bound Visuals Info › Team (Elementor af29d92, mesma 1ª frase) + PT no TranslatePress (strings 449–453 via trp_save_translations_regular). Hero do site pessoal NÃO muda.
- docs/textos-finais.md = blocos para colar. Os CURTOS são do Vítor Hugo (ele trata sozinho); os completos cabem em Behance, CG Connect, etc.
- Ordem combinada: sites BV + Vítor Hugo → Behance → Instagram e redes → LinkedIn (tags, a partir de "Three disciplines, one eye") → CV e portfólios.
- WordPress: wp-login.php está escondido (404); o Vítor Hugo inicia sessão ele no navegador integrado quando eu precisar.
- site.yml: originais do MEGA em cache (chave = registry.yml + input refresh) e media já codificada reaproveitada (pic() salta ficheiros já feitos). A lentidão era a codificação das imagens (~25 min), não o MEGA (3,5 min). 1ª corrida depois disto ainda é lenta (enche a cache); as seguintes, minutos.

## 10/12 19:45 (Vítor Hugo) — CRÉDITOS OBRIGATÓRIOS + Behance no Arquivo
- RULE: whenever there is credit information for any work, it MUST be shown (site, PDFs, everywhere). Behance co-owners are in config/behance_archive.yml `credits:` → shown as "Credits: team project with …" on each project page and "with Maionese Design" on the tile.
- Behance projects (26, originals via fetch-behance.yml → release behance-latest) = one dedicated page each in the Archive (like case studies), categories design / web / 3D (new "3D" archive category for Audi RS6 + The path). The animated GIFs in the galleries are the Maionese Design logo animation → never used.
- Lightbox: fills the screen at the original ratio, click = zoom 2.4x following the mouse; items with a website get "Visit the website ↗".
- TODO later (task d-seo-sites): full SEO of both sites once they are aligned.
- MASSLAB pack: scripts/build_masslab.py + workflow masslab.yml → release masslab-pack (CV 2 p, ArchViz portfolio, cover letter EN). Max+Corona expert, Revit basic (Vítor Hugo 10/12).
- 10/12 20:30: Vítor Hugo LIVES in Póvoa de Varzim (legal address stays Penafiel on the legal pages). MASSLAB CV says "Póvoa de Varzim · Greater Porto". Portfolio v3 = editorial (dark full-bleed heroes + light detail pages, 1–2 justified rows, never cropped, big numbers, MASSLAB themes). Archive projects get ANIMATED thumbnails (scripts/make_archive_loop.py: every image whole on its own blurred copy, crossfades) — rule: animated thumbnails first, everywhere.
- 10/12 21:30: Archive originals live (branch archive-hi: 48 photos from Vítor Hugo's C:/MEGA/MATERIAL TECNICO/PORTFOLIO + CV/CONTEUDO/2021/FOTO, matched by SIFT to the PDF extracts; design/cm-penafiel + design/museu-penafiel → config/archive_extra.yml pages). Archive = Anca Design Studio era (credit line on group pages + archive subtitle) and Maionese Design (Behance co-owners). Web projects: 1080p site tours recorded from the live sites (docs/cases/web-*/video/loop.mp4) used as tile + page video; dany.pt no longer shows his design → no tour/link. Izi/FashionLab have no site. EN/PT for every archive title/summary/caption (tcap + title_pt/summary_pt).

## 11/12 (Vítor Hugo)
- Archive cleaned (config/vitorhugo.yml hide + behance_archive/archive_extra): out = Museu Penafiel, Dany 2022, OsteoPerformance, Cabra Cega, VitaBaião, Izi, Spot Health Club, FashionLab, BSPlace, Hidroplanalto, Cimontubo. Funerária Santa Marta = ONE page (3 Behance galleries merged: extra_ids/extra_urls). Watch for duplicates always.
- Archive filters: Design · Photography · Video · Web design (+3D while Audi/The path exist). No "Content" category. Projects can have 2 tags (`also: web` in behance_archive.yml → data-c="design web").
- Racing Fest current site is NOT his → no link/tour. Dany.pt link only (tour showed a broken page). Câmara de Penafiel = his freelance work (credit note in archive_extra.yml). AI making-ofs stay OUT of the Lab.
- CV + portfolios: "Coming soon" on the site until config/vitorhugo.yml docs_live: true (being redone with Vítor Hugo).
- Work/Archive grids = JS masonry (template): "Show more" only appends below; filters always scroll back to the grid start.
- BV: Vítor Hugo pill + EN/PT + theme switch stronger (bv-tweaks section 5b, `html body` selectors to beat SiteOrigin). Audi + Funerária + filter line on BV done by Vítor Hugo himself.

## 12/12 (Vítor Hugo) — PRIORIDADES
- 1) Acabar reworks dos projetos 3D (ele trabalha; manda links MEGA). 2) Conteúdo/portfólio para todas as áreas do site (AI films, apps, software, imagens e films 3D, produto, VR interativa, animações de produto, automóvel, anúncios, animação, áudio): Claude propõe sistema de controlo (briefings + ordem de trabalho por projeto). 3) Com os reworks publicados: CV + portfólios em PT/EN/FR/DE/IT/ES a partir do layout do pack de candidatura de 11/12, atualizados automaticamente (robô GitHub, grátis). Performance Ads Design: ele escolhe trabalhos da GrowthHit para mostrar o que fez.
- Automatizar sempre que possível, de preferência com ferramentas grátis. Nunca ficar lixo: limpar sempre. OK dado para apagar /novo e plugins desativados.
- Relatórios: só o que falta. Valores de dinheiro e candidaturas pessoais NÃO entram neste repositório público.
- 12/12 LIMPEZA AUTOMÁTICA (Vítor Hugo: "tem de apagar sempre o que não for necessário"): server_run.sh sincroniza bv-fila só com itens futuros + últimos 5 dias e apaga o resto (publicados há >5 dias, ou qualquer item >14 dias), ficheiros com >2 dias; o Painel mostra miniaturas nesses itens antigos. server_clean.sh (domingo ou config/clean_request.txt): cache, logs, git reflog+gc, PDFs antigos sem link. Relatório de tamanhos só de leitura: config/du_request.txt → scripts/server_du.sh → docs/server-du.txt. Resultado 12/12: public_html 7,4 → 6,2 GB. NOTA: o servidor usa a cópia anterior de server_run.sh na ronda seguinte ao push (.run.sh) — um pedido novo precisa de 2 rondas.

## 17/12 — 10 Moradias São Félix da Marinha ingested
- MEGA link received; 17 WebP finals (lossy, 1.4–4.3 bpp, 111 MB) → hand crops (config/crops.yml + story_crops.yml), 4 reels.
- Calendar rebuilt from 18/12 with scripts/remix_add_project.py (new project alternates with the leftovers of SB/G2; from 07/01 only SFM is left, so it runs daily until 13/01). Everything from 18/12 unapproved; queue/approvals_reset.txt bumped.
- FIX: build_painel.py apply now PRUNES store approvals older than queue/approvals_reset.txt (cron.php reads the store directly, so stale "feed|date|project" keys could have published re-planned days without Vítor's OK).
- heavy.yml copy step no longer fails on empty story/reel folders.

## RULE 17/12 (Vítor Hugo): NEW PROJECT = INSTANT, FROM HIS PC
- Each new project: Vítor Hugo pastes the local path of the finals folder (e.g. C:\MEGA\...\finais). Claude asks READ-ONLY access to that one folder via the device bridge (device_request_folder_access), reads the images directly (no MEGA download, no GitHub queue), hand-crops from one contact sheet, rebuilds the calendar and the personal site in one go, then asks for approval in the Painel. Only new/changed files are processed. MEGA link stays only as the public reference.

## TREND REELS (17/12, Vítor Hugo chose option B: all reels with trending Instagram songs, all styles)
- scripts/reel_trend.py <src> <project> [dates] renders SILENT 1080x1920 edits cut to the song BPM from config/reels_plan.yml (style, song, artist, bpm, start, hook, images) → reports/<p>/reel/trend-<date>.mp4 + -cover.jpg. Styles: beatcut, reveal, details, split, whip, grid, swipe, series, zoomcut, mirror (+ hook text, end tag). Never same style or song twice in a row. Before/after needs "0 - render base"; parallax needs depth maps (not built yet).
- Queue items in queue/social-week-90-reels.yml carry manual: true + song/artist/bpm/start/style. cron.php SKIPS manual items; the Painel modal shows download + copy caption + song + click-by-click scheduling in the Instagram app. notify.py pushes Sunday 18h / 2 days before.
- Songs: pick from weekly trending lists (socialpilot/metricool/later), BPM from public sources; verify availability in app (business accounts lose some label songs → he picks a ↗ trending one). Old auto reels (*-reel*.mp4) of a project are deleted when trend reels replace them (build_painel sync_reels would re-schedule them otherwise).
- New project: render its trend reels locally from the PC folder right after ingest (~20 s per reel).
- RULE (Vítor Hugo 17/12): the song must fit the PUBLISH date. Never a Christmas/seasonal/date-bound song outside its moment (e.g. no Christmas song on 17 Jan, no "Summer…" in winter); otherwise pick a trending song with no association. All reels from 18/12 on are trend reels; robot reels-trend.yml (dispatch projects) renders projects whose originals are only on MEGA. Re-check the trend lists before each new block of reels.

## 29/12 — Corim Residence ingested (from the PC folder)
- 23 PNG finals (7 wide 16:9 + 16 vertical 4:5; stems corim_<n>, "." → "-"). Calendar rebuilt from 30/12 to 06/02 (Corim alternates with SFM / G2 / SB leftovers; from 31/01 only Corim is left → next project needed before then). All unapproved.
- ORIGINALS WITHOUT MEGA: finals read from the PC are encoded to full-resolution WebP q92 and pushed to the branch `originals`, folder <id>/ (GitHub releases cannot be created from the chat). Registry field `originals: <folder>` is read by server_ingest.sh, heavy.yml, server_run.sh and site.yml.
- 5 trend reels (02, 08, 12, 20, 24/01); three existing ones moved later (SB 08→16/01, DI 12→18/01, DI 02→22/01). remix_add_project.py now keeps planned trend reels.
- story_crops.yml: for WIDE images the list is positional (s00–s03, replaces the post crops): always give 4 distinct specs.
- 29/12 18:00: branch `originals` now holds Vítor Hugo's own WebP exports (Photoshop high 80, same resolution, 65 MB instead of 167). For next projects ask for / use his "webp less size" files for the site untouched, and the PNGs only for crops, stories and reels.
- bv_url for Corim still missing (Vítor Hugo publishes the BV page and sends the link).
- BEFORE/AFTER (29/12): style `beforeafter` in reel_trend.py. scripts/align_before.py <project> <final> <viewport screenshot> aligns a 3ds Max viewport to its final (same camera) → reports/<p>/before/<stem>.jpg; plan entry needs `pan` (start/end box per image). Corim: 02/01 (finals 12, 11, 14.1, 9); the beatcut reel moved to 26/01. Viewports 04 and 08 have no matching final. Ask for viewport screenshots (same camera as the finals) with every new project.
