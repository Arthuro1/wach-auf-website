# Review copy (staging) of the redesign

A password-protected copy of `wach-auf-redesign/` that reviewers (board, translators, lawyer) can open
on their phone or computer. The draft itself is never changed. `tools/build_staging.py` builds the
copy in `staging/public/` and adds only what a review needs:

| Added for staging | Why |
|---|---|
| `pruefen.html` – review checklist (German, with FR/EN notes for proofreaders) | Each reviewer ticks "Passt" / "Problem / Frage", adds notes and copies one summary to send back. It shows only the most important open questions. Points come from the open points (step 3) in `UEBERGABE.md` and are edited in `tools/staging_checklist.py`. |
| "Vorschau · Prüfliste" badge, bottom left on every page | Nobody mistakes the copy for the live site, and it leads back to the checklist. |
| `noindex` on every page, `robots.txt`, `X-Robots-Tag` header | Search engines stay out. |
| PayPal button points to `#mitmachen` | In the draft it goes to the live membership page with real forms. |
| The two czh.de links point to `#gemeinden` | czh.de showed hacked posts in autumn 2026; a checklist point asks one person to check it. |
| `method="post"` on the preview forms | Typed test data never ends up in a URL, even without JavaScript. |
| Left out: `UEBERGABE.md`, the ZIP, `vorschau/`, hidden and system files | Internal notes and outdated screenshots. |

The build runs in `staging/public.tmp` first and checks the result. Only a build that passes every
check replaces `staging/public/`. **If the build prints an error, do not upload or deploy.**

The copy must stay **access-protected**. It contains photos whose publication permission is still
pending and an unfinished legal notice. Keep the reviewer list small.

Run all commands in a terminal opened in the repository folder (`wach-auf-website`).

## 1. Choose where it runs

Both options are free. Both were checked against the providers' official docs in November 2026.

| | **A. All-Inkl subdomain** (recommended) | **B. Cloudflare** (if nobody has the KAS login) |
|---|---|---|
| Needs | Someone with the association's All-Inkl KAS login (about 20 minutes) | A free Cloudflare account. Zero Trust asks for payment details but charges nothing on the Free plan (50 users) |
| Reviewers log in with | A username and password each (browser login prompt) | Their e-mail address and a one-time code sent by e-mail |
| Data | Same German host and processing agreement as the live site | US provider (DPA and EU-US Data Privacy Framework) |
| Address | e.g. `https://vorschau.wach-auf.com` | `https://wach-auf-vorschau.<account>.workers.dev` |

Not suitable: **Netlify** (password protection is Pro only, $20/month), **Vercel Hobby** (no password
protection, only one external viewer, "personal or non-commercial" terms, no data processing agreement on
Hobby), **GitHub Pages** (always public on free plans).

## 2A. All-Inkl

1. In KAS, create a subdomain (e.g. `vorschau`) with its **own folder** (e.g. `/vorschau/`), outside the
   WordPress folder, so the live site is not touched.
2. Turn on HTTPS **before** any password exists:
   - KAS > (Sub)Domain > edit > SSL protection > Let's Encrypt. Wait about 10 minutes. The KAS plan
     must include SSL.
   - In the same SSL settings, set **"SSL erzwingen"** (force HTTPS) to *Ja*, and activate HSTS (All-Inkl
     tutorial "Aktivierung von HSTS"). A server-level switch like this redirects `http://` before the
     browser asks for a password; a redirect in `.htaccess` would come too late. All-Inkl's tutorials
     do not name the switch, so step 4 checks it: line `2.` must show a redirect to `https://`. If it
     shows 401, or the switch does not exist, ask All-Inkl support how to force HTTPS for the subdomain.
     Until then, only ever send `https://` links.
3. KAS > Tools > Verzeichnisschutz > "Verzeichnisschutz anlegen" for `/vorschau/`. Add one user and
   password per reviewer, one per line. It becomes active within 5–15 minutes.
4. Check the lock while the folder is still empty. Every line `1.` must be `PASS` (HTTP 401 with a login),
   and line `2.` must show a redirect to `https://`. A 403 or 404 means the protection is **not** active
   yet: wait and run it again.
   ```bash
   python -I tools/check_staging.py https://vorschau.wach-auf.com
   ```
