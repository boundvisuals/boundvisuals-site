<?php
/**
 * Plugin Name: Bound Visuals Tweaks
 * Description: Small invisible fixes. (1) Google reCAPTCHA (Contact Form 7) loads only on pages that have a form. (2) ORIGINAL images everywhere (home grid included), first screen loads first. (3) On phones the header slides back in when you scroll up. (4) Grid video loops autoplay (muted). Delete this file to undo.
 * Version: 1.6.0
 * Author: Vítor Hugo · Bound Visuals
 */
defined('ABSPATH') || exit;

function bvtw_page_has_form(): bool {
	if (!is_singular()) return false;
	$id = get_queried_object_id();
	$content = (string) get_post_field('post_content', $id);
	if (has_shortcode($content, 'contact-form-7') || has_shortcode($content, 'contact-form')) return true;
	$el = get_post_meta($id, '_elementor_data', true);
	$el = is_string($el) ? $el : wp_json_encode($el);
	return (bool) preg_match('~contact-form-7|wpcf7|contact_form|qi_addons_for_elementor_contact_form_7~i', (string) $el);
}

add_action('wp_enqueue_scripts', function () {
	if (bvtw_page_has_form()) return;
	foreach (['google-recaptcha', 'wpcf7-recaptcha'] as $h) {
		wp_dequeue_script($h);
		wp_deregister_script($h);
	}
}, 100);


/* (2) Images keep ORIGINAL resolution and quality and load all at once, no lazy loading (Vítor Hugo 09/12).
   The output buffer only applies the PT fixes. */
add_action('template_redirect', function () {
	if (is_admin() || wp_doing_ajax() || is_feed() || (defined('REST_REQUEST') && REST_REQUEST)) return;
	if (isset($_GET['elementor-preview']) || isset($_GET['trp-edit-translation'])) return;
	ob_start(function ($h) { if (is_front_page()) $h = bvtw_grid_prio($h); $h = bvtw_fix_videos($h); return bvtw_is_pt() ? bvtw_pt_fix($h) : $h; });
}, 1);

/* (3) Phones: header comes back (fixed) when scrolling up, hides when scrolling down. CSS lives in Appearance > Custom CSS ("MENU NO TELEMÓVEL"). */
add_action('wp_footer', function () {
	?>
<script>(function(){var mq=matchMedia('(max-width:1000px)'),h=document.querySelector('header.page_header');if(!h)return;var sp=document.createElement('div');h.parentNode.insertBefore(sp,h);var y0=scrollY;addEventListener('scroll',function(){if(!mq.matches){h.classList.remove('bv-up');sp.style.height='0';return}var y=scrollY,up=y<y0;if(y<120){h.classList.remove('bv-up');sp.style.height='0'}else if(up&&!h.classList.contains('bv-up')){sp.style.height=h.offsetHeight+'px';h.classList.add('bv-up')}else if(!up&&y-y0>4&&h.classList.contains('bv-up')&&!document.querySelector('.mobile_menu.opened, nav.mobile_menu[style*="block"]')){h.classList.remove('bv-up');sp.style.height='0'}y0=y},{passive:true})})();</script>
	<?php
}, 99);


/* (4) Portuguese version (TranslatePress, /pt/): strings that the translation editor cannot reach
   (page titles, meta descriptions, hidden cookie panel, 404 page) + links to the personal site
   must go to /vitorhugo/pt/ (TranslatePress would make them /pt/vitorhugo/, which does not exist). */
