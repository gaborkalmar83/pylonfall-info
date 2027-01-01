"""Builds the Pylonfall info site (static HTML for GitHub Pages).

    python build.py            # before launch: "Coming soon to Google Play" button (tagged Play link)
    python build.py --live     # after the Play listing is public: official Google Play badge image

Edit the copy here, then rebuild. Output (index.html, privacy-policy.html, delete-data.html, 404.html,
sitemap.xml) is written next to this file. No dependencies beyond the standard library.
"""
import html
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIVE = "--live" in sys.argv

SITE = "https://pylonfall.kalmarium.com"
NAME = "Pylonfall"
SLUG = "pylonfall"
PKG = "com.kalmarium.pylonfall"
EMAIL = "kalmariumservices@gmail.com"
TODAY = "2027-01-01"
OG_IMAGE = SITE + "/assets/og.jpg"
PLAY_BASE = "https://play.google.com/store/apps/details?id=" + PKG


def play(medium):
    return PLAY_BASE + "&referrer=utm_source%3Dwebsite%26utm_medium%3D" + medium


def esc(s):
    return html.escape(s, quote=True)


def hub(medium):
    return "https://apps.kalmarium.com/?utm_source=%s&amp;utm_medium=%s" % (SLUG, medium)


def sister(host):
    return "https://%s.kalmarium.com/?utm_source=%s&amp;utm_medium=footer&amp;utm_campaign=sister" % (host, SLUG)


def play_button(medium, lazy=False):
    link = esc(play(medium))
    if LIVE:
        return ('<a class="badge" href="%s" aria-label="Get it on Google Play: %s" rel="noopener">'
                '<img src="img/google-play-badge.png" alt="Get it on Google Play" width="646" height="250" '
                'style="width:200px;height:auto"%s></a>' % (link, NAME, ' loading="lazy"' if lazy else ""))
    return '<span class="btn">Coming soon to Google Play</span>'


TITLE = "Pylonfall - 3D Sci-Fi Tower Defense for Android"
DESC = ("Pylonfall is a free 3D sci-fi tower defense for Android. Hold off waves by ground, water and air in "
        "a 99-mission campaign. Plays offline.")
OG_ALT = "Pylonfall title on a dark teal background next to two in-game screenshots of a sci-fi tower defense map"

FAQ = [
    ("Is Pylonfall free?",
     "Yes. It is free to play. A small banner ad appears on menus only, never during a mission. An optional "
     "rewarded ad gives a one-time supply drop of extra credits per mission. A one-time purchase, Pylonfall "
     "Premium, removes all ads and makes the supply drop free. There are no subscriptions and no loot boxes."),
    ("Is Pylonfall on Google Play yet?",
     ("Yes, for Android phones and tablets." if LIVE else
      "Not yet. It is coming to Google Play, and this page will link to it on release day.")),
    ("Do I need an account or an internet connection?",
     "No account and no sign-in. The game plays offline and saves your progress on your own device. The internet "
     "is only used to show ads and to handle the Premium purchase."),
    ("What data does the game collect?",
     "We collect no personal data ourselves and have no analytics or crash reporting library. Ads are served by "
     "Google AdMob, which processes data such as the advertising ID and approximate location when an ad is shown. "
     "In the EEA and the UK the app asks for your consent first. Details are in the privacy policy."),
    ("How big is the game?",
     "The campaign has 99 missions in 10 acts, with a boss at the end of each act. Skirmish mode adds procedurally "
     "generated maps across several landscapes, on 4 difficulties: Recruit, Commander, Veteran and Nightmare."),
    ("What kinds of enemies attack?",
     "More than 20 enemy types: drones, walkers, tanks, gunships, carriers, boats and divers, plus bosses such as "
     "the Titan, the Hive Mother and the Leviathan. They come by ground, water and air through up to five gates."),
    ("What are landscape events?",
     "During missions the terrain can change: breaches, tides and landslides open, close or reshape the routes, "
     "so you have to adapt your defence."),
    ("Does it work in portrait and landscape?",
     "Yes. The game runs in portrait and landscape and adapts its graphics quality to your device."),
]

