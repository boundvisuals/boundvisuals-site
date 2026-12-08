<?php
/**
 * Plugin Name: Bound Visuals Tweaks
 * Description: Small invisible fixes. Google reCAPTCHA (Contact Form 7) loads only on pages that have a form, so the rest of the site sets no Google cookies. Delete this file to undo.
 * Version: 1.0.0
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