function bvtw_pt_fix(string $html): string {
	static $map = [
		'>Choose which cookies you allow<' => '>Escolha os cookies que permite<',
		'>Necessary<' => '>Necessários<',
		'Required for the site to work, such as remembering this choice.' => 'Indispensáveis para o site funcionar, como lembrar esta escolha.',
		'>Always active<' => '>Sempre ativos<',
		'>Analytics<' => '>Estatísticas<',
		'Help us understand how visitors use the site, with audience measurement and visit statistics.' => 'Ajudam-me a perceber como o site é usado, com medição de audiência e estatísticas de visitas.',
		'>Advertising<' => '>Publicidade<',
		'Used to measure ad performance and show you relevant ads, including on other sites.' => 'Servem para medir o desempenho de anúncios e mostrar anúncios relevantes, também noutros sites.',
		'>All<' => '>Tudo<',
		'>Save my choices<' => '>Guardar as minhas escolhas<',
		'Bound Visuals · 3D Architectural Visualisation & CGI Studio, Portugal' => 'Bound Visuals · Visualização Arquitetónica 3D e CGI, Portugal',
		'Bound Visuals · 3D Architectural Visualisation &amp; CGI Studio, Portugal' => 'Bound Visuals · Visualização Arquitetónica 3D e CGI, Portugal',
		'Bound Visuals is Vítor Hugo\'s 3D brand in Portugal, dedicated to architectural visualisation and product CGI: photoreal images, animation and 360º for developers, architects and brands.' => 'A Bound Visuals é a marca 3D do Vítor Hugo, em Portugal, dedicada à visualização arquitetónica e ao CGI de produto: imagens fotorrealistas, animação e 360º para promotores, arquitetos e marcas.',
		'Bound Visuals is Vítor Hugo&#039;s 3D brand in Portugal, dedicated to architectural visualisation and product CGI: photoreal images, animation and 360º for developers, architects and brands.' => 'A Bound Visuals é a marca 3D do Vítor Hugo, em Portugal, dedicada à visualização arquitetónica e ao CGI de produto: imagens fotorrealistas, animação e 360º para promotores, arquitetos e marcas.',
		'About, Services & Pricing · Bound Visuals 3D Visualisation' => 'Sobre, serviços e preços · Bound Visuals, visualização 3D',
		'About, Services &amp; Pricing · Bound Visuals 3D Visualisation' => 'Sobre, serviços e preços · Bound Visuals, visualização 3D',
		'How I work at Bound Visuals: 3D architectural and product visualisation, animation and 360º. Two service levels, Direct and Studio, my process and pricing. Portugal.' => 'Como trabalho na Bound Visuals: visualização 3D de arquitetura e produto, animação e 360º. Dois níveis de serviço, Direct e Studio, o meu processo e os preços. Portugal.',
		'Get a Quote for 3D Visualisation · Bound Visuals' => 'Pedir orçamento de visualização 3D · Bound Visuals',
		'Tell me about your project and I will send a precise quote for 3D architectural or product images, animation or 360º. Plans or sketches are enough to start.' => 'Fala-me do teu projeto e envio-te um orçamento rigoroso para imagens 3D de arquitetura ou produto, animação ou 360º. Plantas ou esboços chegam para começar.',
		'Legal, Privacy & Cookies · Bound Visuals' => 'Legal, privacidade e cookies · Bound Visuals',
		'Legal, Privacy &amp; Cookies · Bound Visuals' => 'Legal, privacidade e cookies · Bound Visuals',
		'Who runs Bound Visuals, what personal data I collect and why, cookies, your rights and how to resolve a complaint.' => 'Quem gere a Bound Visuals, que dados pessoais recolho e porquê, cookies, os seus direitos e como resolver uma reclamação.',
		'>Error 404<' => '>Erro 404<',
		'>Page you are looking is Not Found<' => '>A página que procura não existe<',
		'The page you are looking for does not exist. It may have been moved, or removed altogether. Perhaps you can return back to the site’s homepage and see if you can find what you are looking for.' => 'A página que procura não existe. Pode ter sido movida ou apagada. Volte à página inicial e veja se encontra o que procura.',
		'The page you are looking for does not exist. It may have been moved, or removed altogether. Perhaps you can return back to the site&#8217;s homepage and see if you can find what you are looking for.' => 'A página que procura não existe. Pode ter sido movida ou apagada. Volte à página inicial e veja se encontra o que procura.',
		'>Back to homepage<' => '>Voltar à página inicial<',
		'>404 - Page not found · Bound Visuals<' => '>404 - Página não encontrada · Bound Visuals<',
		'School Building · Architectural Visualisation · Bound Visuals' => 'School Building · Visualização arquitetónica · Bound Visuals',
		'School Building, architectural visualisation by Bound Visuals, 3D studio in Portugal. 2026.' => 'School Building, visualização arquitetónica da Bound Visuals, marca 3D em Portugal. 2026.',
		'Apartamentos Gondomar 2 · Architectural Visualisation · Bound Visuals' => 'Apartamentos Gondomar 2 · Visualização arquitetónica · Bound Visuals',
		'Apartamentos Gondomar 2, architectural visualisation by Bound Visuals, 3D studio in Portugal. 2024.' => 'Apartamentos Gondomar 2, visualização arquitetónica da Bound Visuals, marca 3D em Portugal. 2024.',
		'Vivendas Duas Igrejas · Architectural Visualisation · Bound Visuals' => 'Vivendas Duas Igrejas · Visualização arquitetónica · Bound Visuals',
		'Vivendas Duas Igrejas, architectural visualisation by Bound Visuals, 3D studio in Portugal. Client: Space Emotions. 2023.' => 'Vivendas Duas Igrejas, visualização arquitetónica da Bound Visuals, marca 3D em Portugal. Cliente: Space Emotions. 2023.',
		'Gold Village · Architectural Visualisation · Bound Visuals' => 'Gold Village · Visualização arquitetónica · Bound Visuals',
		'Gold Village, architectural visualisation by Bound Visuals, 3D studio in Portugal. Client: Dape. 2023.' => 'Gold Village, visualização arquitetónica da Bound Visuals, marca 3D em Portugal. Cliente: Dape. 2023.',
		'Agência Funerária Santa Marta – Webdesign · 3D Animation · Bound Visuals' => 'Agência Funerária Santa Marta – Webdesign · Animação 3D · Bound Visuals',
		'Vivendas Cête · Architectural Visualisation · Bound Visuals' => 'Vivendas Cête · Visualização arquitetónica · Bound Visuals',
		'Vivendas Cête, architectural visualisation by Bound Visuals, 3D studio in Portugal. Client: Joaquim & Sofia Barroso Imobiliária. 2023.' => 'Vivendas Cête, visualização arquitetónica da Bound Visuals, marca 3D em Portugal. Cliente: Joaquim & Sofia Barroso Imobiliária. 2023.',
		'Vivendas Cête, architectural visualisation by Bound Visuals, 3D studio in Portugal. Client: Joaquim &amp; Sofia Barroso Imobiliária. 2023.' => 'Vivendas Cête, visualização arquitetónica da Bound Visuals, marca 3D em Portugal. Cliente: Joaquim &amp; Sofia Barroso Imobiliária. 2023.',
		'Audi RS 6 Avant 2020 · Automotive CGI · Bound Visuals' => 'Audi RS 6 Avant 2020 · CGI automóvel · Bound Visuals',
		'Audi RS 6 Avant 2020, automotive and marketing visualisation by Bound Visuals, 3D studio in Portugal. 2023.' => 'Audi RS 6 Avant 2020, visualização automóvel e de marketing da Bound Visuals, marca 3D em Portugal. 2023.',
		'Agência Funerária Santa Marta – Design · 3D Animation · Bound Visuals' => 'Agência Funerária Santa Marta – Design · Animação 3D · Bound Visuals',
	];
	$html = strtr($html, $map);
	return preg_replace('~(https?://(?:www\.)?boundvisuals\.com)(?:/pt)?/vitorhugo/(?!pt/)~i', '$1/vitorhugo/pt/', $html);
}
function bvtw_is_pt(): bool {
	global $TRP_LANGUAGE;
	return isset($TRP_LANGUAGE) && $TRP_LANGUAGE === 'pt_PT';
}
add_filter('trp_translated_html', function ($html, $lang = null) {
	return ($lang === 'pt_PT' || bvtw_is_pt()) ? bvtw_pt_fix($html) : $html;
}, 20, 2);