ORG = {
    "@type": "Organization",
    "@id": "https://apps.kalmarium.com/#org",
    "name": "Kalmarium Services",
    "legalName": "Kalmarium Services B.V.",
    "alternateName": ["Kalmarium", "Kalmarium Apps"],
    "url": "https://apps.kalmarium.com/",
    "logo": "https://apps.kalmarium.com/brand/dev-icon-512.png",
    "email": EMAIL,
    "sameAs": [
        "https://play.google.com/store/apps/developer?id=Kalmarium+Services",
        "https://www.youtube.com/@kalmariumservices",
        "https://kalmarium.com",
    ],
}


def jsonld():
    graph = [
        {
            "@type": ["VideoGame", "MobileApplication"],
            "@id": SITE + "/#app",
            "name": NAME,
            "description": ("Pylonfall is a 3D sci-fi tower defense for Android. Defend your core against waves by "
                            "ground, water and air, with a 99-mission campaign, skirmish maps and boss fights. Free to "
                            "play, with a one-time purchase to remove ads."),
            "operatingSystem": "Android",
            "applicationCategory": "GameApplication",
            "gamePlatform": "Android",
            "genre": "Tower defense",
            "playMode": "SinglePlayer",
            "inLanguage": "en",
                        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR"},
            **({"installUrl": PLAY_BASE} if LIVE else {}),
            "url": SITE + "/",
            "image": OG_IMAGE,
            "screenshot": [SITE + "/img/" + f for f, _ in SHOTS],
            "publisher": {"@id": ORG["@id"]},
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": q,
                 "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ
            ],
        },
        ORG,
        {"@type": "WebSite", "@id": SITE + "/#website", "name": NAME, "url": SITE + "/",
         "publisher": {"@id": ORG["@id"]}},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, indent=1, ensure_ascii=False)


def head(title, desc, path, extra="", root_prefix="", with_og=True, noindex=False):
    canon = SITE + path
    h = ['<!doctype html>', '<html lang="en">', '<head>', '<meta charset="utf-8">',
         '<meta name="viewport" content="width=device-width, initial-scale=1">',
         '<title>%s</title>' % esc(title),
         '<meta name="description" content="%s">' % esc(desc)]
    if noindex:
        h.append('<meta name="robots" content="noindex">')
    h += ['<meta name="theme-color" content="#05090b">',
          '<link rel="canonical" href="%s">' % canon,
          '<link rel="icon" type="image/png" sizes="192x192" href="%sicon.png">' % root_prefix]
    if with_og:
        h += ['<meta property="og:type" content="website">',
              '<meta property="og:site_name" content="%s">' % NAME,
              '<meta property="og:title" content="%s">' % esc(title),
              '<meta property="og:description" content="%s">' % esc(desc),
              '<meta property="og:url" content="%s">' % canon,
              '<meta property="og:image" content="%s">' % OG_IMAGE,
              '<meta property="og:image:width" content="1200">',
              '<meta property="og:image:height" content="630">',
              '<meta property="og:image:alt" content="%s">' % esc(OG_ALT),
              '<meta name="twitter:card" content="summary_large_image">',
              '<meta name="twitter:title" content="%s">' % esc(title),
              '<meta name="twitter:description" content="%s">' % esc(desc),
              '<meta name="twitter:image" content="%s">' % OG_IMAGE]
    h.append('<link rel="stylesheet" href="%sassets/style.css">' % root_prefix)
    if extra:
        h.append(extra)
    h.append('<script defer src="https://overwatch.kalmarium.com/h.js" data-app="%s"></script>' % SLUG)
    h.append('</head>')
    return "\n".join(h)


LOGO = ('<svg width="34" height="34" viewBox="0 0 64 64" aria-hidden="true" focusable="false">'
        '<polygon points="32,4 56,18 56,46 32,60 8,46 8,18" fill="#091216" stroke="#22e3f0" stroke-width="4" stroke-linejoin="round"/>'
        '<path d="M32 16L44 44H20Z" fill="#fbbf24"/></svg>')