5. Build the copy:
   ```bash
   python -I tools/build_staging.py wach-auf-redesign staging/public --host all-inkl
   ```
6. Connect with **WinSCP** ("FTP" with "TLS/SSL explicit encryption"; access data in KAS) and turn on
   hidden files (Options > Preferences > Panels > "Show hidden files").
   1. In `/vorschau/` you should see the `.htaccess` that the Verzeichnisschutz wrote. If there is none,
      stop here and do not create one yourself.
   2. Open it, add the lines from `staging/all-inkl/htaccess-ergaenzung.txt` **below** its existing
      lines, and save. **Never replace it**, or the password protection is gone.
   3. Run the check from step 4 again. Continue only if every line `1.` is still `PASS`.
   4. Upload the **contents** of `staging/public/` into `/vorschau/`.
7. Check everything with one reviewer login. The script asks for the password, so it does not end up
   in the shell history:
   ```bash
   python -I tools/check_staging.py https://vorschau.wach-auf.com --user anna
   ```
   It checks the lock, the http→https redirect, all 24 pages plus the checklist, noindex, that internal
   files are absent, and that the videos answer Range requests (needed on iPhones).

## 2B. Cloudflare (Workers + Access)

The order matters: a `workers.dev` address is public the moment it exists. So deploy a placeholder
first, switch on Access, and only then upload the real copy. Use `npx.cmd`: plain `npx` is blocked by
Windows PowerShell's default script policy.

1. Deploy the placeholder ("Die Vorschau wird gerade eingerichtet"):
   ```bash
   python -I tools/build_staging.py wach-auf-redesign staging/public --host cloudflare --placeholder
   ```
   ```bash
   npx.cmd wrangler login
   ```
   ```bash
   npx.cmd wrangler deploy --config staging/wrangler.jsonc
   ```
   Wrangler prints the address `https://wach-auf-vorschau.<account>.workers.dev`.
2. In the Cloudflare dashboard (labels as of November 2026; some pages still say "Access" where the
   menu now says "Access controls"):
   1. Zero Trust: choose a team name and the **Free** plan.
   2. Integrations > Identity providers > "Add new identity provider" > **One-time PIN** (Save if shown).
      Since May 2026 new Zero Trust accounts only get the "Cloudflare" login, restricted to members of
      the Cloudflare account. Without this step the login page shows only "Sign in with: Cloudflare"
      and reviewers cannot get in.
   3. Access controls > Policies > "Add a policy": name `Reviewers wach-auf-vorschau`, Action *Allow*,
      Include > **Emails** > each reviewer's address **and your own**. Never use *Everyone*,
      *Emails ending in* or *Login Methods: One-time PIN* here: each of them lets strangers in. Save.
      Do not use the "Email domain" choice in the Worker's Access tab for single people either: it
      expects a domain and lets in everyone at it. A full address typed there (shown as
      `@name@example.com`) matches nobody, so Cloudflare silently sends no login code.
   4. Workers & Pages > `wach-auf-vorschau` > **Access** tab > "Protect this Worker behind Access" >
      **All traffic** > authentication policy: the existing `Reviewers wach-auf-vorschau` > Apply.
   5. Access controls > Applications > the application for this Worker > Edit:
      - **Policies:** `Reviewers wach-auf-vorschau` must be there. Remove every other *Allow* policy
        (e.g. "Cloudflare account"). Do not edit a shared "Cloudflare Workers Preview URLs" policy.
      - **Login methods:** "Accept all available identity providers" on, or **One-time PIN** ticked.
        Leave "Apply instant authentication" off. Save.
   6. Wait about a minute, then open `https://wach-auf-vorschau.<account>.workers.dev/` in a private
      window. The login page must ask for an e-mail address ("Send login code"). Always start from the
      Worker address: the `….cloudflareaccess.com/cdn-cgi/access/login/…` link it redirects to goes stale
      after about 5 minutes, and an old one can show "Unable to find your Access application!".
3. Check that it is locked. Every line `1.` should report a redirect to `….cloudflareaccess.com`:
   ```bash
   python -I tools/check_staging.py https://wach-auf-vorschau.<account>.workers.dev
   ```
4. Build and deploy the real copy:
   ```bash
   python -I tools/build_staging.py wach-auf-redesign staging/public --host cloudflare
   ```
   ```bash
   npx.cmd wrangler deploy --config staging/wrangler.jsonc
   ```
