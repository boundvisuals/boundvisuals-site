# Auditoria boundvisuals.com — 08/12/2026 (só leitura, nada mudado)

Feita com a sessão do Vítor Hugo no wp-admin (navegador da app). WordPress 7.1.5, tema Stockholm 8.10, 32 plugins ativos.

## A. Legal e privacidade
1. Google Analytics em dobro: tag gtag G-9CWHCJLG72 + código antigo `_gaq`/ga.js com o mesmo ID G- (o código antigo não funciona com IDs GA4: só pesa). Ambos carregam antes de qualquer consentimento.
2. Caixa de cookies (GDPR Cookie Consent Notice Box) é só um aviso: não bloqueia nada.
3. Formulário de orçamento (EN e PT) pede nº de cartão de cidadão, NIF e morada do representante antes de qualquer negócio → contra a minimização de dados (RGPD art. 5.º). Texto em "we/nós".
4. Política de privacidade: sem identificação (NIF/morada), sem RAL, fala de dados que não se aplicam. Texto novo pronto em docs/bv-legal-textos.md.
5. reCAPTCHA v3 da Google carregado em TODAS as páginas (Contact Form 7) + segundo plugin reCaptcha (BestWebSoft) duplicado.

## B. Segurança e manutenção
6. ACF PRO 5.9.1 (2020), pasta "advanced-custom-fields-pro-master" (não oficial). Atualização para 6.8.12 disponível mas precisa de licença.
7. Atualização do WordPress disponível + 5 plugins (ACF PRO, Limit Login, Loco Translate, PixelYourSite, Simple Custom CSS and JS).
8. Plugins repetidos ou sem uso aparente: Google XML Sitemaps (2.º sitemap; SEOPress já faz), 3 duplicadores (Duplicate Page, Yoast Duplicate Post, Duplicate Menu), 3 plugins de CSS (Simple CSS, SiteOrigin CSS, Simple Custom CSS and JS), Loco Translate, Redirect 404 to Homepage, reCaptcha BestWebSoft, Add Code to Head (provável origem do GA).
9. Utilizadores: boundvisuals (admin) e claude-robot (editor). OK.

## C. Imagens e velocidade
10. Jetpack Site Accelerator (i0.wp.com) recodifica as imagens: School Building exterior 11 — original WebP 4,9 MB → servido como JPEG 8,4 MB (mais pesado e recomprimido; quebra a regra "original sem perdas").
11. Home: 104 scripts + 30 CSS; HTML gerado em 3,1–3,8 s (sem cache — cache recusada pelo Vítor Hugo, não voltar a propor).

## D. SEO
12. SEOPress voltou a estar ativo e mete um 2.º schema partido ("Bound Visuals %%sep%% It's bound to happen", Organization com descrição "Bound Visuals") por cima do bv-seo.
13. Títulos/descrições do bv-seo dizem "CGI Studio"/"3D studio" → Bound Visuals é marca, não estúdio.
14. Info, Get my budget, Obter o meu orçamento, Privacy: títulos fracos ("Bound Visuals - Info") e todas com a descrição da home.
15. Páginas de projeto sem H1.
16. Páginas inexistentes redirecionam para a home (soft 404, o Google não gosta).
17. robots.txt aponta 3 sitemaps (um deles, sitemap.html, não existe).
18. Favicon = JPG 512 px fora do "Ícone do site" do WordPress.

## E. Textos (Info / orçamento)
19. Team: bio antiga ("Unparalleled ability…", "Performance Ads Designer · AI Expert") → descrição única nova (docs/bio.yml) e cargo só 3D.
20. Erros: "3 revision round" → "rounds"; PT "propocionar" → "proporcionar", "arquitectura"/"arquitetura" misturado; nós → eu.
21. Comentários abertos por defeito (não há posts) → fechar.
