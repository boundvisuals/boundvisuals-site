<?php
/**
 * Plugin Name: Bound Visuals Grid Thumbnails
 * Description: On a project page (Portfolio), a box "Miniaturas na grelha" lets you pick images (or "all images of the page"). Each one becomes an extra tile in the home grid that links back to the project page. Tiles are created, updated and removed automatically. Delete this file to stop creating tiles (existing tiles stay).
 * Version: 1.0.0
 * Author: Vítor Hugo · Bound Visuals
 *
 * Generated tiles are normal portfolio_page items marked with meta _bv_twin_of (= parent id) and _bv_twin_img (= attachment id).
 * They carry: the image as featured image, the parent's title and categories, Page Links To -> parent permalink, noindex.
 * Manual tiles (made by hand) have no _bv_twin_of and are NEVER touched by this plugin.
 */
defined('ABSPATH') || exit;

const BVGT_PT  = 'portfolio_page';
const BVGT_TAX = 'portfolio_category';

/* ---------- helpers ---------- */

function bvgt_is_twin(int $id): bool { return (bool) get_post_meta($id, '_bv_twin_of', true); }

function bvgt_ids(string $s): array {
	return array_values(array_unique(array_filter(array_map('intval', preg_split('/[,\s]+/', $s, -1, PREG_SPLIT_NO_EMPTY)))));
}

function bvgt_is_image(int $id): bool {
	return $id > 0 && get_post_type($id) === 'attachment' && wp_attachment_is_image($id);
}

/** Attachment ids of every image used in the page's Elementor data, in page order. */
function bvgt_page_images(int $pid): array {
	$raw = get_post_meta($pid, '_elementor_data', true);
	if (!$raw) return [];
	$data = is_string($raw) ? json_decode($raw, true) : $raw;
	if (!is_array($data)) return [];
	$out = [];
	$walk = function ($n) use (&$walk, &$out) {
		if (!is_array($n)) return;
		if (isset($n['url']) && is_string($n['url']) && preg_match('~\.(jpe?g|png|webp|gif|avif)(\?|$)~i', $n['url'])) {
			$id = isset($n['id']) && is_numeric($n['id']) ? (int) $n['id'] : 0;
			if (!$id) $id = (int) attachment_url_to_postid($n['url']);
			if ($id) $out[] = $id;
		}
		foreach ($n as $v) if (is_array($v)) $walk($v);
	};
	$walk($data);
	$out = array_values(array_unique($out));
	return array_values(array_filter($out, 'bvgt_is_image'));
}

/** Final list of images that must exist as tiles. */
function bvgt_effective(int $pid): array {
	$manual = bvgt_ids((string) get_post_meta($pid, '_bv_twin_imgs', true));
	$excl   = bvgt_ids((string) get_post_meta($pid, '_bv_twin_excl', true));
	$auto   = get_post_meta($pid, '_bv_twin_auto', true) === '1';
	$list   = $manual;
	if ($auto) $list = array_merge(bvgt_page_images($pid), $list);
	$list = array_values(array_unique(array_diff($list, $excl)));
	return array_values(array_filter($list, 'bvgt_is_image'));
}

/** Videos picked for tiles (looping, muted, no controls). */
function bvgt_effective_vids(int $pid): array {
	return array_values(array_filter(bvgt_ids((string) get_post_meta($pid, '_bv_twin_vids', true)), fn($i) => $i > 0 && get_post_type($i) === 'attachment' && wp_attachment_is('video', $i)));
}

function bvgt_twins(int $pid): array { // img id => twin post id
	$ids = get_posts(['post_type' => BVGT_PT, 'post_status' => 'any', 'numberposts' => -1, 'fields' => 'ids',
		'meta_key' => '_bv_twin_of', 'meta_value' => $pid, 'suppress_filters' => true]);
	$map = [];
	foreach ($ids as $t) $map[(int) get_post_meta($t, '_bv_twin_img', true)] = (int) $t;
	return $map;
}

/* ---------- the sync ---------- */

