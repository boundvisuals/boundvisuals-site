<?php
/**
 * Plugin Name: Bound Visuals Tweaks
 * Description: Small invisible fixes. (1) Google reCAPTCHA (Contact Form 7) loads only on pages that have a form. (2) Project pages show the ORIGINAL images; only the home grid uses sized copies (WebP, 2x the size shown on screen). (3) On phones the header slides back in when you scroll up. Delete this file to undo.
 * Version: 1.4.0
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
	ob_start(function ($h) { if (is_front_page()) $h = bvtw_grid_thumbs($h); return bvtw_is_pt() ? bvtw_pt_fix($h) : $h; });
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
add_action('wp_footer', function () {
	?>
<script>(function(){var H=document.documentElement,pt=/^\/pt(\/|$)/.test(location.pathname),other=pt?location.pathname.replace(/^\/pt/,'')||'/':'/pt'+location.pathname;var icon='<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/></svg>';function mk(){var w=document.createElement('span');w.className='bv-ut';w.innerHTML='<a class="bv-lang" href="'+other+location.search+location.hash+'" hreflang="'+(pt?'en':'pt')+'">'+(pt?'EN':'PT')+'</a><button type="button" class="bv-theme" aria-label="'+(pt?'Modo claro/escuro':'Light/dark mode')+'">'+icon+'</button>';w.querySelector('.bv-theme').addEventListener('click',function(e){e.preventDefault();var l=H.classList.toggle('bv-light');try{localStorage.setItem('bv-theme',l?'light':'dark')}catch(x){}});return w}if(pt)document.querySelectorAll('a[href*="/vitorhugo"]').forEach(function(a){a.href=a.href.replace(/\/pt\/vitorhugo\/(pt\/)?/,'/vitorhugo/pt/')});var ul=document.querySelector('nav.main_menu > ul');if(ul){var li=document.createElement('li');li.className='menu-item bv-ut-li';li.appendChild(mk());ul.appendChild(li)}var mb=document.querySelector('.mobile_menu_button');if(mb&&mb.parentNode){var m=mk();m.classList.add('bv-ut-m');mb.parentNode.insertBefore(m,mb)}})();</script>
	<?php
}, 98);


/* (6) ORIGINAL images everywhere (Vítor Hugo 09/12): no srcset, so browsers never swap in a smaller resized copy.
   Jetpack's image accelerator is switched off in Jetpack settings; images come straight from /wp-content/uploads. */
add_filter('wp_calculate_image_srcset', '__return_false');
add_filter('wp_lazy_loading_enabled', '__return_false'); // Vítor Hugo 09/12: everything loads at once, as before


/* (7) HOME GRID ONLY (Vítor Hugo 10/12): the grid shows tiles ~300-600 px wide, but the originals are 5000-6600 px
   (139 MB on the home page, 8 s per tile). The grid gets sized copies made ONCE on this server from the originals:
   WebP quality 92 at 800 / 1400 / 2000 px wide (2x the tile size, so sharp on retina/4K). The browser picks one.
   Project pages, lightboxes and every other page keep the ORIGINAL files, untouched.
   Copies live in wp-content/uploads/bv-thumbs/ (safe to delete: they are re-made automatically). */
