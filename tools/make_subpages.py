"""Build the German subpages (membership form, legal notice, privacy policy) from the homepage shell.
Usage: python -I make_subpages.py <site_dir>"""
import re, sys, pathlib, importlib.util

HERE = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("policy", HERE / "policy2.py")
policy = importlib.util.module_from_spec(spec); spec.loader.exec_module(policy)

site = pathlib.Path(sys.argv[1])
idx = (site / "index.html").read_text(encoding="utf-8")
HEADER = idx[idx.index('<header class="site-header"'): idx.index("</header>") + len("</header>")]
FOOTER = idx[idx.index('<footer class="site-footer">'): idx.index("</footer>") + len("</footer>")]
HEAD_LINKS = idx[idx.index('  <link rel="icon"'): idx.index('  <!-- Sprachversionen')]

def shell(block, page):
    block = block.replace('href="#top"', 'href="index.html"')
    block = re.sub(r'href="#', 'href="index.html#', block)
    block = block.replace('class="btn btn--dawn btn--small" href="index.html#mitmachen"', 'class="btn btn--dawn btn--small" href="mitglied-werden.html"')
    block = (block.replace('href="index.html" hreflang="de"', f'href="{page}" hreflang="de"')
                  .replace('href="fr/index.html"', f'href="fr/{page}"')
                  .replace('href="en/index.html"', f'href="en/{page}"'))
    return block