/* Old Portuguese budget page → the translated budget page. */
add_action('template_redirect', function () {
	$p = trim((string) parse_url($_SERVER['REQUEST_URI'] ?? '', PHP_URL_PATH), '/');
	if (preg_match('~^pt/vitorhugo(?:/(.*))?$~', $p, $m)) {
		$rest = trim($m[1] ?? '', '/');
		if ($rest !== 'pt' && strpos($rest, 'pt/') !== 0) $rest = trim('pt/' . $rest, '/');
		wp_redirect(home_url('/vitorhugo/' . $rest . '/'), 301);
		exit;
	}
	if ($p === 'work' || $p === 'pt/work') {
		wp_redirect(home_url($p === 'work' ? '/' : '/pt/'), 301);
		exit;
	}
	if ($p === 'obteromeuorcamento' || $p === 'pt/obteromeuorcamento') {
		wp_redirect(home_url('/pt/getmybudget/'), 301);
		exit;
	}
}, 0);

/* (5) Language switch (EN / PT) + light/dark switch in the header. Dark = default (the site as always).
   Light = whole page inverted with photos/videos re-inverted (CSS in Appearance > Custom CSS, block "MODO CLARO").
   Choice remembered in localStorage "bv-theme". */
add_action('wp_head', function () {
	echo "<script>(function(){var t=null;try{t=localStorage.getItem('bv-theme')}catch(e){}if(t!=='dark')document.documentElement.classList.add('bv-light')})()</script>\n";
}, 1);
/* (5b) Vítor Hugo pill + language/theme switch more visible (Vítor Hugo 11/12: "reforçar, não se vê bem"). */
add_action('wp_head', function () {
	echo "<style id='bv-vh-strong'>html body nav.main_menu li.bv-vh>a .menu-text{border-width:1.5px!important;padding:9px 22px 8px!important}html body .bv-vh-n{font-size:14px!important;font-weight:700!important;letter-spacing:.09em!important;opacity:1!important}html body .bv-vh-s{font-size:10px!important;font-weight:600!important;letter-spacing:.14em!important;opacity:1!important;margin-top:2px!important}html body a.bv-lang{font-size:13px!important;font-weight:700!important;opacity:1!important;letter-spacing:.12em!important}html body button.bv-theme{opacity:1!important}html body button.bv-theme svg{width:20px!important;height:20px!important}html body .bv-ut{gap:14px!important}html body .bv-ut-m a.bv-lang{font-size:12px!important}html body .bv-ut-m button.bv-theme svg{width:18px!important;height:18px!important}html body nav.mobile_menu li.bv-vh .bv-vh-n{font-size:15px!important}html body nav.mobile_menu li.bv-vh .bv-vh-s{font-size:11px!important}</style>\n";
}, 999);
add_action('wp_footer', function () {
	?>
<script>(function(){var H=document.documentElement,pt=/^\/pt(\/|$)/.test(location.pathname),other=pt?location.pathname.replace(/^\/pt/,'')||'/':'/pt'+location.pathname;var icon='<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/></svg>';function mk(){var w=document.createElement('span');w.className='bv-ut';w.innerHTML='<a class="bv-lang" href="'+other+location.search+location.hash+'" hreflang="'+(pt?'en':'pt')+'">'+(pt?'EN':'PT')+'</a><button type="button" class="bv-theme" aria-label="'+(pt?'Modo claro/escuro':'Light/dark mode')+'">'+icon+'</button>';w.querySelector('.bv-theme').addEventListener('click',function(e){e.preventDefault();var l=H.classList.toggle('bv-light');try{localStorage.setItem('bv-theme',l?'light':'dark')}catch(x){}});return w}if(pt)document.querySelectorAll('a[href*="/vitorhugo"]').forEach(function(a){a.href=a.href.replace(/\/pt\/vitorhugo\/(pt\/)?/,'/vitorhugo/pt/')});var ul=document.querySelector('nav.main_menu > ul');if(ul){var li=document.createElement('li');li.className='menu-item bv-ut-li';li.appendChild(mk());ul.appendChild(li)}var mb=document.querySelector('.mobile_menu_button');if(mb&&mb.parentNode){var m=mk();m.classList.add('bv-ut-m');mb.parentNode.insertBefore(m,mb)}})();</script>
	<?php
}, 98);