const BVTW_TW = [800, 1400, 2000];
function bvtw_rel(string $url): ?string {
	$p = strpos($url, '/wp-content/uploads/');
	if ($p === false) return null;
	$rel = strtok(substr($url, $p + 20), '?#');
	return (strpos($rel, 'bv-thumbs/') === 0) ? null : rawurldecode($rel);
}
function bvtw_thumb(string $rel, int $w): array {
	$up = wp_get_upload_dir();
	$t = 'bv-thumbs/' . preg_replace('/\.[a-z0-9]+$/i', '', $rel) . "-w$w.webp";
	return [$up['basedir'] . '/' . $t, $up['baseurl'] . '/' . str_replace('%2F', '/', rawurlencode($t))];
}
function bvtw_grid_map(): array {
	static $m = null;
	if ($m === null) { $f = wp_get_upload_dir()['basedir'] . '/bv-thumbs/map.json'; $m = is_file($f) ? (array) json_decode((string) file_get_contents($f), true) : []; }
	return $m;
}
function bvtw_grid_thumbs(string $h): string {
	$missing = []; $n = 0;
	$h = preg_replace_callback('/<img\b[^>]*\bwp-post-image\b[^>]*>/i', function ($m) use (&$missing, &$n) {
		$tag = $m[0]; $n++;
		$prio = $n <= 9 ? 'high' : 'low';   // first screen first, the rest right after (no lazy loading)
		$tag = preg_replace('/<img\b/i', '<img fetchpriority="' . $prio . '"', $tag, 1);
		if (!preg_match('/\ssrc="([^"]+)"/', $tag, $s)) return $tag;
		$rel = bvtw_rel($s[1]);
		if (!$rel) return $tag;
		/* (a) FULL RESOLUTION, light WebP made by the robot (bv-grid.yml, cwebp): one file, original pixel size. */
		$map = bvtw_grid_map();
		if (isset($map[$rel])) {
			if ($map[$rel] === 'orig') return $tag;               // the original is already the lightest version
			$url = wp_get_upload_dir()['baseurl'] . '/bv-thumbs/' . str_replace('%2F', '/', rawurlencode($map[$rel]));
			return str_replace($s[0], ' src="' . esc_url($url) . '"', $tag);
		}
		/* (b) fallback until the robot has run for a new image: sized copies */
		$ow = preg_match('/\swidth="(\d+)"/', $tag, $w) ? (int) $w[1] : 99999;
		$set = []; $need = false;
		foreach (BVTW_TW as $tw) {
			if ($tw >= $ow) continue;
			[$path, $url] = bvtw_thumb($rel, $tw);
			if (is_file($path)) $set[$tw] = $url; else $need = true;
		}
		if ($need) $missing[] = $rel;
		if (!$set) return $tag;
		$src = end($set);
		$ss = implode(', ', array_map(fn($w, $u) => "$u {$w}w", array_keys($set), $set));
		$tag = str_replace($s[0], ' src="' . esc_url($src) . '"', $tag);
		return preg_replace('/<img\b/i', '<img srcset="' . esc_attr($ss) . '" sizes="(max-width: 600px) 100vw, (max-width: 1000px) 50vw, 34vw"', $tag, 1);
	}, $h);
	if ($missing) {
		$q = array_values(array_unique(array_merge((array) get_option('bvtw_thumb_queue', []), $missing)));
		update_option('bvtw_thumb_queue', $q, false);
		if (!wp_next_scheduled('bvtw_make_thumbs')) wp_schedule_single_event(time() + 30, 'bvtw_make_thumbs');
	}
	return $h;
}
function bvtw_make_thumbs(int $limit = 3): int {
	$q = (array) get_option('bvtw_thumb_queue', []);
	$up = wp_get_upload_dir();
	$mime = wp_image_editor_supports(['mime_type' => 'image/webp']) ? 'image/webp' : null;
	if (!$mime) return -1;
	@set_time_limit(280);
	$done = 0;
	while ($q && $done < $limit) {
		$rel = array_shift($q);
		$src = $up['basedir'] . '/' . $rel;
		if (is_file($src)) {
			foreach (array_reverse(BVTW_TW) as $tw) {
				[$path] = bvtw_thumb($rel, $tw);
				if (is_file($path)) continue;
				$ed = wp_get_image_editor($src);
				if (is_wp_error($ed)) break;
				$sz = $ed->get_size();
				if ($tw >= $sz['width']) continue;
				$ed->set_quality(92);
				$ed->resize($tw, null, false);
				wp_mkdir_p(dirname($path));
				$ed->save($path, $mime);
			}
		}
		$done++;
		update_option('bvtw_thumb_queue', $q, false);
	}
	if ($q && !wp_next_scheduled('bvtw_make_thumbs')) wp_schedule_single_event(time() + 60, 'bvtw_make_thumbs');
	return count($q);
}
add_action('bvtw_make_thumbs', function () { bvtw_make_thumbs(3); });
/* Admin-only batch runner: /wp-admin/admin-ajax.php?action=bvtw_thumbs[&scan=1] (scan = queue every portfolio featured image). */
add_action('wp_ajax_bvtw_thumbs', function () {
	if (!current_user_can('manage_options')) wp_die('no', 403);
	if (!empty($_GET['scan'])) {
		$ids = get_posts(['post_type' => 'any', 'posts_per_page' => -1, 'fields' => 'ids', 'meta_key' => '_thumbnail_id', 'post_status' => 'publish']);
		$q = (array) get_option('bvtw_thumb_queue', []);
		foreach ($ids as $id) { $u = wp_get_attachment_url((int) get_post_thumbnail_id($id)); if ($u && ($r = bvtw_rel($u))) $q[] = $r; }
		update_option('bvtw_thumb_queue', array_values(array_unique($q)), false);
	}
	wp_send_json(['left' => bvtw_make_thumbs((int) ($_GET['n'] ?? 2)), 'webp' => wp_image_editor_supports(['mime_type' => 'image/webp'])]);
});