function bvgt_sync(int $pid): array {
	static $busy = false;
	$res = ['created' => 0, 'updated' => 0, 'removed' => 0, 'total' => 0];
	if ($busy) return $res;
	$p = get_post($pid);
	if (!$p || $p->post_type !== BVGT_PT || bvgt_is_twin($pid)) return $res;
	$busy = true;
	$imgs  = bvgt_effective($pid);
	$vids  = bvgt_effective_vids($pid);
	$want  = array_merge($imgs, $vids);
	$have  = bvgt_twins($pid);
	$poster = (int) get_post_thumbnail_id($pid);
	if (!$poster && $imgs) $poster = $imgs[0];
	$status = ($p->post_status === 'publish' && get_post_meta($pid, '_bv_twin_draft', true) !== '1') ? 'publish' : 'draft';
	$qode = [];   // same Stockholm portfolio options as the project page (not the SEO ones), so tiles behave like the hand-made ones
	foreach (get_post_meta($pid) as $k => $v) if (strpos($k, 'qode_') === 0 && strpos($k, 'qode_seo_') !== 0 && isset($v[0])) $qode[$k] = maybe_unserialize($v[0]);
	$link  = get_permalink($pid);
	$terms = wp_get_object_terms($pid, BVGT_TAX, ['fields' => 'ids']);
	if (is_wp_error($terms)) $terms = [];

	foreach ($have as $img => $tid) {
		if (!in_array($img, $want, true)) { wp_delete_post($tid, true); $res['removed']++; unset($have[$img]); }
	}
	foreach ($want as $img) {
		$isv = in_array($img, $vids, true);
		$meta = $qode + ['_thumbnail_id' => $isv ? $poster : $img, '_bv_twin_video' => $isv ? $img : '', '_links_to' => $link, '_wp_page_template' => 'default',
			'_bv_twin_of' => $pid, '_bv_twin_img' => $img, '_seopress_robots_index' => 'yes'];
		if (isset($have[$img])) {
			$tid = $have[$img];
			$cur = get_post($tid);
			if ($cur && ($cur->post_title !== $p->post_title || $cur->post_status !== $status)) {
				wp_update_post(['ID' => $tid, 'post_title' => $p->post_title, 'post_status' => $status]);
				$res['updated']++;
			}
			foreach ($meta as $k => $v) if (get_post_meta($tid, $k, true) != $v) update_post_meta($tid, $k, $v);
		} else {
			$tid = wp_insert_post(['post_type' => BVGT_PT, 'post_status' => $status, 'post_title' => $p->post_title,
				'post_name' => $p->post_name . '-g' . $img, 'post_author' => $p->post_author, 'meta_input' => $meta], true);
			if (is_wp_error($tid)) continue;
			$res['created']++;
		}
		wp_set_object_terms($tid, array_map('intval', $terms), BVGT_TAX);
	}
	$res['total'] = count($want);
	$busy = false;
	return $res;
}

/* ---------- hooks: sync on save, trash, delete ---------- */

add_action('save_post_' . BVGT_PT, function ($pid, $post) {
	if (wp_is_post_revision($pid) || wp_is_post_autosave($pid) || bvgt_is_twin($pid)) return;
	if (isset($_POST['bvgt_nonce']) && wp_verify_nonce($_POST['bvgt_nonce'], 'bvgt_save') && current_user_can('edit_post', $pid)) {
		update_post_meta($pid, '_bv_twin_auto', !empty($_POST['bvgt_auto']) ? '1' : '0');
		update_post_meta($pid, '_bv_twin_imgs', implode(',', bvgt_ids((string) ($_POST['bvgt_imgs'] ?? ''))));
		update_post_meta($pid, '_bv_twin_excl', implode(',', bvgt_ids((string) ($_POST['bvgt_excl'] ?? ''))));
		update_post_meta($pid, '_bv_twin_vids', implode(',', bvgt_ids((string) ($_POST['bvgt_vids'] ?? ''))));
	}
	if ($post->post_status === 'auto-draft') return;
	if (get_post_meta($pid, '_bv_twin_auto', true) === '1' || get_post_meta($pid, '_bv_twin_imgs', true) || get_post_meta($pid, '_bv_twin_vids', true) || bvgt_twins($pid)) bvgt_sync($pid);
}, 30, 2);

add_action('elementor/editor/after_save', function ($pid) { // images changed in Elementor
	if (get_post_type($pid) === BVGT_PT && !bvgt_is_twin($pid) && get_post_meta($pid, '_bv_twin_auto', true) === '1') bvgt_sync((int) $pid);
}, 20);

add_action('wp_trash_post', function ($pid) {
	if (get_post_type($pid) !== BVGT_PT || bvgt_is_twin($pid)) return;
	foreach (bvgt_twins($pid) as $t) wp_update_post(['ID' => $t, 'post_status' => 'draft']);
});
add_action('before_delete_post', function ($pid) {
	if (get_post_type($pid) !== BVGT_PT || bvgt_is_twin($pid)) return;
	foreach (bvgt_twins($pid) as $t) wp_delete_post($t, true);
});

/* ---------- front end: a video tile shows a looping, muted, controls-free video instead of the image ---------- */