def header(prefix=""):
    if prefix == "":
        nav = ('<nav aria-label="Page sections"><ul>'
               '<li><a href="#screens">Screenshots</a></li><li><a href="#features">Features</a></li>'
               '<li><a href="#towers">Towers</a></li><li><a href="#enemies">Enemies</a></li>'
               '<li><a href="#price">Price and ads</a></li><li><a href="#faq">FAQ</a></li></ul></nav>')
    else:
        nav = ('<nav aria-label="Site"><ul><li><a href="%s">Home</a></li>'
               '<li><a href="%sprivacy-policy.html">Privacy policy</a></li>'
               '<li><a href="%sdelete-data.html">Delete your data</a></li></ul></nav>' % (prefix or "./", prefix, prefix))
    return ('<a class="skip" href="#main">Skip to content</a>\n<header class="top"><div class="wrap">'
            '<div class="brandwrap"><a class="brand" href="%s">%s<span>Pylon<b>fall</b></span></a>'
            '<a class="byline" href="%s">By Kalmarium Services</a></div>%s</div></header>'
            % (prefix or "./", LOGO, hub("byline"), nav))


def footer(prefix=""):
    return """<footer>
<div class="wrap">
<div class="two">
<div>
<h2>Pylonfall</h2>
<ul>
<li><a href="{p}privacy-policy.html">Privacy policy</a></li>
<li><a href="{p}delete-data.html">Delete your data</a></li>
{playli}<li>Contact: <a href="mailto:{mail}">{mail}</a></li>
</ul>
<p class="note">Screenshots on this page are in-game screenshots.</p>
</div>
<div>
<h2>More apps by Kalmarium Services</h2>
<ul class="more">
<li><a href="{hub}">All Kalmarium apps</a></li>
<li><a href="{s_cyber}">CyberManiac: 3D maze chase</a></li>
<li><a href="{s_tank}">Tankageddon: offline tank shooter</a></li>
<li><a href="{s_knowdrop}">Knowdrop: daily trivia quiz</a></li>
<li><a href="{s_mahjong}">Mahjong365: mahjong solitaire with large tiles</a></li>
<li><a href="{s_lingua}">Lingua Pairs: word memory game for languages</a></li>
<li><a href="{s_bilingua}">Multilingual Reader: bilingual EPUB and PDF reader</a></li>
<li><a href="{s_prep}">Prep 4 Cert: Microsoft exam practice questions</a></li>
<li><a href="{s_net}">Ultimate Network Troubleshooter: WiFi analyzer and network tools</a></li>
<li><a href="{s_intercom}">Lazy Intercom: family intercom for Android</a></li>
<li><a href="{s_crack}">Crack A Fold: foldable phone prank</a></li>
</ul>
</div>
</div>
<div class="legal">
<p>&copy; 2026 Kalmarium Services B.V., the Netherlands.</p>
<p><a href="https://kalmarium.com">kalmarium.com</a></p>
{tm}
</div>
</div>
</footer>""".format(
        p=prefix, playli=('<li><a href="%s" rel="noopener">Pylonfall on Google Play</a></li>\n' % esc(play("footer")) if LIVE else ""), mail=EMAIL, hub=hub("footer"), s_cyber=sister("cybermaniac"),
        s_knowdrop=sister("knowdrop"), s_tank=sister("tankageddon"), s_mahjong=sister("mahjong365"),
        s_lingua=sister("lingua"), s_bilingua=sister("bilingua"), s_prep=sister("prep4cert"),
        s_net=sister("netcheck"), s_intercom=sister("intercom"), s_crack=sister("crackafold"),
        tm=("<p>Google Play and the Google Play logo are trademarks of Google LLC.</p>" if LIVE else ""))


SHOTS = [
    ("shot-1.jpg", "In-game screenshot: a Hive Mother boss fight on an ice moon map, with towers lining a U-shaped route"),
    ("shot-2.jpg", "In-game screenshot: a boss incoming warning as a landslide reshapes a desert map"),
    ("shot-3.jpg", "In-game screenshot: defending a glowing lava canyon from above"),
    ("shot-4.jpg", "In-game screenshot: a breach opens a new route on a crystal flats map"),
    ("shot-5.jpg", "In-game screenshot: a tide event on an ember archipelago map"),
    ("shot-6.jpg", "In-game screenshot: the Pylonfall title screen with Campaign and Skirmish"),
]


def shots_html():
    return "\n".join('<img src="img/%s" width="780" height="1688" loading="lazy" alt="%s">' % (f, esc(a)) for f, a in SHOTS)


