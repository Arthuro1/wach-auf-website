<?php
/**
 * Wach Auf (neues Design), Child-Theme von Flatsome.
 *
 * Die Startseite front-page.php erzeugt tools/build_wordpress.py aus wach-auf-redesign/index.html: Texte dort ändern,
 * nicht in front-page.php. Alle anderen Seiten zeigen vorerst weiter das bisherige Flatsome-Design.
 */

defined( 'ABSPATH' ) || exit;

/**
 * Beim ersten Aktivieren die Customizer-Einstellungen des bisherigen Flatsome-Themes übernehmen (Logo, Kopf, Fuß,
 * Farben, Menü-Positionen). WordPress speichert sie je Theme-Ordner; ohne Übernahme sähen alle anderen Seiten aus wie
 * ein frisch installiertes Flatsome.
 */
add_action(
	'after_switch_theme',
	function ( $old_name, $old_theme = null ) {
		if ( get_option( 'wach_auf_theme_mods_copied' ) || ! $old_theme instanceof WP_Theme || 'flatsome' !== $old_theme->get_template() ) {
			return;
		}
		$mods = get_option( 'theme_mods_' . $old_theme->get_stylesheet() );
		if ( is_array( $mods ) ) {
			update_option( 'theme_mods_' . get_stylesheet(), $mods );
		}
		update_option( 'wach_auf_theme_mods_copied', 1, false );
	},
	10,
	2
);

add_action(
	'wp_enqueue_scripts',
	function () {
		if ( ! is_front_page() ) {
			return;
		}
		$version = function ( $file ) {
			return (string) filemtime( get_theme_file_path( "assets/$file" ) );
		};
		wp_enqueue_style( 'wach-auf', get_theme_file_uri( 'assets/styles.css' ), array(), $version( 'styles.css' ) );
		wp_enqueue_style( 'wach-auf-wp', get_theme_file_uri( 'assets/wordpress.css' ), array( 'wach-auf' ), $version( 'wordpress.css' ) );
		wp_enqueue_script( 'wach-auf', get_theme_file_uri( 'assets/script.js' ), array(), $version( 'script.js' ), true );
	}
);

/**
 * Auf der Startseite weglassen, was Flatsome selbst in wp_head/wp_footer schreibt und nur mit flatsome.css/flatsome.js
 * funktioniert: Handy-Menü, Cookie-Hinweis (falls eingeschaltet), Blöcke über ?block=, zweites viewport-Meta.
 */
add_action(
	'wp',
	function () {
		if ( ! is_front_page() ) {
			return;
		}
		remove_action( 'wp_footer', 'flatsome_mobile_menu', 7 );
		remove_action( 'wp_footer', 'flatsome_cookie_notice_template' );
		remove_action( 'wp_footer', 'ux_block_frontend' );
		remove_action( 'wp_head', 'flatsome_viewport_meta', 1 );
	}
);

/**
 * Auf der Startseite nur laden, was sie braucht: eigene Dateien, Contact Form 7, die Admin-Leiste und im Customizer
 * dessen Vorschau. Flatsome und die Veranstaltungs-Plugins brächten sonst eigene Layouts (Bootstrap, .container mit
 * fester Breite) und Google Fonts mit. Läuft als Letztes (Flatsome meldet Google Fonts erst bei Priorität 9999 an)
 * und noch einmal direkt vor der Ausgabe im Fuß.
 */
function wach_auf_front_page_assets_only() {
	if ( ! is_front_page() ) {
		return;
	}
	$keep = array( 'wach-auf', 'wach-auf-wp', 'contact-form-7', 'admin-bar' );
	foreach ( array( wp_styles(), wp_scripts() ) as $assets ) {
		foreach ( $assets->queue as $handle ) {
			if ( ! in_array( $handle, $keep, true ) && 0 !== strpos( $handle, 'customize-' ) ) {
				$assets->dequeue( $handle );
			}
		}
	}
}
add_action( 'wp_enqueue_scripts', 'wach_auf_front_page_assets_only', PHP_INT_MAX );
add_action( 'wp_print_footer_scripts', 'wach_auf_front_page_assets_only', 9 );