add_filter('post_thumbnail_html', function ($html, $post_id) {
	if (get_post_type($post_id) !== BVGT_PT) return $html;
	$vid = (int) get_post_meta($post_id, '_bv_twin_video', true);
	if (!$vid) return $html;
	$src = wp_get_attachment_url($vid);
	if (!$src) return $html;
	$m = wp_get_attachment_metadata($vid);
	$w = !empty($m['width']) ? (int) $m['width'] : 0;
	$h = !empty($m['height']) ? (int) $m['height'] : 0;
	$poster = get_the_post_thumbnail_url($post_id, 'full');
	return '<video class="bvgt-video wp-post-video" src="' . esc_url($src) . '"' . ($poster ? ' poster="' . esc_url($poster) . '"' : '')
		. ($w && $h ? ' width="' . $w . '" height="' . $h . '"' : '')
		. ' autoplay muted loop playsinline preload="auto" disablepictureinpicture disableremoteplayback controlslist="nodownload nofullscreen noremoteplayback"'
		. ' style="display:block;width:100%;height:auto;pointer-events:none"></video>';
}, 20, 2);

/* ---------- admin: keep generated tiles out of the normal list ---------- */

add_action('pre_get_posts', function ($q) {
	if (!is_admin() || !$q->is_main_query() || $q->get('post_type') !== BVGT_PT) return;
	if (!empty($_GET['bv_twins'])) { $q->set('meta_key', '_bv_twin_of'); return; }
	$mq = (array) $q->get('meta_query');
	$mq[] = ['key' => '_bv_twin_of', 'compare' => 'NOT EXISTS'];
	$q->set('meta_query', $mq);
});
add_filter('views_edit-' . BVGT_PT, function ($v) {
	global $wpdb;
	$n = (int) $wpdb->get_var("SELECT COUNT(*) FROM {$wpdb->postmeta} WHERE meta_key='_bv_twin_of'");
	if ($n) $v['bvtwins'] = '<a href="' . esc_url(admin_url('edit.php?post_type=' . BVGT_PT . '&bv_twins=1')) . '"' . (!empty($_GET['bv_twins']) ? ' class="current"' : '') . '>Miniaturas geradas <span class="count">(' . $n . ')</span></a>';
	return $v;
});

/* ---------- the box ---------- */

add_action('add_meta_boxes', function () {
	global $post;
	if ($post && bvgt_is_twin($post->ID)) return;
	add_meta_box('bvgt', 'Miniaturas na grelha', 'bvgt_box', BVGT_PT, 'normal', 'high');
});

add_action('admin_enqueue_scripts', function ($hook) {
	if (in_array($hook, ['post.php', 'post-new.php'], true) && get_post_type() === BVGT_PT) wp_enqueue_media();
});

function bvgt_thumb(int $id): string {
	$u = wp_get_attachment_image_url($id, 'thumbnail');
	return $u ?: (string) wp_get_attachment_url($id);
}