def index_html():
    faq_html = "\n".join('<details><summary>%s</summary><p>%s</p></details>' % (esc(q), esc(a)) for q, a in FAQ)
    body = """<body>
{header}
<main id="main">
<section class="hero" aria-labelledby="top-h">
<div class="wrap">
<div>
<p class="eyebrow">Android game</p>
<h1 id="top-h">Pylonfall: <em>3D sci-fi tower defense</em> for Android</h1>
<p class="lead">Defend your core against waves that arrive by ground, water and air through up to five gates. Build and upgrade towers, use field perks and two special abilities, and hold the line through a 99-mission campaign.</p>
<div class="cta">
{btn}
<small>Free to play. One optional purchase removes all ads.</small>
</div>
<ul class="chips" aria-label="At a glance">
<li>99-mission campaign</li>
<li>Plays offline</li>
<li>No account</li>
<li>Portrait and landscape</li>
</ul>
</div>
<figure class="art">
<img src="img/shot-1.jpg" width="780" height="1688" alt="{shot_alt}" style="max-height:560px;width:auto;margin:0 auto">
</figure>
</div>
</section>

<section id="screens" class="band" aria-labelledby="screens-h">
<div class="wrap">
<h2 id="screens-h">Pylonfall screenshots</h2>
<div class="shots">
{shots}
</div>
<p class="related-app">All screenshots are in-game screenshots and may change as the game is updated.</p>
</div>
</section>

<section id="features" aria-labelledby="features-h">
<div class="wrap">
<h2 id="features-h">Hold the line, one wave at a time</h2>
<p class="lead">These are the things the game actually does.</p>
<div class="grid">
<article class="card"><p class="num">01</p><h3>99-mission campaign</h3><p>Ten acts with a boss at the end of each act. Pick your difficulty: Recruit, Commander, Veteran or Nightmare.</p></article>
<article class="card"><p class="num">02</p><h3>Skirmish on generated maps</h3><p>Play procedurally generated maps across several landscapes whenever you want a fresh battlefield.</p></article>
<article class="card"><p class="num">03</p><h3>Ground, water and air</h3><p>Enemies come through up to five gates by land, across water and through the sky, so one tower type is never enough.</p></article>
<article class="card"><p class="num">04</p><h3>Landscape events</h3><p>Breaches, tides and landslides change the routes in the middle of a mission and force you to adapt.</p></article>
<article class="card"><p class="num">05</p><h3>Field perks and abilities</h3><p>Pick field perks and use two special abilities to turn a tough wave around.</p></article>
<article class="card"><p class="num">06</p><h3>Offline and adaptive</h3><p>Plays offline, in portrait and landscape, with graphics quality that adapts to your device. Progress is saved on the device.</p></article>
</div>
</div>
</section>

<section id="towers" class="band" aria-labelledby="towers-h">
<div class="wrap">
<h2 id="towers-h">Seven towers, three upgrade levels</h2>
<p class="lead">Every tower can be upgraded from MK I to MK III and has target modes.</p>
<ul class="chiplist">
<li><strong>Pulse Laser</strong>: a reliable all-round beam.</li>
<li><strong>Railgun</strong>: heavy long-range shots.</li>
<li><strong>Plasma Mortar</strong>: area damage on groups.</li>
<li><strong>Cryo Field</strong>: slows what it touches.</li>
<li><strong>Arc Coil</strong>: electric arcs between enemies.</li>
<li><strong>Flak</strong>: anti-air defence.</li>
<li><strong>Torpedo</strong>: built for water targets.</li>
</ul>
</div>
</section>

<section id="enemies" aria-labelledby="enemies-h">
<div class="wrap two">
<div>
<h2 id="enemies-h">More than 20 enemy types</h2>
<p>Drones, walkers, tanks, gunships, carriers, boats and divers all test different parts of your defence. At the end of each act a boss arrives, such as the Titan, the Hive Mother or the Leviathan.</p>
</div>
<div>
<h2>How a mission works</h2>
<ol class="steps">
<li>Build towers on the pads around the route.</li>
<li>Launch waves and watch where they come from.</li>
<li>Upgrade, switch target modes and use your abilities.</li>
<li>Keep your core alive until the last wave.</li>
</ol>
</div>
</div>
</section>

<section id="price" class="band" aria-labelledby="price-h">
<div class="wrap">
<h2 id="price-h">Price and ads, stated plainly</h2>
<div class="card price">
<p><strong>Free to play.</strong> A small banner ad appears on menus only, never during a mission. An optional rewarded ad gives a one-time supply drop of extra credits per mission. A one-time purchase, Pylonfall Premium, removes all ads and makes the supply drop free. The price is shown in Google Play in your own currency, and purchases are handled by Google Play. There are no subscriptions and no loot boxes. Ads come from Google AdMob; in the EEA and the UK the app asks for your consent first. See the <a href="privacy-policy.html">privacy policy</a>.</p>
</div>
</div>
</section>

<section id="faq" aria-labelledby="faq-h">
<div class="wrap">
<h2 id="faq-h">Questions and answers</h2>
{faq}
</div>
</section>

<section id="credits" class="band" aria-labelledby="credits-h">
<div class="wrap two">
<div>
<h2 id="credits-h">Credits</h2>
<ul class="small-list">
<li>Game by Kalmarium Services B.V., the Netherlands.</li>
</ul>
</div>
<div>
<h2>Contact</h2>
<p>Questions, bug reports or feedback: <a href="mailto:{mail}">{mail}</a>.</p>
<p class="related-app">If you like Pylonfall, try <a href="https://tankageddon.kalmarium.com/?utm_source={slug}&amp;utm_medium=related">Tankageddon: offline tank shooter</a>.</p>
</div>
</div>
</section>

<section aria-labelledby="get-h">
<div class="wrap">
<h2 id="get-h">Defend the core</h2>
<p class="lead">For Android phones and tablets.</p>
<div class="cta">
{btn2}
</div>
</div>
</section>
</main>
{footer}
</body>
</html>""".format(header=header(""), btn=play_button("hero"), btn2=play_button("bottom", lazy=True),
                   shot_alt=esc(SHOTS[0][1]), shots=shots_html(), faq=faq_html, mail=EMAIL, slug=SLUG, footer=footer(""))
    ld = '<script type="application/ld+json">\n%s\n</script>' % jsonld()
    return head(TITLE, DESC, "/", extra=ld) + "\n" + body + "\n"


