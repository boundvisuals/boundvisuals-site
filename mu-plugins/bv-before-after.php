<?php
/* Plugin Name: BV before / after
   Sliding comparison (3ds Max viewport → final image) at the end of a project page, right before the "Name / Images / Date" text.
   To add a project: put the viewports in site-root/bv-before/<folder>/ and one entry below (slug => pairs). To remove: delete the entry. */
if (!defined('ABSPATH')) exit;

function bvba_data() {
	$u = '/wp-content/uploads/';
	return [
		'corimresidence' => [
			// [viewport, final, width, height (, crop top px, crop height px: when the viewport covers only part of the final)]
			[$u . 'bv-before/corim/12.webp', $u . '2026/12/12_0001_edit-copy_0001.webp', 2400, 1348],
			[$u . 'bv-before/corim/11.webp', $u . '2026/12/11_0001_edit-copy_0001.webp', 2400, 1348],
			[$u . 'bv-before/corim/9.webp', $u . '2026/12/9_0001_edit-copy_0001.webp', 2400, 1349],
			[$u . 'bv-before/corim/14-1.webp', $u . '2026/12/14.1_0001_edit-copy_0001.webp', 2000, 2501, 540, 1675],
		],
	];
}

function bvba_html($pairs) {
	$pt = strpos($_SERVER['REQUEST_URI'] ?? '', '/pt/') === 0;
	$h = $pt ? 'Do viewport do 3ds Max à imagem final' : 'From the 3ds Max viewport to the final image';
	$s = $pt ? 'A mesma câmara. Arrasta a linha.' : 'Same camera. Drag the line.';
	$a = $pt ? 'Viewport do 3ds Max' : '3ds Max viewport';
	$b = $pt ? 'Imagem final' : 'Final image';
	$o = '<div class="bvba" data-no-translation><p class="bvba-h">' . esc_html($h) . '</p><p class="bvba-s">' . esc_html($s) . '</p>';
	foreach ($pairs as $p) {
		$cut = isset($p[5]); $H = $cut ? $p[5] : $p[3];
		$is = $cut ? ' style="top:' . round(-100 * $p[4] / $H, 3) . '%!important;height:' . round(100 * $p[3] / $H, 3) . '%!important"' : '';
		$o .= '<div class="bvba-c' . ($p[3] > $p[2] ? ' bvba-v' : '') . '" style="aspect-ratio:' . $p[2] . '/' . $H . ($cut ? ';--m:0%;--s:1' : '') . '">'
			. '<img' . $is . ' src="' . esc_url($p[1]) . '" alt="' . esc_attr($b) . '" decoding="async" draggable="false">'
			. '<img class="bvba-b"' . $is . ' src="' . esc_url($p[0]) . '" alt="' . esc_attr($a) . '" decoding="async" draggable="false">'
			. '<i class="bvba-l"></i><span class="bvba-t bvba-ta">' . esc_html($a) . '</span><span class="bvba-t bvba-tb">' . esc_html($b) . '</span>'
			. '<input type="range" min="0" max="100" step="0.1" value="50" aria-label="' . esc_attr($a . ' / ' . $b) . '"></div>';
	}
	return $o . '</div>';
}

add_filter('the_content', function ($c) {
	if (is_admin() || !is_singular('portfolio_page')) return $c;
	$d = bvba_data()[get_post_field('post_name', get_queried_object_id())] ?? null;
	if (!$d || strpos($c, 'class="bvba"') !== false) return $c;
	$w = strrpos($c, 'elementor-widget-text-editor');
	if ($w === false) return $c;
	$at = strrpos(substr($c, 0, $w), '<div');
	return $at === false ? $c : substr($c, 0, $at) . bvba_html($d) . substr($c, $at);
}, 9999);

add_action('wp_footer', function () {
	if (!is_singular('portfolio_page') || !isset(bvba_data()[get_post_field('post_name', get_queried_object_id())])) return;
	?>
<style>
.bvba{width:100%;padding:70px 10px 30px;box-sizing:border-box;text-align:center;font-family:"Visby CF",sans-serif}
.bvba p.bvba-h{font-size:26px!important;line-height:1.25!important;font-weight:600!important;margin:0 0 6px;color:#e5e5e3}
.bvba p.bvba-s{font-size:15px!important;line-height:1.5;margin:0 0 28px;color:#c5c1b7}
html.bv-light .bvba p.bvba-h,body.bv-light .bvba p.bvba-h{color:#0b0c0c}
html.bv-light .bvba p.bvba-s,body.bv-light .bvba p.bvba-s{color:#55524b}
.bvba-c{--p:50%;--m:1.5%;--s:1.03;position:relative;width:100%;margin:0 auto 20px;overflow:hidden;user-select:none;-webkit-user-select:none}
.bvba-c.bvba-v{max-width:680px}
.bvba-c img{position:absolute!important;top:calc(var(--m)*-1);left:calc(var(--m)*-1);width:calc(100%*var(--s))!important;height:calc(100%*var(--s))!important;max-width:none!important;object-fit:cover;display:block;pointer-events:none}
.bvba-c .bvba-b{clip-path:inset(0 calc(100% - (var(--p) + var(--m)) / var(--s)) 0 0)}
.bvba-l{position:absolute;top:0;bottom:0;left:var(--p);width:2px;margin-left:-1px;background:#fff;pointer-events:none}
.bvba-l:after{content:"";position:absolute;top:50%;left:50%;width:44px;height:44px;margin:-22px 0 0 -22px;border-radius:50%;background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 44 44' fill='none' stroke='%230b0c0c' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'%3E%3Cpath d='M17 16l-6 6 6 6M27 16l6 6-6 6'/%3E%3C/svg%3E") center/44px;box-shadow:0 2px 14px rgba(0,0,0,.35)}
.bvba-t{position:absolute;bottom:14px;padding:6px 13px;border-radius:99px;background:rgba(11,12,12,.78);color:#fff!important;-webkit-text-fill-color:#fff;font-size:13px;line-height:1.3;pointer-events:none;transition:opacity .2s}
.bvba-ta{left:14px}.bvba-tb{right:14px}
.bvba-c input{position:absolute;inset:0;width:100%;height:100%;margin:0;padding:0;opacity:0;cursor:ew-resize;touch-action:pan-y;-webkit-appearance:none;appearance:none}
.bvba-c input::-webkit-slider-thumb{-webkit-appearance:none;width:44px;height:4000px}
.bvba-c:focus-within .bvba-l:after{outline:2px solid #0b0c0c;outline-offset:2px}
@media(max-width:767px){.bvba{padding:44px 0 20px}.bvba p.bvba-h{font-size:20px!important}.bvba-t{font-size:11px;padding:4px 10px;bottom:8px}.bvba-ta{left:8px}.bvba-tb{right:8px}.bvba-l:after{transform:scale(.8)}}
</style>
<script>document.querySelectorAll('.bvba-c').forEach(function(c){var i=c.querySelector('input'),a=c.querySelector('.bvba-ta'),b=c.querySelector('.bvba-tb');function f(){c.style.setProperty('--p',i.value+'%');a.style.opacity=i.value<18?0:1;b.style.opacity=i.value>82?0:1}
i.addEventListener('input',f);c.addEventListener('pointerdown',function(e){var r=c.getBoundingClientRect();i.value=(e.clientX-r.left)/r.width*100;f()});f()});</script>
	<?php
}, 97);