/* (6) ORIGINAL images everywhere (Vítor Hugo 09/12): no srcset, so browsers never swap in a smaller resized copy.
   Jetpack's image accelerator is switched off in Jetpack settings; images come straight from /wp-content/uploads. */
add_filter('wp_calculate_image_srcset', '__return_false');
add_filter('wp_lazy_loading_enabled', '__return_false'); // Vítor Hugo 09/12: everything loads at once, as before


/* (7) HOME GRID (Vítor Hugo 10/12): ORIGINAL files, nothing resized, nothing recompressed.
   The first 9 tiles download first (fetchpriority), the rest right after (no lazy loading).
   Grid video loops: the Post Featured Video plugin prints <video> without "muted", so browsers refuse to autoplay
   it (the tile stayed frozen on its first frame). We add muted + autoplay + loop + playsinline, on every page. */
function bvtw_grid_prio(string $h): string {
	$n = 0;
	return preg_replace_callback('/<img\b(?=[^>]*\bwp-post-image\b)/i', function () use (&$n) {
		$n++;
		return '<img fetchpriority="' . ($n <= 9 ? 'high' : 'low') . '"';
	}, $h);
}
function bvtw_fix_videos(string $h): string {
	return preg_replace_callback('/<video\b([^>]*\bpfv_htmlvideo\b[^>]*)>/i', function ($m) {
		$a = $m[1];
		foreach (['muted', 'autoplay', 'loop', 'playsinline'] as $k) if (!preg_match('/\s' . $k . '\b/i', $a)) $a .= ' ' . $k;
		return '<video' . $a . '>';
	}, $h);
}
add_action('wp_footer', function () {
	echo "<script>(function(){function go(){document.querySelectorAll('video.pfv_htmlvideo,video[autoplay]').forEach(function(v){v.muted=true;v.defaultMuted=true;v.loop=true;v.playsInline=true;if(v.paused){var p=v.play();if(p&&p.catch)p.catch(function(){})}})}go();window.addEventListener('load',go);setTimeout(go,1500);setTimeout(go,4000)})();</script>\n";
}, 99);
/* (7b) PROGRESSIVE GRID (Vítor Hugo 10/12: blank holes while 140 MB of originals download).
   Each tile first shows WordPress's own "large" copy (made at upload, ~1024 px) so the grid is complete at once,
   then the ORIGINAL file replaces it, top of the page first, 3 at a time, already decoded (no flash).
   End result on screen and in "open image in new tab" = the original file. */