/* Same batch runner for the robot (REST, Editor+): POST /wp-json/bv/v1/thumbs {scan:1, n:2} */
add_action('rest_api_init', function () {
	register_rest_route('bv/v1', '/thumbs', ['methods' => 'POST', 'permission_callback' => fn() => current_user_can('edit_others_posts'),
		'callback' => function ($r) {
			if ($r->get_param('scan')) {
				$ids = get_posts(['post_type' => 'any', 'posts_per_page' => -1, 'fields' => 'ids', 'meta_key' => '_thumbnail_id', 'post_status' => 'publish']);
				$q = (array) get_option('bvtw_thumb_queue', []);
				foreach ($ids as $id) { $u = wp_get_attachment_url((int) get_post_thumbnail_id($id)); if ($u && ($x = bvtw_rel($u))) $q[] = $x; }
				update_option('bvtw_thumb_queue', array_values(array_unique($q)), false);
			}
			if ($r->get_param('list')) {
				$ids = get_posts(['post_type' => 'any', 'posts_per_page' => -1, 'fields' => 'ids', 'meta_key' => '_thumbnail_id', 'post_status' => 'publish']);
				$out = [];
				foreach ($ids as $id) { $u = wp_get_attachment_url((int) get_post_thumbnail_id($id)); if ($u && ($x = bvtw_rel($u))) $out[] = $x; }
				return ['rels' => array_values(array_unique($out))];
			}
			$t = microtime(true);
			$left = bvtw_make_thumbs((int) ($r->get_param('n') ?: 2));
			$e = wp_get_image_editor(ABSPATH . 'wp-admin/images/wordpress-logo.png');
			return ['left' => $left, 'secs' => round(microtime(true) - $t, 1), 'webp' => wp_image_editor_supports(['mime_type' => 'image/webp']),
				'editor' => is_wp_error($e) ? $e->get_error_message() : get_class($e), 'cron_next' => wp_next_scheduled('bvtw_make_thumbs')];
		}]);
});

/* (8) Maintenance helpers for the robot (Editor+). Nothing here is public or changes the site.
   backup-options: copies the theme/Elementor settings to /home/<user>/bv-backups (outside the website) before a theme update.
   sizetest: measures how heavy full-resolution WebP copies would be (writes to temp, deletes, reports bytes). */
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
	register_rest_route('bv/v1', '/sizetest', ['methods' => 'POST', 'permission_callback' => $perm, 'callback' => function ($r) {
		$up = wp_get_upload_dir(); $out = [];
		foreach ((array) $r->get_param('rel') as $rel) {
			$src = $up['basedir'] . '/' . $rel;
			if (!is_file($src)) { $out[$rel] = 'missing'; continue; }
			$row = ['orig' => filesize($src)];
			foreach ([92, 85] as $q) {
				$ed = wp_get_image_editor($src); if (is_wp_error($ed)) break;
				$ed->set_quality($q); $t = get_temp_dir() . 'bvst-' . wp_generate_password(6, false) . '.webp';
				$sv = $ed->save($t, 'image/webp'); $row["q$q"] = is_file($t) ? filesize($t) : 'err'; @unlink($t);
			}
			$sz = getimagesize($src); $row['px'] = $sz[0] . 'x' . $sz[1];
			$out[$rel] = $row;
		}
		return $out;
	}]);
});
