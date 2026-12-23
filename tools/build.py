# Baut beide Datenschutzseiten aus einem gemeinsamen Kopf (CSS) und je einem Textteil.
import sys, pathlib
here = pathlib.Path(__file__).parent
out = here.parent

CSS = '''    /* Desk at Hand, Dezember 2026: Aufbau wie die Datenschutzseite von Heart Relay, Farben aus dem App-Icon (dunkles Grün, Mint). */
    :root {
      --accent: #4de3a8;
      --link: #8eeccb;
      --bg: #06120e;
      --text: #eef7f2;
      --secondary: #a3b8ae;
      --border: rgba(238, 247, 242, .14);
      --card: #0e2a20;
      --display: "DIN Condensed", "DINCondensed-Bold", "Bahnschrift SemiBold Condensed", "Bahnschrift Condensed", "Roboto Condensed", "Arial Narrow", sans-serif;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    html { background: var(--bg); -webkit-text-size-adjust: 100%; }
    html, body { overflow-x: clip; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", Roboto, sans-serif;
      background: linear-gradient(180deg, var(--card) 0, var(--bg) 360px) no-repeat, var(--bg);
      color: var(--text);
      line-height: 1.65;
      font-size: 16px;
      -webkit-font-smoothing: antialiased;
    }
    a { color: var(--link); text-underline-offset: 3px; }
    a:hover { color: var(--text); }
    :focus-visible { outline: 3px solid #fff; outline-offset: 3px; border-radius: 6px; }
    .container { max-width: 720px; margin: 0 auto; padding: 32px 24px 96px; }
    .lang-switch { display: flex; justify-content: flex-end; gap: 8px; margin-bottom: 48px; }
    .lang-switch a {
      font-size: 14px; font-weight: 600; color: var(--text); text-decoration: none;
      border: 1px solid rgba(238, 247, 242, .3); border-radius: 999px; padding: 6px 14px;
    }
    .lang-switch a:hover { background: rgba(238, 247, 242, .1); }
    .lang-switch a.active { background: var(--text); color: var(--bg); border-color: var(--text); }
    .app-header {
      position: relative; display: flex; align-items: center; gap: 16px;
      padding-bottom: 28px; margin-bottom: 24px;
    }
    .app-header::after {
      content: ""; position: absolute; left: -50vw; right: -50vw; bottom: 0; height: 2px;
      background: linear-gradient(90deg, transparent, rgba(77, 227, 168, .6) 30%, rgba(77, 227, 168, .6) 70%, transparent);
    }
    .app-icon img { width: 64px; height: 64px; border-radius: 15px; display: block; }
    .app-title h1 { font-family: var(--display); font-weight: 700; font-size: 44px; line-height: 1; padding-top: .08em; }
    .app-title p { color: var(--secondary); font-size: 17px; margin-top: 2px; }
    /* Icon bündig mit der Schrift: oben an der Oberkante der Grossbuchstaben des Titels, unten an der Grundlinie der Unterzeile.
       Dafür wird der Leerraum der Zeilen abgeschnitten; Browser ohne text-box behalten die Anordnung darüber. */
    @supports (text-box: trim-both cap alphabetic) {
      .app-header { --mark: 66px; }
      .app-title { height: var(--mark); display: flex; flex-direction: column; justify-content: space-between; }
      .app-title h1 { padding-top: 0; text-box: trim-both cap alphabetic; }
      .app-title p { margin: 0; text-box: trim-both cap alphabetic; }
      .app-icon img { width: var(--mark); height: var(--mark); }
    }
    .meta { font-size: 14px; color: var(--secondary); margin-bottom: 32px; line-height: 1.6; }
    h2 {
      font-family: var(--display); font-weight: 700; font-size: 30px; line-height: 1.05;
      margin: 48px 0 12px; padding-top: .08em;
    }
    h3 { font-size: 17px; font-weight: 600; margin: 28px 0 8px; }
    h3 .tag { font-weight: 400; color: var(--link); }
    p { margin-bottom: 14px; }
    ul, ol { padding-left: 22px; margin-bottom: 14px; }
    li { margin: 4px 0; }
    li::marker { color: var(--secondary); }
    code { font-family: ui-monospace, "SF Mono", Menlo, Consolas, monospace; font-size: .92em; overflow-wrap: anywhere; }
    .card { background: var(--card); border-radius: 14px; padding: 16px 20px; margin: 12px 0; }
    .card strong { display: block; margin-bottom: 2px; }
    .footer {
      margin-top: 56px; padding-top: 24px; border-top: 1px solid var(--border);
      font-size: 14px; color: var(--secondary);
    }
    .footer strong { color: var(--text); }
    .footer .copyright { margin-top: 10px; margin-bottom: 0; }
    .lead { font-size: 19px; line-height: 1.5; }
    .small { font-size: 14px; color: var(--secondary); }
    .button {
      display: inline-block; background: var(--accent); color: #04261b; font-weight: 600; font-size: 17px;
      text-decoration: none; border-radius: 999px; padding: 12px 24px; margin: 6px 0;
    }
    .button:hover { background: #7cf0c4; color: #04261b; }
    .steps li { margin: 10px 0; padding-left: 4px; }
    @media (max-width: 520px) {
      .app-title h1 { font-size: 38px; }
      h2 { font-size: 27px; }
    }'''