def doc_page(title, desc, path, h1, lead, inner):
    return (head(title, desc, path, with_og=True) + "\n<body>\n" + header("./") + "\n<main id=\"main\" class=\"doc\">\n<h1>"
            + h1 + "</h1>\n<p class=\"lead\">" + lead + "</p>\n" + inner + "\n</main>\n" + footer("") + "\n</body>\n</html>\n")


PRIVACY = """
<p><strong>Who we are.</strong> Pylonfall is published by Kalmarium Services B.V., the Netherlands ("we"), who are responsible for the data described here. Contact: <a href="mailto:{mail}">{mail}</a>.</p>

<h2>1. Summary</h2>
<p>Pylonfall has no account, no sign-in and no server of ours. Your game progress and settings stay on your device. The game is free with ads: a small banner on menus only (never during a mission) and an optional rewarded video ad. The ads are served by Google AdMob, which processes data such as your advertising ID, device information and approximate location when an ad is shown. We have no analytics or crash reporting library of our own. In the European Economic Area (EEA) and the UK the app asks for your consent before ads are requested, and you can change your choice at any time. A one-time purchase, Pylonfall Premium, removes all ads and is processed by Google Play.</p>

<h2>2. Data that stays on your device</h2>
<p>Your game progress (for example which missions you have completed) and your settings are stored in the app's local storage (the game view's localStorage) on your device. We never receive them. They are removed when you uninstall the app, clear its storage or use Reset progress in Settings. If you have Android's own device backup switched on, your phone or Google account settings decide whether app data is included in that backup; we do not control or receive it.</p>
<p>The game files are bundled in the app. The app serves them to its own game view from inside your device. This traffic never leaves your device.</p>

<h2>3. Data that leaves your device</h2>
<h3>Advertising (free version)</h3>
<p>The free version shows a small banner ad on menus and an optional rewarded video ad that gives a one-time supply drop of extra credits per mission. You choose whether to watch the video. Ads are served by Google AdMob. To show and measure ads and to prevent fraud, Google and its partners may collect and process:</p>
<ul>
<li>your advertising ID and other device identifiers;</li>
<li>your IP address, which gives an approximate location;</li>
<li>device and app information such as the device model, Android version and app version;</li>
<li>how you interact with ads (for example impressions, taps and video views);</li>
<li>diagnostic information about how the ad library performs.</li>
</ul>
<p>This data goes to Google and is only sent when ads are shown. We do not receive it ourselves; we see only summary reports in our AdMob account. How Google uses data: <a href="https://policies.google.com/technologies/partner-sites">policies.google.com/technologies/partner-sites</a> and <a href="https://policies.google.com/privacy">policies.google.com/privacy</a>.</p>

<h3>Your consent choice</h3>
<p>In the EEA and the UK, the app shows Google's consent form (the User Messaging Platform) and does not request ads until you have made your choice. You can change or withdraw your choice at any time in the app. You can also reset your advertising ID or turn off ad personalisation in your Android settings (Settings, Privacy, Ads; the exact path depends on your device).</p>

<h3>Purchases</h3>
<p>The Pylonfall Premium purchase is processed by Google Play. We never see your payment details. Google Play tells the app only whether your Google account owns the purchase, so the app can stop showing ads and make the supply drop free.</p>

<h2>4. What we do not use</h2>
<p>The app contains no analytics library and no crash reporting library. It runs no AI and sends no data to any AI service.</p>

<h2>5. Permissions</h2>
<table class="perm">
<tr><th>Permission</th><th>What it is used for</th></tr>
<tr><td>INTERNET</td><td>Loading ads and handling the purchase through Google Play.</td></tr>
<tr><td>AD_ID (advertising ID)</td><td>Lets Google AdMob read your advertising ID to serve and measure ads. You can reset or delete it in your Android settings.</td></tr>
</table>
<p>The ad and purchase libraries add a few ordinary Android permissions of their own (for example network state and purchase billing). The app does not ask for access to your files, contacts, camera, microphone or precise location.</p>

<h2>6. Children</h2>
<p>Pylonfall is not directed at children and we do not knowingly collect data from children. If you are a parent or guardian and think a child has used the app, contact us and we will help.</p>

<h2>7. Your rights and deleting data</h2>
<p>We hold no personal data about you on any server of ours. Uninstalling the app, clearing its storage or using Reset progress in Settings removes the data stored on your device; step-by-step instructions are on the <a href="delete-data.html">delete your data</a> page. Under the GDPR you may ask us about access, correction or deletion at <a href="mailto:{mail}">{mail}</a>. For data held by Google, such as advertising data, use your Google account and Android settings. You also have the right to complain to your data protection authority; in the Netherlands this is the Autoriteit Persoonsgegevens.</p>

<h2>8. Website visits</h2>
<p>This website counts page views with a cookie-free script that stores nothing on your device and sends only the page address, the referring website and the country (derived from your network address, which is not kept). It is switched off if your browser sends Do Not Track.</p>

<h2>9. Changes</h2>
<p>We update this page when the app changes what it does with data. The date at the top shows the latest version. This is the first version of this policy, so there are no earlier versions.</p>

<h2>Contact</h2>
<p>Kalmarium Services B.V., the Netherlands - <a href="mailto:{mail}">{mail}</a></p>
""".format(mail=EMAIL)