/* WordPress made no smaller copies of these WebP uploads, so the light previews are made here, once, from the
   originals (GD, WebP q86, 1400 px wide / 1800 px tall max) into uploads/bv-thumbs/…-p.webp. New uploads get one
   automatically (queued on the first home visit, made by wp-cron or the robot bv-previews.yml). */
function bvtw_rel(string $url): ?string {
	$p = strpos($url, '/wp-content/uploads/');
	if ($p === false) return null;
	$rel = strtok(substr($url, $p + 20), '?#');
	return (strpos($rel, 'bv-thumbs/') === 0) ? null : rawurldecode($rel);
}
function bvtw_prev(string $rel): array {
	$up = wp_get_upload_dir();
	$t = 'bv-thumbs/' . preg_replace('/\.[a-z0-9]+$/i', '', $rel) . '-p.webp';
	return [$up['basedir'] . '/' . $t, $up['baseurl'] . '/' . str_replace('%2F', '/', rawurlencode($t))];
}
function bvtw_make_prev(int $limit = 3): int {
	$q = (array) get_option('bvtw_prev_queue', []);
	$up = wp_get_upload_dir();
	@set_time_limit(280);
	$done = 0;
	while ($q && $done < $limit) {
		$rel = array_shift($q); $done++;
		update_option('bvtw_prev_queue', $q, false);
		[$path] = bvtw_prev($rel);
		$src = $up['basedir'] . '/' . $rel;
		if (is_file($path) || !is_file($src)) continue;
		$ed = wp_get_image_editor($src);
		if (is_wp_error($ed)) continue;
		$sz = $ed->get_size();
		$land = $sz['width'] >= $sz['height'];
		$ed->set_quality(86);
		$ed->resize($land ? 1400 : null, $land ? null : 1800, false);
		wp_mkdir_p(dirname($path));
		$ed->save($path, 'image/webp');
	}
	if ($q && !wp_next_scheduled('bvtw_make_prev')) wp_schedule_single_event(time() + 60, 'bvtw_make_prev');
	return count($q);
}
add_action('bvtw_make_prev', function () { bvtw_make_prev(3); });
add_filter('wp_get_attachment_image_attributes', function ($attr, $att, $size) {
	if (is_admin() || !is_front_page() || strpos($attr['class'] ?? '', 'wp-post-image') === false) return $attr;
	$big = $attr['src'] ?? ''; $rel = $big ? bvtw_rel($big) : null;
	if (!$rel) return $attr;
	[$path, $url] = bvtw_prev($rel);
	if (is_file($path)) { $attr['data-full'] = $big; $attr['src'] = $url; unset($attr['srcset'], $attr['sizes']); }
	else {
		$q = (array) get_option('bvtw_prev_queue', []);
		if (!in_array($rel, $q, true)) { $q[] = $rel; update_option('bvtw_prev_queue', $q, false); }
		if (!wp_next_scheduled('bvtw_make_prev')) wp_schedule_single_event(time() + 30, 'bvtw_make_prev');
	}
	return $attr;
}, 20, 3);
add_action('rest_api_init', function () {
	register_rest_route('bv/v1', '/previews', ['methods' => 'POST', 'permission_callback' => fn() => current_user_can('edit_others_posts'),
		'callback' => function ($r) {
			if ($r->get_param('scan')) {
				$ids = get_posts(['post_type' => 'any', 'posts_per_page' => -1, 'fields' => 'ids', 'meta_key' => '_thumbnail_id', 'post_status' => 'publish']);
				$q = (array) get_option('bvtw_prev_queue', []);
				foreach ($ids as $id) { $u = wp_get_attachment_url((int) get_post_thumbnail_id($id)); if ($u && ($x = bvtw_rel($u))) $q[] = $x; }
				update_option('bvtw_prev_queue', array_values(array_unique($q)), false);
			}
			return ['left' => bvtw_make_prev((int) ($r->get_param('n') ?: 3))];
		}]);
});
add_action('wp_footer', function () {
	if (!is_front_page()) return;
	echo "<script>(function(){var q=[],busy=0,MAX=3;function pump(){while(busy<MAX&&q.length){var im=q.shift();var u=im.getAttribute('data-full');if(!u||im.dataset.ld)continue;im.dataset.ld='1';busy++;(function(im,u){var n=new Image();n.decoding='async';n.src=u;var done=function(){busy--;pump()};(n.decode?n.decode():new Promise(function(r,j){n.onload=r;n.onerror=j})).then(function(){im.src=u;im.removeAttribute('data-full');done()}).catch(function(){im.src=u;im.removeAttribute('data-full');done()})})(im,u)}}function front(im){var i=q.indexOf(im);if(i>=0)q.splice(i,1);q.unshift(im);pump()}var all=[].slice.call(document.querySelectorAll('img[data-full]'));if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){io.unobserve(e.target);front(e.target)}})},{rootMargin:'800px 0px'});all.forEach(function(im){io.observe(im)})}window.addEventListener('load',function(){setTimeout(function(){all.forEach(function(im){if(q.indexOf(im)<0)q.push(im)});pump()},1500)})})();</script>\n";
}, 98);
/* one-time cleanup of the old sized-copies queue (10/12) */
add_action('init', function () {
	if (get_option('bvtw_thumb_queue') !== false) delete_option('bvtw_thumb_queue');
	if (wp_next_scheduled('bvtw_make_thumbs')) wp_clear_scheduled_hook('bvtw_make_thumbs');
});