PAGES = {
    "mitglied-werden.html": ("Mitglied werden – Wach Auf e.V.", "Werde Mitglied bei Wach Auf e.V. – der Antrag dauert nur ein paar Minuten.", "mitglied-werden", """
    <section class="page-head">
      <div class="container">
        <h1>Mitglied werden</h1>
        <p class="page-head__lead">Als Mitglied trägst du Wach Auf mit: im Gebet, mit deinen Gaben und mit deinem Beitrag. Fülle den Antrag aus, dann melden wir uns per E-Mail bei dir.</p>
      </div>
    </section>
    <section class="section section--sky">
      <div class="container form-page">
        <div class="form-page__aside">
          <h2>Was Mitglieder tun</h2>
          <ul class="join__list">
            <li><strong>Beten</strong> in einer Erweckungszelle oder dort, wo du lebst.</li>
            <li><strong>Mitmachen</strong> mit deinen Gaben bei Einsätzen und Veranstaltungen.</li>
            <li><strong>Mittragen</strong>, damit die Arbeit in allen vier Regionen weitergeht.</li>
          </ul>
          <p>Fragen zur Mitgliedschaft? Schreib uns an <a href="mailto:info@wach-auf.com">info@wach-auf.com</a>.</p>
        </div>
        <!-- Felder wie im bisherigen Contact-Form-7-Formular (gleiche name-Attribute) -->
        <form class="member-form" data-preview-form>
          <fieldset>
            <legend>Persönliche Angaben</legend>
            <div class="fields">
              <div class="field"><label for="m-firstname">Vorname *</label><input id="m-firstname" name="your-firstname" autocomplete="given-name" required></div>
              <div class="field"><label for="m-lastname">Nachname *</label><input id="m-lastname" name="your-lastname" autocomplete="family-name" required></div>
              <div class="field"><label for="m-email">E-Mail-Adresse *</label><input id="m-email" name="your-email" type="email" autocomplete="email" required></div>
              <div class="field"><label for="m-birthday">Geburtstag (Tag und Monat)</label><input id="m-birthday" name="text-547-birthday" placeholder="TT.MM." inputmode="numeric"></div>
            </div>
          </fieldset>
          <fieldset>
            <legend>Anschrift</legend>
            <div class="fields">
              <div class="field field--wide"><label for="m-street">Straße und Hausnummer *</label><input id="m-street" name="text-611-adresse" autocomplete="street-address" required></div>
              <div class="field"><label for="m-zip">PLZ</label><input id="m-zip" name="text-613-adresse-plz" autocomplete="postal-code"></div>
              <div class="field"><label for="m-city">Ort *</label><input id="m-city" name="text-612-adresse-ort" autocomplete="address-level2" required></div>
              <div class="field"><label for="m-state">Bundesland oder Region *</label><input id="m-state" name="text-236-adresse-staat" autocomplete="address-level1" required></div>
              <div class="field"><label for="m-country">Land *</label><input id="m-country" name="text-235-adresse-land" autocomplete="country-name" required></div>
            </div>
          </fieldset>
          <label class="check"><input type="checkbox" name="acceptance-381" required><span>Ich habe die <a href="datenschutz.html">Datenschutzerklärung</a> gelesen und stimme ihr zu. *</span></label>
          <label class="check"><input type="checkbox" name="acceptance-927"><span>Ich bin einverstanden, dass Wach Auf e.V. mich per E-Mail kontaktiert.</span></label>
          <div class="form-actions">
            <button class="btn btn--ink" type="submit">Antrag absenden</button>
            <p class="form-note" role="status" data-form-status></p>
          </div>
          <p class="required-hint">* Pflichtfeld</p>
        </form>
      </div>
    </section>
"""),
    "impressum.html": ("Impressum – Wach Auf e.V.", "Impressum von Wach Auf e.V.", "impressum", """
    <section class="page-head">
      <div class="container">
        <h1>Impressum</h1>
        <p class="page-head__lead">Angaben gemäß § 5 Digitale-Dienste-Gesetz (DDG)</p>
      </div>
    </section>
    <section class="section section--paper">
      <!-- ENTWURF: gelb markierte Angaben vom Vorstand ergänzen bzw. bestätigen lassen -->
      <div class="container legal">
        <p class="notice">Entwurf: Gelb markierte Angaben fehlen noch oder müssen vom Vorstand bestätigt werden.</p>
        <h2>Anbieter</h2>
        <p>Wach Auf e.V.<br><mark class="todo">Prieskamp 1<br>31275 Lehrte</mark><br>Deutschland</p>
        <h2>Vertreten durch</h2>
        <p>Den Vorstand: Cedric Poutong (1. Vorsitzender) und Leonel Ketcha (2. Vorsitzender).</p>
        <p><mark class="todo">Vertretungsberechtigung laut Satzung prüfen.</mark></p>
        <h2>Kontakt</h2>
        <p>E-Mail: <a href="mailto:info@wach-auf.com">info@wach-auf.com</a></p>
        <h2>Registereintrag</h2>
        <p>Eingetragen im Vereinsregister.<br>Registergericht: <mark class="todo">[Amtsgericht eintragen]</mark><br>Registernummer: <mark class="todo">[VR-Nummer eintragen]</mark></p>
        <h2>Verantwortlich für den Inhalt nach § 18 Abs. 2 MStV</h2>
        <p><mark class="todo">Cedric Poutong, Prieskamp 1, 31275 Lehrte</mark></p>
      </div>
    </section>
"""),
    "datenschutz.html": ("Datenschutzerklärung – Wach Auf e.V.", "Datenschutzerklärung von Wach Auf e.V.", "datenschutzerklaerung", """
    <section class="page-head">
      <div class="container">
        <h1>Datenschutzerklärung</h1>
        <p class="page-head__lead">Wie Wach Auf e.V. mit deinen Daten umgeht.</p>
      </div>
    </section>
    <section class="section section--paper">
      <!-- Neue Datenschutzerklärung (Stand November 2026). Gelb markierte Stellen vom Vorstand bestätigen lassen. -->
      <div class="container legal">
<!--POLICY-START-->
""" + policy.render("de") + """
<!--POLICY-END-->
      </div>
    </section>
"""),
}

for page, (title, desc, slug, main) in PAGES.items():
    alts = "\n".join(f'  <link rel="alternate" hreflang="{l}" href="https://wach-auf.com/{"" if l == "de" else l + "/"}{slug}/">' for l in ("de", "fr", "en"))
    html = f"""<!doctype html>
<html lang="de">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{desc}">
{HEAD_LINKS}  <!-- Sprachversionen (Adressen für die spätere WordPress-Seite) -->
{alts}
</head>
<body>
  <a class="skip-link" href="#main">Zum Inhalt springen</a>

  {shell(HEADER, page)}

  <main id="main">{main}  </main>

  {shell(FOOTER, page)}

  <script src="script.js"></script>
</body>
</html>
"""
    (site / page).write_text(html, encoding="utf-8")
    print("written", page)
