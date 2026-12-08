<?php
/**
 * Plugin Name: No Random Redirects
 * Plugin URI: https://deckerwebplugins.com/en/bonus/no-random-redirects/
 * Description: Turns off native random content redirects in WordPress 7.2 and later.
 * Version: 0.1.0
 * Requires at least: 7.0
 * Requires PHP: 8.3
 * Author: David Decker – DECKERWEB
 * Author URI: https://deckerwebplugins.com/
 * License: GPL v2 or later
 * License URI: https://www.gnu.org/licenses/gpl-2.0.html
 * Text Domain: no-random-redirects
 * Update URI: https://github.com/deckerweb/no-random-redirects
 * GitHub Plugin URI: https://github.com/deckerweb/no-random-redirects
 *
 * Copyright © 2026 David Decker – DECKERWEB.
 * SPDX-License-Identifier: GPL-2.0-or-later
 */

defined( 'ABSPATH' ) || exit;

// Register early in the request, with late priority within the filter.
add_filter( 'wp_enable_random_content_redirect', '__return_false', PHP_INT_MAX );
