# Bound Visuals (WordPress): legal check and texts to paste (08/12/2026)

## What is already right
- Footer: phone with "Chamada para rede móvel nacional / Call to a national mobile network" ✅
- Footer: link to the Livro de Reclamações (Complaints Book) on every page ✅
- Privacy, Cookies & GDPR Policy page exists ✅

## What is missing or wrong
1. **Your identification** (name, NIF, address) is not on the site. Required for anyone providing services online.
2. **RAL** (alternative dispute resolution entity) is not mentioned. Required for consumer services.
3. **Cookies:** the policy says "functional and analytical cookies", but the site loads Google Analytics **before the visitor accepts anything** and sets the cookies `_ga`, `_ga_9CWHCJLG72`, `__utma`, `__utmb`, `__utmc`, `__utmz`, `__utmt` (checked by my robot on 08/12, without clicking the cookie box). In Portugal analytics cookies need consent first. Two sources:
   - an **old Stockholm theme code** (`_gaq` + `ga.js`, Universal Analytics, which Google switched off; it does nothing useful and only sets cookies);
   - a **GA4 tag** (`gtag`, G-9CWHCJLG72, with tracking of clicks on external links) in the page header.
   - The Meta (Facebook) pixel did **not** fire before consent ✅.
4. The policy talks about "employees", "newsletter" and "marketing communications" — you work alone and have no newsletter. Also has typos ("ochering").

## How to fix (you, in wp-admin)
**A. Old theme code (remove):** wp-admin → left menu **Stockholm** (theme options) → **General** → field **Google Analytics Tracking Code** (or similar name) → delete what is there → **Save**. If you can't find it, tell me and I look for another way.

**B. GA4 tag:** tell me first if you actually look at Google Analytics. If not, the cleanest is to remove it (Jetpack Stats keeps counting visits without cookies). If yes, it must only load after "Accept" in the cookie box.

**C. Replace the text of the page "Privacy, Cookies & GDPR Policy"** (Pages → that page → Edit with Elementor → click the text block → replace → Update) with this:

---

### Legal notice, Privacy and Cookies

**Who I am**
Service provider: Vítor Hugo Barros da Silva, self-employed, trading as Bound Visuals (my 3D brand).
Tax number (NIF): PT 237 021 153
Address: Largo Santa Maria de Coreixas nº 76, 4560-173 Irivo, Penafiel, Portugal
Email: info@boundvisuals.com
Phone: +351 913 215 170 (Chamada para rede móvel nacional · Call to a national mobile network)

**Complaints and dispute resolution**
You can file a complaint in the Electronic Complaints Book (Livro de Reclamações): www.livroreclamacoes.pt
In a consumer dispute, you may turn to an Alternative Dispute Resolution entity: TRIAVE – Consumer Arbitration Centre of Ave, Tâmega and Sousa (www.triave.pt), competent for Penafiel, or CNIACC – National Consumer Arbitration Centre (www.cniacc.pt). More information: www.consumidor.gov.pt

**What personal data I collect**
- Email and phone: when you contact me, I keep your contact details and message so I can reply and, if we work together, prepare proposals, carry out the work and issue invoices.
- Budget form: the details you fill in, only to prepare your quote.
- Website statistics: only if you accept them in the cookie box (see Cookies).

**Legal basis and how long I keep it**
Your request for a quote and our contract; my legal obligations (invoicing and accounting). Messages are kept for as long as the conversation or project needs them; invoicing records for the period required by Portuguese tax law.

**Who sees your data**
Only me. The website host (PTServidor) processes technical access logs for security. Your data is only passed on when the law requires it (for example, tax authorities). I never sell it.

**Cookies**
- Necessary cookies keep the site working and remember your cookie choice. They are always on.
- Statistics cookies (Google Analytics) and marketing cookies (Meta Pixel) are only used if you accept them in the cookie box. You can change your choice at any time.
- Embedded YouTube videos may set YouTube cookies when you play them.
- You can also block or delete cookies in your browser settings.

**Your rights**
You can ask to access, correct, erase, restrict or port your data, or object to its use, by writing to info@boundvisuals.com. You can also complain to the Portuguese data protection authority, CNPD (www.cnpd.pt).

**Copyright**
All images, films and texts on this site are by Vítor Hugo / Bound Visuals unless stated otherwise. Client projects are shown with permission. Please do not reuse them without written permission.

Last updated: 08/12/2026

---

**D. Footer (optional but recommended):** rename the link "Privacy, Cookies & GDPR Policy" to **"Legal, Privacy & Cookies"** so people find the identification there.

> Not legal advice: these texts follow the usual Portuguese rules for a self-employed person with a website (DL 7/2004, DL 59/2021, DL 156/2005, Lei 144/2015, RGPD). If you ever sell online with payments, the rules grow.