5. Open the address in a private window. You should see the Cloudflare login, get a code by e-mail,
   then see the site. Check on an iPhone that the hero video plays. `worker.js` turns video requests
   into the 206 range responses Safari needs, because Workers static assets do not do that by themselves.

   For the full page check on Cloudflare you need an Access *service token* and a "Service Auth"
   policy. Put each header line in an environment variable (e.g. `CF_ID` = `CF-Access-Client-Id: …`,
   `CF_SECRET` = `CF-Access-Client-Secret: …`) and run
   `python -I tools/check_staging.py <address> --header-env CF_ID --header-env CF_SECRET`.
   Revoke the token after the review.

## 3. Invite reviewers

Send each reviewer the address and (All-Inkl) their own login, for example:

> Hallo …, hier ist die Vorschau der neuen Website: **https://…/pruefen.html**
> (Zugang: Benutzer … / Passwort kommt separat · bzw.: deine E-Mail-Adresse eingeben, du bekommst einen Code).
> Bitte die Fragen auf der Prüfliste beantworten. Unten auf der Seite
> „Rückmeldung kopieren“ und mir schicken. Bitte den Link nicht weitergeben – einige Fotos sind noch nicht freigegeben.

Send passwords on a different channel from the link. Never send a `….cloudflareaccess.com` login link;
it stops working after a few minutes.

**Cloudflare reviewers later:** to add someone, put their address into the `Reviewers wach-auf-vorschau`
policy (Access controls > Policies) and save. It works after about a minute, with no rebuild or deploy.
To remove someone, delete their address there, then revoke them under Team & Resources > Users. A login
lasts 24 hours, so without the revoke they keep access until it runs out. The code e-mail comes from
`noreply@notify.cloudflare.com` and is valid for 10 minutes. A reviewer whose address is not on the list
gets no e-mail, although the page says one was sent.

## 4. After changes

Rebuild, then deploy or upload again:

- **Cloudflare:** step 2B.4. Files that are gone from the build disappear from the site.
- **All-Inkl:** a plain FTP upload never deletes anything, so a photo you removed from the draft would
  stay online. Use WinSCP **Commands > Synchronize** with local `staging/public` and remote `/vorschau/`,
  direction **Remote**, **"Delete files"** on, and the file mask `| .htaccess; .htpasswd` so the
  protection files are never touched. Then run the check from step 2A.7. After any change to the
  Verzeichnisschutz users, also run the lock check from step 2A.4.

The checklist header shows the git version and date, so reviewers can tell which version they are
looking at. It says "+ lokale Änderungen" when the draft, the checklist or the build script has
uncommitted edits. Ticks are kept in each reviewer's browser. A reworded checklist point starts
unticked again.

When a reviewer sends their summary back, record it in `tools/staging_checklist.py` (see the notes at the
top of that file): `answers` shows who answered and when, and `settled` takes the point off the checklist
page. A settled point stays in `staging_checklist.py` as the record of who settled it. The fourth field of
each point says whether it is on the page: `True` only for the most important open questions, `False` for
points that stay open but should not take the reviewers' time. `source` and `links` add background or
sources to a point. None of these change a point's ID, so ticks in reviewers' browsers stay. Update the
matching notes in `UEBERGABE.md` too.

## 5. When the review is done

Take the copy down so unapproved photos do not stay online:

- **All-Inkl:** delete the subdomain, its folder and the Verzeichnisschutz users.
- **Cloudflare:** run `npx.cmd wrangler delete --config staging/wrangler.jsonc`, then remove the Access
  application (and any service token) in Zero Trust.

## Files

| File | Purpose |
|---|---|
| `tools/build_staging.py` | Builds `staging/public/` (refuses to delete a folder it did not create) |
| `tools/staging_checklist.py` | The checklist points (German), grouped by reviewer role |
| `tools/check_staging.py` | Checks a deployed copy from outside (or a local build with `--local`) |
| `staging/wrangler.jsonc`, `staging/worker.js`, `staging/_headers` | Cloudflare config, video range handling, headers |
| `staging/all-inkl/htaccess-ergaenzung.txt` | Lines to add to the KAS `.htaccess` |

Local preview of the built copy: start the `wach-auf-staging` entry in `.claude/launch.json`
(http://127.0.0.1:8095/pruefen.html).