DELETE = """
<p>Pylonfall has no account and no server of ours, so almost everything it stores is on your own device. This page explains how to delete each part and how to ask us about anything we might hold.</p>

<h2>1. Nothing is stored on our servers</h2>
<p>We do not run a server for the game and we do not keep your game data. There is nothing for us to delete on our side, but the steps below remove everything the app keeps on your device.</p>

<h2>2. Data on your device</h2>
<p>Your game progress and settings are stored only on your phone or tablet. To delete them, either:</p>
<ul>
<li>open Settings inside the game and choose Reset progress; or</li>
<li>open Android Settings, then Apps, then Pylonfall, then Storage, and choose Clear storage (on some devices it is called Clear data); or</li>
<li>uninstall the app, which also removes its data.</li>
</ul>
<p>Deleting this data resets your progress: you will start again at the first mission.</p>

<h2>3. Device backups</h2>
<p>If Android's device backup is switched on for your Google account, a copy of app data may be included in that backup. That backup belongs to your Google account, not to us. You can manage or delete it in your Google account or in your device's backup settings.</p>

<h2>4. Advertising data (Google AdMob) and your advertising ID</h2>
<p>The free version shows ads from Google AdMob, which may use your advertising ID. This data is held by Google, not by us. To reset your advertising ID or turn off ad personalisation, open Android Settings, then Privacy, then Ads (the path depends on your device) and choose Reset advertising ID or Delete advertising ID. In the EEA and the UK you can also change your consent choice in the app. The Pylonfall Premium purchase stops the app from showing ads.</p>

<h2>5. Purchases</h2>
<p>Purchases are handled by Google Play. Your purchase record for Pylonfall Premium is kept by Google under your Google account and is not removed by deleting the app data. For refunds and purchase history use Google Play.</p>

<h2>6. Ask us</h2>
<p>If you believe we hold any personal data about you, email <a href="mailto:{mail}?subject=Pylonfall%20data%20deletion%20request">{mail}</a> with the subject "Pylonfall data deletion request". We will answer within 30 days. In practice we hold no personal data ourselves, so we will tell you which of the steps above applies to you.</p>

<p><a href="privacy-policy.html">Read the full privacy policy</a></p>
""".format(mail=EMAIL)


