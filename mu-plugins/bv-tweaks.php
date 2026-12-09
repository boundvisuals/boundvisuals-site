<?php
/**
 * Plugin Name: Bound Visuals Tweaks
 * Description: Small invisible fixes. (1) Google reCAPTCHA (Contact Form 7) loads only on pages that have a form. (2) Images keep original resolution/quality; they load lazily (when about to appear) so pages with 100+ MB of originals do not choke. (3) On phones the header slides back in when you scroll up. Delete this file to undo.
 * Version: 1.2.0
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


/* (2) Images keep ORIGINAL resolution and quality (Vítor Hugo 09/12). Only loading order changes:
   every content image gets loading="lazy" + decoding="async" (except the first 2 of the page), so the
   browser downloads each image when it is about to appear instead of all 100+ MB at once. */
function bvtw_lazy_images(string $html): string {
	$n = 0;
	return preg_replace_callback('~<img\b[^>]*>~i', function ($m) use (&$n) {
		$tag = $m[0];
		if (stripos($tag, 'wp-content/uploads') === false && stripos($tag, 'wp.com/') === false) return $tag;
		if (++$n <= 2) return $tag;
		$tag = preg_replace('~\sloading=("|\')[^"\']*\1~i', '', $tag);
		if (stripos($tag, 'decoding=') === false) $tag = str_replace('<img', '<img decoding="async"', $tag);
		return str_replace('<img', '<img loading="lazy"', $tag);
	}, $html);
}
add_action('template_redirect', function () {
	if (is_admin() || wp_doing_ajax() || is_feed() || (defined('REST_REQUEST') && REST_REQUEST)) return;
	if (isset($_GET['elementor-preview']) || isset($_GET['trp-edit-translation'])) return;
	ob_start('bvtw_lazy_images');
}, 1);

/* (3) Phones: header comes back (fixed) when scrolling up, hides when scrolling down. CSS lives in Appearance > Custom CSS ("MENU NO TELEMÓVEL"). */
add_action('wp_footer', function () {
	?>
<script>(function(){var mq=matchMedia('(max-width:1000px)'),h=document.querySelector('header.page_header');if(!h)return;var sp=document.createElement('div');h.parentNode.insertBefore(sp,h);var y0=scrollY;addEventListener('scroll',function(){if(!mq.matches){h.classList.remove('bv-up');sp.style.height='0';return}var y=scrollY,up=y<y0;if(y<120){h.classList.remove('bv-up');sp.style.height='0'}else if(up&&!h.classList.contains('bv-up')){sp.style.height=h.offsetHeight+'px';h.classList.add('bv-up')}else if(!up&&y-y0>4&&h.classList.contains('bv-up')&&!document.querySelector('.mobile_menu.opened, nav.mobile_menu[style*="block"]')){h.classList.remove('bv-up');sp.style.height='0'}y0=y},{passive:true})})();</script>
	<?php
}, 99);