/**
 * wp_head() für front-page.php. Flatsome, Kirki und „Zusätzliches CSS“ (vom alten Child-Theme übernommen) schreiben
 * Farben, Breiten und Schriften als Inline-Styles direkt in den Kopf, nicht als Datei, die man abmelden könnte; auf der
 * neuen Startseite würden sie das Layout überschreiben.
 */
function wach_auf_head() {
	ob_start();
	wp_head();
	echo preg_replace( '#<style id="(?:custom-css|wp-custom-css|kirki-inline-styles)"[^>]*>.*?</style>\s*#s', '', ob_get_clean() );
}

/**
 * Formular aus Contact Form 7, gefunden über seinen Titel (Vorlagen in wordpress/cf7/). Fehlt es, die E-Mail-Adresse.
 */
function wach_auf_form( $title ) {
	$form = function_exists( 'wpcf7_get_contact_form_by_title' ) ? wpcf7_get_contact_form_by_title( $title ) : null;
	if ( $form ) {
		// Die Vorlagen sind fertiges HTML; Contact Form 7 würde Label, Feld und Knopf sonst in <p> packen (wpcf7_autop).
		$no_autop = static function () {
			return false;
		};
		add_filter( 'wpcf7_autop_or_not', $no_autop );
		echo do_shortcode( sprintf( '[contact-form-7 id="%d"]', $form->id() ) );
		remove_filter( 'wpcf7_autop_or_not', $no_autop );
		return;
	}
	echo '<p>E-Mail: <a href="mailto:info@wach-auf.com">info@wach-auf.com</a></p>';
}

/**
 * Der nächste Termin aus The Events Calendar als Karte, auch wenn er gerade läuft (ends_after). Steht keiner an, nur der
 * Hinweis (Vorgabe aus UEBERGABE.md).
 */
function wach_auf_next_event() {
	$events = function_exists( 'tribe_get_events' ) ? tribe_get_events( array( 'posts_per_page' => 1, 'ends_after' => 'now' ) ) : array();
	if ( ! $events ) {
		echo '<div class="empty"><p class="empty__title">Der nächste Termin steht noch nicht fest.</p></div>';
		return;
	}
	$event = $events[0];
	$link  = get_permalink( $event );
	$place = implode( ', ', array_filter( array( tribe_get_venue( $event->ID ), tribe_get_city( $event->ID ) ) ) );
	?>
	<article class="event-card">
		<p class="event-card__when"><span>Als Nächstes: <?php echo esc_html( wach_auf_date_range( $event ) ); ?></span></p>
		<h3><?php echo esc_html( get_the_title( $event ) ); ?></h3>
		<?php if ( has_excerpt( $event ) ) : ?>
			<p class="event-card__theme"><?php echo esc_html( get_the_excerpt( $event ) ); ?></p>
		<?php endif; ?>
		<?php if ( $place ) : ?>
			<p class="event-card__place"><?php echo esc_html( $place ); ?></p>
		<?php endif; ?>
		<div class="event-card__actions">
			<?php if ( function_exists( 'tribe_events_has_tickets' ) && tribe_events_has_tickets( $event ) ) : ?>
				<a class="btn btn--dawn btn--small" href="<?php echo esc_url( $link . '#tribe-tickets__tickets-form' ); ?>">Zu den Tickets</a>
			<?php endif; ?>
			<a href="<?php echo esc_url( $link ); ?>">Programm und Infos</a>
		</div>
	</article>
	<?php
}

/** Zeitraum auf Deutsch: „8. Juli 2027“, „8.–11. Juli 2027“, „28. Juni – 2. Juli 2027“. */
function wach_auf_date_range( $event ) {
	$start = function ( $format ) use ( $event ) {
		return tribe_get_start_date( $event, false, $format );
	};
	$end   = function ( $format ) use ( $event ) {
		return tribe_get_end_date( $event, false, $format );
	};
	if ( $start( 'Y-m-d' ) === $end( 'Y-m-d' ) ) {
		return $start( 'j. F Y' );
	}
	if ( $start( 'Y-m' ) === $end( 'Y-m' ) ) {
		return $start( 'j.' ) . '–' . $end( 'j. F Y' );
	}
	if ( $start( 'Y' ) === $end( 'Y' ) ) {
		return $start( 'j. F' ) . ' – ' . $end( 'j. F Y' );
	}
	return $start( 'j. F Y' ) . ' – ' . $end( 'j. F Y' );
}