def page_404():
    h = head("Page not found - Pylonfall", "This page does not exist. Go back to the Pylonfall home page.", "/404.html",
             root_prefix="/", with_og=False, noindex=True)
    return (h + '\n<body>\n<main id="main" class="doc">\n<h1>Page not found</h1>\n'
            '<p class="lead">This page does not exist. The route you were looking for may have collapsed.</p>\n'
            '<p><a class="btn" href="/">Back to Pylonfall</a></p>\n</main>\n</body>\n</html>\n')


def sitemap():
    urls = ["/", "/privacy-policy.html", "/delete-data.html"]
    out = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        out.append("  <url>\n    <loc>%s%s</loc>\n    <lastmod>%s</lastmod>\n  </url>" % (SITE, u, TODAY))
    out.append("</urlset>")
    return "\n".join(out) + "\n"


# promo video
PROMO = '<!-- promo-video --><section class="promo-video" itemscope itemtype="https://schema.org/VideoObject" style="max-width:46rem;margin:2rem auto;padding:0 1rem;box-sizing:border-box;min-width:0"><meta itemprop="name" content="Pylonfall: Hold the rift"><meta itemprop="description" content="Pylonfall is a 3D sci-fi tower defense. You build pylons on a dark, glowing battlefield and hold the core against walkers, gunships, warships and machines that dig. Every wave shows what is coming, so you can plan ahead. There are ten towers, from the Pulse Laser to the Torpedo Bay, each with three upgrade levels and a special upgrade of its own. The campaign has 99 missions with named bosses such as the Titan and the Leviathan, and Skirmish mode builds fresh maps in three sizes. The banner never shows during a mission."><meta itemprop="thumbnailUrl" content="https://pylonfall.kalmarium.com/promo.webp"><meta itemprop="contentUrl" content="https://pylonfall.kalmarium.com/promo.mp4"><meta itemprop="uploadDate" content="2027-01-01T12:00:00+01:00"><meta itemprop="duration" content="PT24S"><h2>Watch the video</h2><video controls playsinline preload="none" poster="promo.webp" width="1280" height="720" aria-label="Pylonfall: Hold the rift" style="display:block;width:100%;max-width:100%;height:auto;aspect-ratio:16/9;border-radius:14px;background:#000"><source src="promo.mp4" type="video/mp4"></video></section><!-- /promo-video -->\n'
PROMO_BEFORE = '<section id="screens"'


def write(name, text):
    if name == "index.html" and PROMO not in text:
        text = text.replace(PROMO_BEFORE, PROMO + PROMO_BEFORE, 1)
    with open(os.path.join(HERE, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print("wrote", name, len(text), "chars")


if __name__ == "__main__":
    write("index.html", index_html())
    write("privacy-policy.html", doc_page(
        "Privacy Policy - Pylonfall",
        "Privacy policy for the Pylonfall Android game by Kalmarium Services: local storage, Google AdMob ads, consent choices, purchases, children and contact.",
        "/privacy-policy.html", "Pylonfall - Privacy Policy",
        "Last updated: 2026-12-19. Applies to Pylonfall for Android.", PRIVACY))
    write("delete-data.html", doc_page(
        "Delete your data - Pylonfall",
        "How to delete your Pylonfall data: nothing is stored on our servers, how to reset progress, clear the data on your device and reset your advertising ID.",
        "/delete-data.html", "Delete your data",
        "Last updated: 2026-12-19.", DELETE))
    write("404.html", page_404())
    write("sitemap.xml", sitemap())