# Das echte App-Icon (wie im App Store), aus Phone/Assets.xcassets/AppIcon.appiconset/AppIcon.png auf 192 px verkleinert.
ICON = '      <img src="{root}icon.png" width="64" height="64" alt="">'

def page(lang, title, sub, alt_en, alt_de, switch, body):
    root = '../' if lang == 'de' else ''
    icon = ICON.format(root=root)
    return f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <meta name="robots" content="noindex">
  <title>{title}</title>
  <link rel="alternate" hreflang="en" href="{alt_en}">
  <link rel="alternate" hreflang="de" href="{alt_de}">
  <meta name="theme-color" content="#06120e">
  <link rel="icon" type="image/png" href="{root}icon.png">
  <link rel="apple-touch-icon" href="{root}icon.png">
  <style>
{CSS}
  </style>
</head>
<body>
<div class="container">

  <div class="lang-switch">
{switch}
  </div>

  <div class="app-header">
    <div class="app-icon" aria-hidden="true">
{icon}
    </div>
    <div class="app-title">
      <h1>Desk at Hand</h1>
      <p>{sub}</p>
    </div>
  </div>

{body}
</div><!-- /container -->
</body>
</html>
'''

en = page('en', 'Privacy Policy · Desk at Hand', 'Privacy Policy', 'privacy.html', 'de/privacy.html',
  '    <a href="privacy.html" class="active" lang="en" aria-current="page">English</a>\n    <a href="de/privacy.html" lang="de" hreflang="de">Deutsch</a>',
  (here / 'en.html').read_text(encoding='utf-8'))
de = page('de', 'Datenschutzerklärung · Desk at Hand', 'Datenschutzerklärung', '../privacy.html', 'privacy.html',
  '    <a href="../privacy.html" lang="en" hreflang="en">English</a>\n    <a href="privacy.html" class="active" lang="de" aria-current="page">Deutsch</a>',
  (here / 'de.html').read_text(encoding='utf-8'))
home_en = page('en', 'Desk at Hand · Your Mac on your iPhone', 'Your Mac on your iPhone', './', 'de/',
  '    <a href="./" class="active" lang="en" aria-current="page">English</a>\n    <a href="de/" lang="de" hreflang="de">Deutsch</a>',
  (here / 'home-en.html').read_text(encoding='utf-8'))
home_de = page('de', 'Desk at Hand · Dein Mac auf dem iPhone', 'Dein Mac auf dem iPhone', '../', './',
  '    <a href="../" lang="en" hreflang="en">English</a>\n    <a href="./" class="active" lang="de" aria-current="page">Deutsch</a>',
  (here / 'home-de.html').read_text(encoding='utf-8'))
support_en = page('en', 'Support · Desk at Hand', 'Support', 'support.html', 'de/support.html',
  '    <a href="support.html" class="active" lang="en" aria-current="page">English</a>\n    <a href="de/support.html" lang="de" hreflang="de">Deutsch</a>',
  (here / 'support-en.html').read_text(encoding='utf-8'))
support_de = page('de', 'Support · Desk at Hand', 'Support', '../support.html', 'support.html',
  '    <a href="../support.html" lang="en" hreflang="en">English</a>\n    <a href="support.html" class="active" lang="de" aria-current="page">Deutsch</a>',
  (here / 'support-de.html').read_text(encoding='utf-8'))
(out / 'support.html').write_text(support_en, encoding='utf-8')
(out / 'de' / 'support.html').write_text(support_de, encoding='utf-8')
(out / 'index.html').write_text(home_en, encoding='utf-8')
(out / 'de' / 'index.html').write_text(home_de, encoding='utf-8')
(out / 'privacy.html').write_text(en, encoding='utf-8')
(out / 'de' / 'privacy.html').write_text(de, encoding='utf-8')
print('geschrieben')