function bvgt_box($post) {
	$pid = (int) $post->ID;
	$auto = get_post_meta($pid, '_bv_twin_auto', true) === '1';
	$manual = bvgt_ids((string) get_post_meta($pid, '_bv_twin_imgs', true));
	$excl = bvgt_ids((string) get_post_meta($pid, '_bv_twin_excl', true));
	$page = bvgt_page_images($pid);
	$vids = bvgt_ids((string) get_post_meta($pid, '_bv_twin_vids', true));
	$vnames = [];
	foreach ($vids as $v) $vnames[$v] = wp_basename((string) get_attached_file($v));
	$thumbs = [];
	foreach (array_unique(array_merge($page, $manual, $excl)) as $i) $thumbs[$i] = bvgt_thumb($i);
	$made = count(bvgt_twins($pid));
	wp_nonce_field('bvgt_save', 'bvgt_nonce');
	?>
	<div id="bvgt">
		<p style="margin-top:0">Cada imagem aqui vira uma miniatura na grelha da home, e leva de volta a esta página. As miniaturas são criadas ao carregares em <b>Atualizar</b>.
			Já criadas: <b id="bvgt-made"><?php echo $made; ?></b>.</p>
		<p>
			<label><input type="checkbox" name="bvgt_auto" id="bvgt-auto" value="1" <?php checked($auto); ?>>
				<b>Usar todas as imagens desta página</b> (automático: também atualiza quando guardas no Elementor)</label>
		</p>
		<p>
			<button type="button" class="button" id="bvgt-pick">Escolher imagens da biblioteca…</button>
			<button type="button" class="button" id="bvgt-clear">Limpar tudo</button>
			<span id="bvgt-count" style="margin-left:10px;color:#555"></span>
		</p>
		<p style="margin:0 0 4px"><b>Imagens</b></p>
		<div id="bvgt-grid" style="display:flex;flex-wrap:wrap;gap:6px;max-height:420px;overflow:auto"></div>
		<p style="margin:16px 0 4px"><b>Vídeos como miniatura</b> (em loop, sem som e sem controlos)
			<button type="button" class="button" id="bvgt-pickv" style="margin-left:8px">Escolher vídeos…</button></p>
		<div id="bvgt-vgrid" style="display:flex;flex-wrap:wrap;gap:6px;margin-bottom:8px"></div>
		<input type="hidden" name="bvgt_imgs" id="bvgt-imgs" value="<?php echo esc_attr(implode(',', $manual)); ?>">
		<input type="hidden" name="bvgt_vids" id="bvgt-vids" value="<?php echo esc_attr(implode(',', $vids)); ?>">
		<input type="hidden" name="bvgt_excl" id="bvgt-excl" value="<?php echo esc_attr(implode(',', $excl)); ?>">
		<p class="description">Para tirar uma miniatura, clica no ×. Para desfazer tudo, "Limpar tudo" (desliga o automático e remove as miniaturas ao Atualizar).</p>
	</div>
	<script>
	jQuery(function ($) {
		var T = <?php echo wp_json_encode($thumbs); ?>, P = <?php echo wp_json_encode(array_map('intval', $page)); ?>;
		var V = <?php echo wp_json_encode((object) $vnames); ?>, vid = $('#bvgt-vids').val() ? $('#bvgt-vids').val().split(',').map(Number) : [];
		function renderV() {
			var g = $('#bvgt-vgrid').empty();
			vid.forEach(function (i) {
				var d = $('<div style="position:relative;padding:8px 26px 8px 10px;background:#eee;font-size:12px;max-width:260px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap"></div>').text('▶ ' + (V[i] || ('#' + i)));
				$('<a href="#" title="Tirar" style="position:absolute;top:0;right:0;background:#000c;color:#fff;width:20px;height:100%;text-align:center;text-decoration:none">×</a>')
					.on('click', function (e) { e.preventDefault(); vid = vid.filter(function (x) { return x !== i; }); $('#bvgt-vids').val(vid.join(',')); renderV(); render(); }).appendTo(d);
				g.append(d);
			});
		}
		$('#bvgt-pickv').on('click', function (e) {
			e.preventDefault();
			var f = wp.media({ title: 'Escolher vídeos para a grelha', multiple: 'add', library: { type: 'video' }, button: { text: 'Usar estes' } });
			f.on('select', function () {
				f.state().get('selection').each(function (a) { V[a.id] = a.attributes.filename || a.attributes.title; if (vid.indexOf(a.id) < 0) vid.push(a.id); });
				$('#bvgt-vids').val(vid.join(',')); renderV(); render();
			});
			f.open();
		});
		var man = $('#bvgt-imgs').val() ? $('#bvgt-imgs').val().split(',').map(Number) : [];
		var exc = $('#bvgt-excl').val() ? $('#bvgt-excl').val().split(',').map(Number) : [];
		function eff() {
			var a = $('#bvgt-auto').is(':checked') ? P.concat(man) : man.slice(), s = {}, o = [];
			a.forEach(function (i) { if (!s[i] && exc.indexOf(i) < 0) { s[i] = 1; o.push(i); } });
			return o;
		}
		function render() {
			var list = eff(), g = $('#bvgt-grid').empty();
			list.forEach(function (i) {
				var d = $('<div style="position:relative;width:84px;height:84px;background:#eee"></div>');
				d.append('<img src="' + (T[i] || '') + '" style="width:84px;height:84px;object-fit:cover;display:block">');
				$('<a href="#" title="Tirar" style="position:absolute;top:0;right:0;background:#000c;color:#fff;width:20px;height:20px;line-height:19px;text-align:center;text-decoration:none">×</a>')
					.on('click', function (e) { e.preventDefault(); man = man.filter(function (x) { return x !== i; }); if (exc.indexOf(i) < 0) exc.push(i); sync(); }).appendTo(d);
				g.append(d);
			});
			$('#bvgt-count').text((list.length + vid.length) + ' miniatura(s) a criar (' + vid.length + ' vídeo(s))');
		}
		function sync() { $('#bvgt-imgs').val(man.join(',')); $('#bvgt-excl').val(exc.join(',')); render(); }
		$('#bvgt-auto').on('change', sync);
		$('#bvgt-clear').on('click', function () { man = []; exc = []; vid = []; $('#bvgt-vids').val(''); renderV(); $('#bvgt-auto').prop('checked', false); sync(); });
		$('#bvgt-pick').on('click', function (e) {
			e.preventDefault();
			var f = wp.media({ title: 'Escolher imagens para a grelha', multiple: 'add', library: { type: 'image' }, button: { text: 'Usar estas' } });
			f.on('select', function () {
				f.state().get('selection').each(function (a) {
					var i = a.id; T[i] = (a.attributes.sizes && a.attributes.sizes.thumbnail ? a.attributes.sizes.thumbnail.url : a.attributes.url);
					exc = exc.filter(function (x) { return x !== i; });
					if (man.indexOf(i) < 0) man.push(i);
				});
				sync();
			});
			f.open();
		});
		renderV(); sync();
	});
	</script>
	<?php
}

