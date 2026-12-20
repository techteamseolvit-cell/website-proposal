<?php
/**
 * Plugin Name: Elisa Home Solution Setup
 * Description: One-click site configuration: site title, tagline, favicon, front page, permalinks, Yoast names.
 * Version: 1.1.0
 * Author: SEOLVIT
 */
if (!defined('ABSPATH')) { exit; }

const ELISA_SETUP_DONE = 'elisa_setup_done';

function elisa_setup_front_page() {
    $p = get_page_by_path('roofing-contractor-brockton');
    if ($p) {
        update_option('show_on_front', 'page');
        update_option('page_on_front', $p->ID);
        return true;
    }
    return false;
}

function elisa_setup_favicon() {
    if (get_option('elisa_setup_icon_done') && get_option('site_icon')) { return; }
    require_once ABSPATH . 'wp-admin/includes/file.php';
    require_once ABSPATH . 'wp-admin/includes/media.php';
    require_once ABSPATH . 'wp-admin/includes/image.php';
    $src = plugin_dir_path(__FILE__) . 'favicon-512.png';
    if (!file_exists($src)) { return; }
    $tmp = wp_tempnam('elisa-favicon.png');
    copy($src, $tmp);
    $file = array('name' => 'elisa-home-solution-favicon.png', 'tmp_name' => $tmp);
    $id = media_handle_sideload($file, 0, 'Elisa Home Solution favicon');
    if (is_wp_error($id)) { @unlink($tmp); return; }
    update_option('site_icon', $id);
    update_option('elisa_setup_icon_done', 1);
}

function elisa_setup_publish_scheduled() {
    $pages = get_posts(array('post_type' => 'page', 'post_status' => 'future', 'numberposts' => -1));
    foreach ($pages as $pg) {
        wp_update_post(array(
            'ID' => $pg->ID,
            'post_status' => 'publish',
            'post_date' => current_time('mysql'),
            'post_date_gmt' => current_time('mysql', true),
            'edit_date' => true,
        ));
    }
}

function elisa_setup_run() {
    elisa_setup_publish_scheduled();
    update_option('blogname', 'Elisa Home Solution');
    update_option('blogdescription', 'Roofing, Siding & Gutters in Brockton, MA');
    update_option('timezone_string', 'America/New_York');
    update_option('date_format', 'F j, Y');
    update_option('blog_public', 1);
    update_option('default_comment_status', 'closed');
    update_option('default_ping_status', 'closed');
    update_option('permalink_structure', '/%postname%/');

    $titles = get_option('wpseo_titles');
    if (is_array($titles)) {
        $titles['website_name'] = 'Elisa Home Solution';
        $titles['alternate_website_name'] = 'Elisa Home Solution';
        $titles['company_name'] = 'Elisa Home Solution';
        $titles['company_or_person'] = 'company';
        update_option('wpseo_titles', $titles);
    }
    elisa_setup_favicon();
    $front = elisa_setup_front_page();
    flush_rewrite_rules();
    if ($front && get_option('site_icon')) { update_option(ELISA_SETUP_DONE, 1); }
}

register_activation_hook(__FILE__, 'elisa_setup_run');

// If the plugin was activated before the XML import (or Yoast was added later), finish the job.
add_action('admin_init', function () {
    if (!get_option(ELISA_SETUP_DONE) && current_user_can('manage_options')) { elisa_setup_run(); }
});

add_action('admin_notices', function () {
    if (!current_user_can('manage_options')) { return; }
    if (get_option(ELISA_SETUP_DONE)) { return; }
    echo '<div class="notice notice-warning"><p><strong>Elisa Setup:</strong> import the pages XML so the Home page can be set as the front page. It finishes automatically.</p></div>';
});