/* (8) Maintenance helpers for the robot (Editor+). Nothing here is public or changes the site.
   backup-options: copies the theme/Elementor settings to /home/<user>/bv-backups (outside the website) before a theme update.
*/
add_action('rest_api_init', function () {
	$perm = fn() => current_user_can('edit_others_posts');
	register_rest_route('bv/v1', '/backup-options', ['methods' => 'POST', 'permission_callback' => $perm, 'callback' => function () {
		global $wpdb;
		$rows = $wpdb->get_results("SELECT option_name, option_value FROM {$wpdb->options} WHERE option_name LIKE '%stockholm%' OR option_name LIKE 'qode%' OR option_name LIKE 'theme_mods_%' OR option_name LIKE 'elementor%' OR option_name LIKE 'widget_%' OR option_name LIKE 'sidebars_widgets' OR option_name IN ('template','stylesheet','current_theme')", ARRAY_A);
		$dir = dirname(untrailingslashit(ABSPATH)) . '/bv-backups';
		wp_mkdir_p($dir);
		$f = $dir . '/options-' . gmdate('Ymd-His') . '.json';
		$ok = file_put_contents($f, wp_json_encode($rows));
		return ['file' => basename($f), 'rows' => count($rows), 'bytes' => $ok, 'theme' => wp_get_theme()->get('Version'), 'parent' => wp_get_theme(get_template())->get('Version'),
			'core' => (function () { if (!function_exists('get_plugins')) require_once ABSPATH . 'wp-admin/includes/plugin.php'; foreach (get_plugins() as $k => $p) if (strpos($k, 'stockholm-core') === 0) return $p['Version']; return null; })()];
	}]);
});