/* ---------- robot helpers (Editor+; used for tests, never public) ---------- */

add_action('rest_api_init', function () {
	$perm = fn() => current_user_can('edit_others_posts');
	register_rest_route('bv/v1', '/twin-info', ['methods' => 'GET', 'permission_callback' => $perm, 'callback' => function ($r) {
		$id = (int) $r['id'];
		$p = get_post($id);
		if (!$p) return new WP_Error('nf', 'not found', ['status' => 404]);
		$meta = [];
		foreach (get_post_meta($id) as $k => $v) {
			if (in_array($k, ['_elementor_data', '_edit_lock', '_elementor_css'], true)) continue;
			$meta[$k] = array_map(fn($x) => mb_substr((string) $x, 0, 200), $v);
		}
		return ['id' => $id, 'type' => $p->post_type, 'status' => $p->post_status, 'title' => $p->post_title, 'slug' => $p->post_name,
			'link' => get_permalink($id), 'meta' => $meta, 'terms' => wp_get_object_terms($id, BVGT_TAX, ['fields' => 'slugs']),
			'page_images' => count(bvgt_page_images($id)), 'twins' => count(bvgt_twins($id))];
	}]);
	register_rest_route('bv/v1', '/twins-list', ['methods' => 'GET', 'permission_callback' => $perm, 'callback' => function () {
		$out = [];
		foreach (get_posts(['post_type' => BVGT_PT, 'post_status' => 'any', 'numberposts' => -1, 'suppress_filters' => true]) as $p) {
			$out[] = ['id' => $p->ID, 'status' => $p->post_status, 'title' => $p->post_title, 'slug' => $p->post_name,
				'links_to' => get_post_meta($p->ID, '_links_to', true), 'thumb' => (int) get_post_meta($p->ID, '_thumbnail_id', true),
				'gen' => (int) get_post_meta($p->ID, '_bv_twin_of', true), 'vid' => (string) get_post_meta($p->ID, 'pfv_featured_video_uploading', true), 'elementor' => (bool) get_post_meta($p->ID, '_elementor_data', true)];
		}
		return $out;
	}]);
	register_rest_route('bv/v1', '/twin-render', ['methods' => 'GET', 'permission_callback' => $perm, 'callback' => function ($r) {
		return ['html' => get_the_post_thumbnail((int) $r['id'], 'full')];
	}]);
	register_rest_route('bv/v1', '/twins-set', ['methods' => 'POST', 'permission_callback' => $perm, 'callback' => function ($r) {
		$id = (int) $r['id'];
		$p = get_post($id);
		if (!$p || $p->post_type !== BVGT_PT || bvgt_is_twin($id)) return new WP_Error('bad', 'not a project page', ['status' => 400]);
		if ($r->get_param('auto') !== null) update_post_meta($id, '_bv_twin_auto', $r['auto'] ? '1' : '0');
		if ($r->get_param('imgs') !== null) update_post_meta($id, '_bv_twin_imgs', implode(',', bvgt_ids(implode(',', (array) $r['imgs']))));
		if ($r->get_param('vids') !== null) update_post_meta($id, '_bv_twin_vids', implode(',', bvgt_ids(implode(',', (array) $r['vids']))));
		if ($r->get_param('excl') !== null) update_post_meta($id, '_bv_twin_excl', implode(',', bvgt_ids(implode(',', (array) $r['excl']))));
		if ($r->get_param('draft') !== null) update_post_meta($id, '_bv_twin_draft', $r['draft'] ? '1' : '0');
		if ($r->get_param('dry')) return ['would_make' => count(bvgt_effective($id)), 'have' => count(bvgt_twins($id))];
		return bvgt_sync($id);
	}]);
});
