#!/usr/bin/env python3
"""Builds hauntry.com (static, GitHub Pages) into the repository root. Run: python3 _tools/build.py"""
import os
from datetime import date
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE, MAIL, UPDATED = "https://hauntry.com", "iosallapps@icloud.com", "December 23, 2026"
MAILTO = f'<a href="mailto:{MAIL}">{MAIL}</a>'


def write(name, text):
    with open(os.path.join(ROOT, name), "w") as f:
        f.write(text)


def page(path, title, desc, body, home=False, robots=""):
    url = SITE + ("/" if path == "index.html" else "/" + path)
    main = body if home else f'<main id="main" class="doc"><div class="col">{body}</div></main>'
    html = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">{robots}
<meta name="theme-color" content="#000306">
<meta name="color-scheme" content="dark">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Hauntry">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="The Hauntry emblem over moonlit ruins">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="stylesheet" href="/styles.css">
</head>
<body{' class="home"' if home else ''}>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><a class="mark" href="/">HAUNTRY</a>
<nav aria-label="Main"><a href="/#inside">Inside</a><a href="/#questions">Questions</a><a href="/support.html">Support</a></nav></header>
{main}
<footer><div class="col">
<p class="small">For entertainment purposes only. No app can promise contact with anyone.</p>
<nav aria-label="Footer"><a href="/privacy.html">Privacy</a><a href="/terms.html">Terms</a><a href="/support.html">Support</a><a href="https://vistoapps.com">Visto Apps</a></nav>
<p class="small">&copy; 2026 Visto Apps, the brand of Darius Cirjan. iPhone and App Store are trademarks of Apple Inc. This site is hosted on GitHub Pages by GitHub, Inc.</p>
</div></footer>
</body>
</html>
'''
    assert "\u2014" not in html, path
    write(path, html)


def shot(name, alt):
    return f'<div class="phone"><img src="/img/{name}.webp" width="660" height="1434" loading="lazy" alt="{alt}"></div>'


HOME = f'''<main id="main">
<section class="hero">
<h1><img src="/img/emblem.webp" width="1067" height="485" alt="Hauntry"></h1>
<p class="lead">Ask the board. Something answers.</p>
<p class="soon">Coming soon to iPhone</p>
</section>
<section class="row" id="inside">{shot("board", "The spirit board on an iPhone, the planchette moving between the letters")}
<div><h2>Is anyone there?</h2><p>Ask out loud or type. The planchette moves from letter to letter and spells the reply. 36 presences wait behind the board, and one of them is near tonight.</p></div></section>
<section class="row flip">{shot("radar", "The radar with a presence marked close to the centre")}
<div><h2>It is getting closer</h2><p>The radar reads the magnetic sensor in your iPhone, live. Walk slowly, hold still, and watch the field.</p></div></section>
<section class="row">{shot("box", "An old radio between candles, with one word above the controls")}
<div><h2>Switch it on and listen</h2><p>Say one thing to the static, then wait. A word rises out of the noise, from the same presence as the one on your board.</p></div></section>
<section class="row flip">{shot("seance", "A saved séance with its questions and answers")}
<div><h2>It comes back tomorrow</h2><p>The presence keeps its name and tells you more each night. Every séance is kept on your iPhone, and only there.</p></div></section>
<section class="col faq" id="questions"><h2>Questions</h2>
<h3>Is it real?</h3><p>Hauntry is made for entertainment. The sensor readings are real. What they mean has never been scientifically proven, and no app can promise contact with anyone.</p>
<h3>Does it record me?</h3><p>No. It listens only while Speak is on, turns your question into text on the iPhone, and keeps no audio.</p>
<h3>Which iPhones does it run on?</h3><p>Any iPhone with iOS 26 or later.</p>
<h3>Is it free?</h3><p>You can hold a séance every night for free, with a nightly limit on questions and with ads. A subscription or a one-time purchase removes both.</p>
<h3>What if it frightens me?</h3><p>Choose how dark it gets in Settings, and say goodbye whenever you like. Goodbye always ends the séance, and it is always free.</p>
</section></main>'''

GOOGLE = "Google Ireland Ltd / Google LLC"
FIREBASE = "https://firebase.google.com/support/privacy"
COLUMNS = ("Data", "Purpose", "Legal basis", "Retention")
SERVICES = [
    ("Google AdMob", GOOGLE, "https://policies.google.com/technologies/ads",
     "Advertising identifier (IDFA, only if you allow tracking), IP address and the approximate location Google derives from it, device and app information, ad impressions and taps, and your answer in the consent form.",
     "Showing ads in the free version: a full-screen ad at some points after a séance ends, and a video you may choose to watch for more questions. Personalised only with your consent. Never chosen from what you ask.",
     "Personalised ads: consent, art. 6(1)(a) GDPR and art. 5(3) ePrivacy. Limited ads: legitimate interest in funding the free app, art. 6(1)(f) GDPR.",
     "Set by Google. Outside the EEA."),
    ("Google User Messaging Platform", GOOGLE, "https://policies.google.com/privacy",
     "Your consent choices (IAB TCF string), stored on the device; device information needed to show the form.",
     "Asking for and recording your consent in the EEA, UK and Switzerland.", "Legal obligation, art. 6(1)(c) GDPR.",
     "On your device until you change it or delete the app. Outside the EEA."),
    ("Google Analytics for Firebase", GOOGLE, FIREBASE,
     "A random app instance ID, events such as screens opened, features used and purchases started, app version, device model, OS, language, country derived from the IP address.",
     "Understanding which features are used so we can improve the app.",
     "EEA, UK and Switzerland: consent, art. 6(1)(a) GDPR. Elsewhere: legitimate interest, art. 6(1)(f) GDPR.",
     "At most 14 months for event data. Outside the EEA."),
    ("Firebase Crashlytics", GOOGLE, FIREBASE,
     "Crash reports: stack trace, device model, OS and app version, a random installation ID.", "Finding and fixing crashes.",
     "Legitimate interest, art. 6(1)(f) GDPR.", "90 days. Outside the EEA."),
    ("Firebase Remote Config", GOOGLE, FIREBASE,
     "A random Firebase installation ID, app version, device model, OS, language, IP address.",
     "Fetching settings we can change without an update, such as the free limits and the layout of the full-access screen. Runs at every launch and does not wait for the consent form.",
     "Legitimate interest, art. 6(1)(f) GDPR.", "Set by Google. Outside the EEA."),
    ("RevenueCat", "RevenueCat, Inc. (USA)", "https://www.revenuecat.com/privacy",
     "A random customer ID, purchase receipts and subscription status from the store, device model, OS and app version, a device identifier for this developer's apps, country.",
     "Checking which purchases you own and unlocking them, including on restore.",
     "Performance of a contract, art. 6(1)(b) GDPR.", "While you use the app, then deleted on request. Outside the EEA."),
    ("Apple App Store", "Apple Distribution International Ltd", "https://www.apple.com/legal/privacy/",
     "Your Apple Account, payment details and purchase history. We never see your payment details.",
     "Selling and renewing purchases, refunds.", "Performance of a contract, art. 6(1)(b) GDPR.", "Set by Apple."),
]
ROWS = "".join(
    f'<tr><th scope="row"><a href="{url}" rel="noopener">{name}</a><br><small>{who}</small></th>'
    + "".join(f'<td data-label="{label}">{value}</td>' for label, value in zip(COLUMNS, values)) + "</tr>"
    for name, who, url, *values in SERVICES)

PRIVACY = f'''<h1>Privacy Policy</h1><p class="small">Last updated: {UPDATED}</p>
<h2>1. Who we are</h2><p>Visto Apps is the brand of Darius Cirjan, the developer and data controller. This policy explains what the Hauntry app for iPhone and the website hauntry.com do with personal data. Contact for any privacy question or request: {MAILTO}. We answer within one month (art. 12 GDPR).</p>
<h2>2. At a glance</h2><ul>
<li>No account. Hauntry does not ask for your name, email or phone number.</li>
<li>What you ask, what the board answers and every séance stay on your iPhone.</li>
<li>Your voice is turned into text on the iPhone. No audio is recorded or sent.</li>
<li>The free version shows ads from Google AdMob. Personalised ads only with your consent.</li>
<li>In the EEA, the UK and Switzerland, no ad loads and no usage statistics are sent before you answer the consent form.</li>
<li>We do not sell personal data for money, and we have no servers of our own that receive your data.</li></ul>
<h2>3. Data that stays on your iPhone</h2><p>Hauntry stores on your iPhone your séances (questions, answers, times and what each presence revealed), your answers from the start of the app, your settings, and markers such as whether you have unlocked the app. None of this is sent to us and we cannot see it. A card or text you share goes only where you choose to send it. Your iPhone's own backups may include the app's data, under your agreement with Apple. To remove it, use Erase all data in Settings, delete a séance in the journal, or delete the app.</p>
<h2>4. Services that receive data</h2><p>Each service receives data only when the part of the app that uses it runs. They act as independent controllers or as our processors, under their own terms.</p>
<table><thead><tr><th scope="col">Service</th>{"".join(f'<th scope="col">{c}</th>' for c in COLUMNS)}</tr></thead><tbody>{ROWS}</tbody></table>
<p>Usage events describe how the app is used, such as onboarding steps, features opened, offer screens and purchases with plan, price and currency. They never contain what you asked, what the board answered or any words of a presence.</p>
<h2>5. Permissions</h2><p>The app asks for these only in context, and works without them. Change them anytime in Settings on your iPhone.</p><ul>
<li><strong>Microphone.</strong> So you can ask the board out loud. It listens only while Speak is on. Speech becomes text on the iPhone; no audio is recorded or kept. The question itself stays in the journal on your iPhone until you delete it. The system may download Apple's language model the first time. You can always type instead.</li>
<li><strong>Notifications.</strong> For the nightly call at the hour you choose, a reminder at nightfall, and a reminder before a free trial ends. They are scheduled on the iPhone.</li>
<li><strong>Tracking.</strong> Asked once. If you choose Ask App Not to Track, the advertising identifier is not shared.</li></ul>
<p>The radar reads the iPhone's magnetic field sensor. The readings are not sent anywhere.</p>
<h2>6. Consent, ads and tracking</h2><p>In the EEA, the UK and Switzerland the app first shows Google's consent form, a certified platform under the IAB Transparency and Consent Framework. If you refuse personalised ads, you still get limited ones. Change your choice anytime in the app under Settings, Privacy choices, where the form applies, and on iPhone under Settings, Privacy &amp; Security, Tracking. Full access removes ads.</p>
<h2>7. Purchases</h2><p>Purchases are made through the App Store. Apple processes the payment; we receive only a pseudonymous receipt, checked through RevenueCat, that tells the app what you own.</p>
<h2>8. How long data is kept</h2><p>Data on your iPhone stays until you erase it or delete the app. Services keep data for the period in the table. Emails you send us are kept as long as needed to answer, and at most 2 years.</p>
<h2>9. Transfers outside the EEA</h2><p>Some providers process data in the United States or other countries. Transfers rely on the EU-U.S. Data Privacy Framework for certified companies or on the European Commission's Standard Contractual Clauses (art. 45 and 46 GDPR).</p>
<h2>10. Your rights (EEA, UK, Switzerland)</h2><p>You may access, correct and delete your data, restrict or object to processing, receive it in a portable form, and withdraw consent at any time without affecting earlier processing. Because the app has no account, we usually cannot tell which data at Google or RevenueCat is yours: write to {MAILTO} with your purchase receipt if you can, and we will forward the request. You can complain to the authority where you live, or to ours: Autoritatea Națională de Supraveghere a Prelucrării Datelor cu Caracter Personal, <a href="https://www.dataprotection.ro">dataprotection.ro</a>.</p>
<h2>11. United States</h2><p>We do not sell personal information for money. When you allow personalised ads, AdMob uses your advertising identifier for ads based on activity in other apps, which some state laws call sharing or targeted advertising. To opt out, refuse tracking on your iPhone or email us. Residents of states with privacy laws can ask to know, correct or delete their personal information and will not be treated differently for doing so.</p>
<h2>12. Children</h2><p>Hauntry has frightening themes and is not directed at children. We do not knowingly collect personal data from children under 13, or under the age of digital consent in their country. If you believe a child gave us data, write to {MAILTO}.</p>
<h2>13. Security</h2><p>Network connections use HTTPS. Data on the iPhone is protected by the system's app sandbox and encryption. No system is perfectly secure, so we keep what leaves your iPhone to the minimum listed here.</p>
<h2>14. This website</h2><p>hauntry.com is hosted on GitHub Pages (GitHub, Inc., USA), which records visitors' IP addresses in server logs for security. The site sets no cookies, uses no analytics or ads and loads no third-party scripts or fonts.</p>
<h2>15. Changes</h2><p>If the app starts handling data differently, we update this page and its date before the new version ships.</p>'''

TERMS = f'''<h1>Terms of Use</h1><p class="small">Last updated: {UPDATED}</p>
<p>These terms apply to the Hauntry app for iPhone and to its purchases. The developer is Darius Cirjan, under the brand Visto Apps.</p>
<h2>1. Apple's licence</h2><p>Hauntry is licensed to you under Apple's <a href="https://www.apple.com/legal/internet-services/itunes/dev/stdeula/">Licensed Application End User License Agreement</a>. These terms add to it. If the two conflict, Apple's agreement applies, except where these terms give you more rights.</p>
<h2>2. For entertainment</h2><p>Hauntry is for entertainment purposes only. Its readings come from your phone's real sensors, but what they mean has never been scientifically proven, and no app can promise contact with anyone. Its replies are written for the app. Do not base decisions about health, money, safety or other people on them. If you are going through a hard time, talk to someone you trust; free helplines are listed at <a href="https://findahelpline.com">findahelpline.com</a>.</p>
<h2>3. Free use and ads</h2><p>The app is free to download and use, with nightly limits shown in the app and with ads. What the ad services receive is explained in the <a href="/privacy.html">Privacy Policy</a>.</p>
<h2>4. Purchases</h2><p>Full access removes the limits and the ads. It is sold through the App Store as weekly, monthly and yearly subscriptions that renew automatically, and as a one-time lifetime purchase that does not renew. The price and the period are shown in the app and by Apple before you confirm.</p><ul>
<li>Payment is charged to your Apple Account when you confirm, or when a free trial ends.</li>
<li>A subscription renews for the same period unless you cancel at least 24 hours before the current period ends.</li>
<li>If a free trial is offered to you, its length is shown before you confirm. Any unused part of a trial is forfeited when you buy a subscription.</li>
<li>Manage or cancel in Settings on your iPhone: tap your name, then Subscriptions. Deleting the app does not cancel a subscription.</li>
<li>On another iPhone with the same Apple Account, tap Restore purchases in Settings. Séances are stored on each iPhone and are not restored by a purchase.</li></ul>
<h2>5. Refunds</h2><p>Apple processes all purchases and decides on refunds: <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>. Nothing here limits the right of withdrawal or any other right you have as a consumer.</p>
<h2>6. Warranty and liability</h2><p>To the extent the law permits, Hauntry is provided as is, and we are not liable for indirect or consequential damages. Our total liability is limited to what you paid for the app. Nothing here limits liability that cannot be limited by law.</p>
<h2>7. Changes and law</h2><p>If we change these terms, the new version appears here with a new date, and it never takes away something you paid for. The laws of Romania apply, without removing the protection of the mandatory consumer law of the country where you live.</p>
<h2>8. Contact</h2><p>{MAILTO}</p>'''

SUPPORT = f'''<h1>Support</h1><p>Write to {MAILTO}. Please include your iPhone model and iOS version.</p>
<h2>The board does not hear me</h2><p>Check that the microphone is allowed for Hauntry in Settings on your iPhone. In some languages the iPhone has no on-device speech model yet; tap Type and write the question instead.</p>
<h2>The radar jumps around</h2><p>Magnets, cases with metal, chargers and speakers move the sensor. Step away from them, then tap Calibrate.</p>
<h2>I bought full access and it is locked</h2><p>Open Settings in the app and tap Restore purchases, signed in with the Apple Account you bought with.</p>
<h2>How do I cancel?</h2><p>Settings on your iPhone, your name, Subscriptions, Hauntry. Apple handles refunds at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>.</p>
<h2>How do I stop the nightly call?</h2><p>Open Settings in the app and change the call hour or the reminder, or turn off notifications for Hauntry on your iPhone.</p>
<h2>How do I erase everything?</h2><p>Settings in the app, Erase all data. It cannot be undone. Your purchases stay with your Apple Account.</p>'''

page("index.html", "Hauntry: Spirit Board, Radar and Spirit Box for iPhone", "Ask the board and something answers. A spirit board, a radar that reads your iPhone's magnetic sensor, and a spirit box. For entertainment purposes only.", HOME, home=True)
page("privacy.html", "Privacy Policy | Hauntry", "What Hauntry does with your data: séances stay on your iPhone, no account, no recordings.", PRIVACY)
page("terms.html", "Terms of Use | Hauntry", "The terms for the Hauntry app and its purchases.", TERMS)
page("support.html", "Support | Hauntry", "Help with the Hauntry app: microphone, radar, purchases and erasing your data.", SUPPORT)
page("404.html", "Nobody here | Hauntry", "This page does not exist.", '<h1>Nobody is here</h1><p>This page does not exist. <a href="/">Go back to the board</a>.</p>', robots='\n<meta name="robots" content="noindex">')
write("CNAME", "hauntry.com\n")
write(".nojekyll", "")
write(".gitignore", ".DS_Store\n")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
write("app-ads.txt", "google.com, pub-8551021742037488, DIRECT, f08c47fec0942fa0\n")
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(
    f"<url><loc>{SITE}/{p}</loc><lastmod>{date.today()}</lastmod></url>" for p in ("", "privacy.html", "terms.html", "support.html")) + "</urlset>\n")
