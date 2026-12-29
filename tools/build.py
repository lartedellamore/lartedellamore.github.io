#!/usr/bin/env python3
"""Builds lartedellamore.com in English (root) and Dutch (nl/) from the texts below.
Run:  python3 tools/build.py     (from the repository root)
Edit the words here, run it, and commit the changed .html files."""
import html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
EMAIL = "amore@lartedellamore.com"
SITE = "https://lartedellamore.com"
APP = "https://app.lartedellamore.com/"
DONATE = "https://familyofpuregrace.wixsite.com/my-site/donate"
FOPG = "https://familyofpuregrace.wixsite.com/my-site"

# The Letter is parked (option E). Its words stay below, untouched.
# To bring it back: set SHOW_LETTER = True, run this script, commit.
SHOW_LETTER = False

SLUGS = ["index.html", "coaching.html", "photography.html", "atelier.html", "letter.html", "about.html"]
T = {
    "en": dict(nav=["The house", "Coaching", "Photography", "Atelier", "The Letter", "About"],
               skip="Skip to the text", foot="Charity is the crown of life.", contact="Contact",
               write="Write to me", answer="I answer within two working days, in English or Dutch. Slower on feast days and powder days.",
               other="Nederlands", other_code="nl", pages="Pages", footer="Footer"),
    "nl": dict(nav=["Het huis", "Coaching", "Fotografie", "Atelier", "De Brief", "Over mij"],
               skip="Ga naar de tekst", foot="Liefdadigheid is de kroon van het leven.", contact="Contact",
               write="Schrijf me", answer="Ik antwoord binnen twee werkdagen, in het Nederlands of Engels. Iets trager op feestdagen en bij poedersneeuw.",
               other="English", other_code="en", pages="Pagina's", footer="Voettekst"),
}


def page(slug, title, desc, rail, body, lang="en"):
    t = T[lang]
    up = "" if lang == "en" else "../"          # path back to the site root
    other = ("nl/" + slug) if lang == "en" else ("../" + slug)
    nav = "".join(
        f'<a href="{h}"{" aria-current=\"page\"" if h == slug else ""}>{n}</a>' for h, n in zip(SLUGS, t["nav"])
        if SHOW_LETTER or h != "letter.html")
    tail = "" if slug == "index.html" else slug
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{SITE}/{'' if lang == 'en' else 'nl/'}{tail}">
<link rel="alternate" hreflang="en" href="{SITE}/{tail}">
<link rel="alternate" hreflang="nl" href="{SITE}/nl/{tail}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{SITE}/assets/og.jpg">
<meta property="og:type" content="website">
<link rel="icon" href="{up}assets/crest-small.png">
<link rel="stylesheet" href="{up}css/site.css">
</head>
<body>
<a class="skip" href="#main">{t["skip"]}</a>
<div class="wrap">
<header class="top">
  <a class="mark" href="index.html"><img src="{up}assets/crest-small.png" alt="" width="360" height="476">L&rsquo;arte dell&rsquo;amore</a>
  <nav aria-label="{t["pages"]}">{nav}<a class="lang" href="{other}" lang="{t["other_code"]}" hreflang="{t["other_code"]}">{t["other"]}</a></nav>
</header>
<div class="page">
  <p class="rail">{rail}</p>
  <main class="col" id="main">
{body}
  </main>
</div>
<footer class="foot">
  <span>L&rsquo;arte dell&rsquo;amore &middot; Amsterdam &middot; {t["foot"]}</span>
  <nav aria-label="{t["footer"]}"><a href="mailto:{EMAIL}">{EMAIL}</a><a href="about.html#contact">{t["contact"]}</a><a href="{APP}" rel="noopener">Illuminated Life</a></nav>
</footer>
</div>
</body>
</html>
"""


def contact(line, lang="en"):
    t = T[lang]
    return f"""    <section class="sec" id="contact" aria-labelledby="c-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="c-t">{line}</h2>
      <p class="addr">{EMAIL}</p>
      <div class="row"><a class="btn" href="mailto:{EMAIL}">{t["write"]}</a><span class="small">{t["answer"]}</span></div>
    </section>"""


# ───────────────────────── The intake (coaching page) ─────────────────────────
# Eight fields, the same 0 to 7 as Illuminated Life. Nothing is stored or sent:
# the visitor's answers stay in the page until they choose to email them.
INTAKE = {
    "en": dict(
        eyebrow="Intake &middot; five minutes &middot; free", title="Where do you stand today?",
        lede="Eight short sentences, one for each field of your life. Answer honestly rather than well. At the end you see your own picture, and you can send it to me before we first speak.",
        scale=["Rarely", "Sometimes", "Half the time", "Often", "Almost always"],
        fields=[("Soul", "I have a regular moment of stillness or prayer."),
                ("Body and mind", "I sleep, eat and move in a way that gives me energy."),
                ("Heart and relationships", "I give real time to the people I love."),
                ("Home and stewardship", "My home, my time and my money are in reasonable order."),
                ("Work", "My work suits who I am, and I can put it down at the end of the day."),
                ("Creation", "I regularly make something: I write, cook, build, sing or play."),
                ("Mission", "I do something for someone who cannot repay me."),
                ("Vocation", "I know what my life is for, or I am honestly looking for it.")],
        name="Your first name", hope="What do you hope for?", hope_hint="One or two sentences is enough.",
        where="Where would you like to meet?", where_opts=["Online", "In Amsterdam", "Either"],
        submit="Show my picture", missing="A few sentences are still open. I have marked them for you.",
        r_title="Your picture", strong="Where you stand firm:", tend="What is asking for your attention:",
        even="Your eight fields are in balance with each other. Then the question is not where, but what next.",
        next="That second line is usually where we begin: one field, one small change, made to last.",
        send="Send my intake", copy="Copy the text", copied="Copied.",
        summary="Your intake as text",
        note="This is a mirror, not a diagnosis, and it says nothing about your health. Nothing is saved: your answers stay on your own device until you choose to email them to me.",
        noscript="This intake needs JavaScript. You can also simply write to me at",
        subject="Coaching intake", greeting="Dear Wietske, here is my intake."),
    "nl": dict(
        eyebrow="Intake &middot; vijf minuten &middot; gratis", title="Waar sta je vandaag?",
        lede="Acht korte zinnen, &eacute;&eacute;n voor elk veld van je leven. Antwoord liever eerlijk dan mooi. Aan het eind zie je je eigen beeld, en kun je het naar mij sturen voordat we elkaar voor het eerst spreken.",
        scale=["Zelden", "Soms", "De helft van de tijd", "Vaak", "Bijna altijd"],
        fields=[("Ziel", "Ik heb een vast moment van stilte of gebed."),
                ("Lichaam en geest", "Ik slaap, eet en beweeg op een manier die me energie geeft."),
                ("Hart en relaties", "Ik heb echte tijd voor de mensen van wie ik houd."),
                ("Huis en rentmeesterschap", "Mijn huis, mijn tijd en mijn geld zijn redelijk op orde."),
                ("Werk", "Mijn werk past bij wie ik ben, en ik kan het aan het eind van de dag loslaten."),
                ("Schepping", "Ik maak regelmatig iets: ik schrijf, kook, bouw, zing of speel."),
                ("Missie", "Ik doe iets voor iemand die het niet kan terugdoen."),
                ("Roeping", "Ik weet waarvoor ik leef, of ik ben er eerlijk naar op zoek.")],
        name="Je voornaam", hope="Waar hoop je op?", hope_hint="E&eacute;n of twee zinnen is genoeg.",
        where="Waar wil je afspreken?", where_opts=["Online", "In Amsterdam", "Maakt niet uit"],
        submit="Laat mijn beeld zien", missing="Er staan nog een paar zinnen open. Ik heb ze voor je gemarkeerd.",
        r_title="Jouw beeld", strong="Waar je stevig staat:", tend="Wat om je aandacht vraagt:",
        even="Je acht velden zijn met elkaar in evenwicht. Dan is de vraag niet waar, maar wat nu.",
        next="Bij die tweede regel beginnen we meestal: &eacute;&eacute;n veld, &eacute;&eacute;n kleine verandering, die blijft.",
        send="Stuur mijn intake", copy="Kopieer de tekst", copied="Gekopieerd.",
        summary="Je intake als tekst",
        note="Dit is een spiegel, geen diagnose, en het zegt niets over je gezondheid. Er wordt niets opgeslagen: je antwoorden blijven op je eigen toestel tot je ervoor kiest ze naar mij te mailen.",
        noscript="Deze intake heeft JavaScript nodig. Je kunt me ook gewoon schrijven op",
        subject="Intake coaching", greeting="Beste Wietske, hierbij mijn intake."),
}


def intake(lang="en"):
    i = INTAKE[lang]
    up = "" if lang == "en" else "../"
    plain = lambda x: html.unescape(x)
    qs = ""
    for n, (name, line) in enumerate(i["fields"]):
        opts = "".join(
            f'<label class="pill"><input type="radio" name="q{n}" value="{v + 1}"><span>{lab}</span></label>'
            for v, lab in enumerate(i["scale"]))
        qs += f"""        <fieldset class="q" data-name="{n} {name}">
          <legend><span class="q-n">{n}</span><span class="q-f">{name}</span><span class="q-l">{line}</span></legend>
          <div class="pills">{opts}</div>
        </fieldset>
"""
    where = "".join(
        f'<label class="pill"><input type="radio" name="where" value="{plain(o)}"><span>{o}</span></label>' for o in i["where_opts"])
    return f"""    <section class="sec" id="intake" aria-labelledby="q-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">{i["eyebrow"]}</p>
      <h2 class="h2" id="q-t">{i["title"]}</h2>
      <p class="lede">{i["lede"]}</p>
      <noscript><p class="small">{i["noscript"]} {EMAIL}.</p></noscript>
      <form id="intake-form" class="intake" novalidate data-email="{EMAIL}" data-subject="{i["subject"]}" data-greeting="{i["greeting"]}" data-label-name="{plain(i["name"])}" data-label-hope="{plain(i["hope"])}" data-label-where="{plain(i["where"])}">
{qs}        <div class="q-text">
          <label for="intake-name">{i["name"]}</label>
          <input id="intake-name" type="text" autocomplete="given-name" maxlength="60">
        </div>
        <div class="q-text">
          <label for="intake-hope">{i["hope"]} <span class="small">{i["hope_hint"]}</span></label>
          <textarea id="intake-hope" rows="3" maxlength="600"></textarea>
        </div>
        <fieldset class="q q-where">
          <legend><span class="q-l">{i["where"]}</span></legend>
          <div class="pills">{where}</div>
        </fieldset>
        <p class="small intake-missing" id="intake-missing" role="alert" hidden>{i["missing"]}</p>
        <div class="row"><button class="btn" type="submit">{i["submit"]}</button></div>
      </form>
      <div class="panel intake-result" id="intake-result" aria-live="polite" hidden>
        <p class="eyebrow">{i["r_title"]}</p>
        <div class="bars" id="intake-bars"></div>
        <div id="intake-uneven">
          <p><span class="small">{i["strong"]}</span><br><b class="r-strong" id="intake-strong"></b></p>
          <p><span class="small">{i["tend"]}</span><br><b class="r-tend" id="intake-tend"></b></p>
          <p>{i["next"]}</p>
        </div>
        <p id="intake-even" hidden>{i["even"]}</p>
        <div class="row"><a class="btn" id="intake-send" href="mailto:{EMAIL}">{i["send"]}</a><button class="btn btn-quiet" type="button" id="intake-copy">{i["copy"]}</button><span class="small" id="intake-copied" role="status" hidden>{i["copied"]}</span></div>
        <label class="small" for="intake-summary">{i["summary"]}</label>
        <textarea id="intake-summary" rows="8" readonly></textarea>
      </div>
      <p class="small">{i["note"]}</p>
      <script src="{up}js/intake.js" defer></script>
    </section>"""


# ───────────────────────── The programme (coaching page) ─────────────────────────
# Virtue Made Habit: the public offer only. The booklet, the coach manual and the
# agreement are not on the site. Price, weeks and terms: change them here, in both languages.
PROGRAMME = {
    "en": dict(
        eyebrow="My programme &middot; 24 weeks &middot; one to one", title="Virtue Made Habit",
        lede="For adults who want their daily life to match what they believe. We build a few small habits together, one at a time, and treat them as what they really are: the practice of virtue, which makes you freer to love God and the people around you.",
        body=["The habits are ordinary ones: sleep, food, movement, rest, relationships, prayer, the rhythm of your work. You choose the goals and the steps. I bring structure, attention and honest accountability, together with the riches of the Catholic tradition."],
        who="Who it is for",
        who_body=["For you, if you would rather change one small thing well than everything at once, and if you like the idea that a good habit can also be a virtue.",
                  "You decide how much faith comes into our sessions: the virtues as our guide, a short prayer as well, or prayer and faith practices. It is always an invitation, never a requirement, and you can change your mind at any time.",
                  "It is not the right place for a diet or a training plan, or when you need medical or psychological care. If that is what you need, I will tell you so and point you to someone who can help."],
        how="How the 24 weeks go",
        weeks=[("Weeks 1 to 4", "Prudence", "See your life clearly, and start small."),
               ("Weeks 5 to 8", "Temperance", "Add what is good, until the excess has less room."),
               ("Weeks 9 to 12", "Fortitude", "Make a plan for the difficult days. At the halfway review we look back, and you choose how to go on."),
               ("Weeks 13 to 20", "Justice", "Give rest, work and the people you love what is due to them."),
               ("Weeks 21 to 24", "Faith, hope and charity", "Prepare to carry your habits on without me.")],
        how_note="Ten sessions of 50 minutes, online or in Amsterdam: every two weeks at first, every three weeks in the second half. In between you may send me one short message a week, and I answer within two working days.",
        cost="What it costs",
        costs=[("Discovery Session", "<b>Free</b> &middot; 50 minutes, to find out whether this suits you."),
               ("The programme", "<b>&euro;750</b> &middot; all ten sessions, in two parts of &euro;375. This is the pilot price for my first clients; afterwards the programme will cost &euro;975."),
               ("If you stop halfway", "Then the second part is simply never due.")],
        cost_note="This is the full amount you pay, including any VAT. Please assume that your health insurance does not reimburse it.",
        book="How to book",
        book_body=["Write to me and tell me in a sentence or two what brings you here. We plan your free Discovery Session, and afterwards you take your time to decide. A no is a perfectly good answer. If it is a yes, you receive everything in writing before we begin.",
                   "The programme is new, and I am starting with a small first group. That is why I ask my first clients for a short written check-in at the start, halfway and at the end. I cannot promise results. I do promise you my full attention and my honesty."],
        button="Book a Discovery Session", subject="Discovery%20Session%20Virtue%20Made%20Habit"),
    "nl": dict(
        eyebrow="Mijn programma &middot; 24 weken &middot; &eacute;&eacute;n op &eacute;&eacute;n", title="Virtue Made Habit",
        lede="Van deugd een gewoonte maken: voor volwassenen die willen dat hun dagelijks leven past bij wat ze geloven. Samen bouwen we een paar kleine gewoonten op, &eacute;&eacute;n tegelijk. Zo oefen je in deugden, en die maken je vrijer om God en de mensen om je heen lief te hebben.",
        body=["Het zijn gewone gewoonten: slaap, eten, beweging, rust, relaties, gebed, het ritme van je werk. Jij kiest de doelen en de stappen. Ik zorg voor structuur en aandacht, spreek je eerlijk aan op wat je je hebt voorgenomen en put graag uit de rijkdom van de katholieke traditie."],
        who="Voor wie het is",
        who_body=["Voor jou, als je liever &eacute;&eacute;n klein ding goed verandert dan alles tegelijk, en als het je aanspreekt dat een goede gewoonte ook een deugd kan zijn.",
                  "Jij bepaalt hoeveel geloof er in onze sessies een plek krijgt: alleen de deugden als leidraad, ook een kort gebed, of gebed en geloofsoefeningen. Het is altijd een uitnodiging, nooit een verplichting, en je kunt je keuze op elk moment veranderen.",
                  "Zoek je een dieet of een trainingsschema, of heb je medische of psychologische zorg nodig? Dan ben je hier niet op de juiste plek. Dat zeg ik je dan eerlijk, en ik wijs je de weg naar iemand die je wel kan helpen."],
        how="Hoe de 24 weken verlopen",
        weeks=[("Week 1 tot en met 4", "Prudentie", "Je leven helder zien, en klein beginnen."),
               ("Week 5 tot en met 8", "Matigheid", "Het goede toevoegen, tot er minder ruimte is voor wat te veel is."),
               ("Week 9 tot en met 12", "Moed", "Een plan maken voor de moeilijke dagen. Halverwege kijken we samen terug, en kies jij hoe je verdergaat."),
               ("Week 13 tot en met 20", "Rechtvaardigheid", "Rust, werk en de mensen van wie je houdt geven wat hun toekomt."),
               ("Week 21 tot en met 24", "Geloof, hoop en liefde", "Je voorbereiden om je gewoonten zonder mij voort te zetten.")],
        how_note="Tien sessies van 50 minuten, online of in Amsterdam: eerst om de twee weken, in de tweede helft om de drie weken. Tussendoor mag je me &eacute;&eacute;n kort bericht per week sturen. Ik antwoord binnen twee werkdagen.",
        cost="Wat het kost",
        costs=[("Kennismakingssessie", "<b>Gratis</b> &middot; 50 minuten, om te ontdekken of dit bij je past."),
               ("Het programma", "<b>&euro;750</b> &middot; alle tien de sessies, in twee delen van &euro;375. Dit is de pilotprijs voor mijn eerste cli&euml;nten; daarna kost het programma &euro;975."),
               ("Als je halverwege stopt", "Dan hoef je het tweede deel niet te betalen.")],
        cost_note="Dit is het volledige bedrag dat je betaalt, inclusief eventuele btw. Ga ervan uit dat je zorgverzekering het niet vergoedt.",
        book="Hoe je boekt",
        book_body=["Schrijf me en vertel in een paar zinnen wat je hier brengt. We plannen je gratis kennismakingssessie, en daarna neem je rustig de tijd om te beslissen. Nee is ook een goed antwoord. Wordt het een ja, dan krijg je alles op papier voordat we beginnen.",
                   "Het programma is nieuw, en ik begin met een kleine eerste groep. Daarom vraag ik mijn eerste cli&euml;nten om aan het begin, halverwege en aan het eind kort op te schrijven hoe het gaat. Resultaten kan ik niet beloven. Mijn volle aandacht en eerlijkheid beloof ik je wel."],
        button="Boek een kennismaking", subject="Kennismakingssessie%20Virtue%20Made%20Habit"),
}


def programme(lang="en"):
    p = PROGRAMME[lang]
    paras = lambda xs: "\n".join(f"        <p>{x}</p>" for x in xs)
    weeks = "\n".join(f"        <dt>{w}</dt><dd><b>{v}</b><br>{d}</dd>" for w, v, d in p["weeks"])
    costs = "\n".join(f"        <dt>{k}</dt><dd>{v}</dd>" for k, v in p["costs"])
    return f"""    <section class="sec" id="programme" aria-labelledby="v-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">{p["eyebrow"]}</p>
      <h2 class="h2" id="v-t">{p["title"]}</h2>
      <p class="lede">{p["lede"]}</p>
      <div class="prose">
{paras(p["body"])}
      </div>
      <h3 class="h3">{p["who"]}</h3>
      <div class="prose">
{paras(p["who_body"])}
      </div>
      <h3 class="h3">{p["how"]}</h3>
      <dl class="terms">
{weeks}
      </dl>
      <p class="small">{p["how_note"]}</p>
      <h3 class="h3">{p["cost"]}</h3>
      <dl class="terms">
{costs}
      </dl>
      <p class="small">{p["cost_note"]}</p>
      <h3 class="h3">{p["book"]}</h3>
      <div class="prose">
{paras(p["book_body"])}
      </div>
      <div class="row"><a class="btn" href="mailto:{EMAIL}?subject={p["subject"]}">{p["button"]}</a></div>
    </section>"""


# ───────────────────────── The free guide (home page) ─────────────────────────
# The PDF is not on the site. A visitor asks for it by email and Wietske replies with it.
GUIDE = {
    "en": dict(eyebrow="A gift &middot; free", title="A small guide to a whole life.",
               lede="Eleven pages on holistic health and lifestyle: twelve virtues and what they mean, the ten things that help most, friendship and love, holy habits for an ordinary day, a short guide to choosing between a coach and a therapist, a health sudoku, and words from the saints.",
               btn="Ask for the guide", subject="Please send me the guide",
               body="I would like to receive A small guide to a whole life.",
               note="You send me one email and I send the guide back, in English or Dutch. I use your address for that and nothing else."),
    "nl": dict(eyebrow="Een geschenk &middot; gratis", title="Kleine gids voor een heel leven.",
               lede="Elf pagina&rsquo;s over holistische gezondheid en leefstijl: twaalf deugden en wat ze betekenen, de tien dingen die het meest helpen, vriendschap en liefde, heilige gewoonten voor een gewone dag, een korte wegwijzer voor de keuze tussen coach en therapeut, een gezondheidssudoku, en woorden van de heiligen.",
               btn="Vraag de gids aan", subject="Stuur mij de gids",
               body="Graag ontvang ik de Kleine gids voor een heel leven.",
               note="Je stuurt me &eacute;&eacute;n mail en ik stuur je de gids terug, in het Nederlands of Engels. Ik gebruik je adres daarvoor en voor niets anders."),
}


def guide(lang="en"):
    g = GUIDE[lang]
    from urllib.parse import quote
    href = f"mailto:{EMAIL}?subject={quote(g['subject'])}&amp;body={quote(g['body'])}"
    return f"""    <section class="sec" id="guide" aria-labelledby="g-t">
      <span class="rule" aria-hidden="true"></span>
      <div class="panel">
        <p class="eyebrow">{g["eyebrow"]}</p>
        <h2 class="h2" id="g-t">{g["title"]}</h2>
        <p class="lede">{g["lede"]}</p>
        <div class="row"><a class="btn" href="{href}">{g["btn"]}</a></div>
        <p class="small">{g["note"]}</p>
      </div>
    </section>"""


# ───────────────────────── Client words (photography page) ─────────────────────────
# Real testimonials only. Add entries as (words, name, what they do) and rebuild;
# while both lists are empty the section does not appear on the site.
TESTIMONIALS = {
    "en": [],
    "nl": [],
}
TESTIMONIALS_TITLE = {"en": ("In their words", "What clients say"), "nl": ("In hun woorden", "Wat klanten zeggen")}


def testimonials(lang="en"):
    items = TESTIMONIALS[lang]
    if not items:
        return ""
    eyebrow, title = TESTIMONIALS_TITLE[lang]
    quotes = "".join(
        f'        <figure class="say"><blockquote>{words}</blockquote><figcaption>{name} &middot; {role}</figcaption></figure>\n'
        for words, name, role in items)
    return f"""    <section class="sec" id="clients" aria-labelledby="t-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">{eyebrow}</p>
      <h2 class="h2" id="t-t">{title}</h2>
      <div class="says">
{quotes}      </div>
    </section>

"""


# ───────────────────────── English ─────────────────────────
SUBSCRIBE = f"mailto:{EMAIL}?subject=Subscribe%20to%20The%20Letter"

HOME = f"""    <section class="crest" aria-labelledby="h-t">
      <p class="eyebrow">Amsterdam &middot; coaching, photography, and things made by hand and by code</p>
      <h1 class="display" id="h-t">Charity is the <em>crown</em> of life.</h1>
      <p class="lede">L&rsquo;arte dell&rsquo;amore is a small house with a large hope: that you may see your life whole, and learn to spend it on love. I am still learning this myself, which is why the door is open.</p>
    </section>

    <section class="sec" aria-labelledby="m-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">Mission</p>
      <h2 class="h2" id="m-t">To order the whole of life to love.</h2>
      <p class="lede">I help people examine their conscience and turn virtue into habit, so that they can live a life of value and joy, in humble and loving service to the highest good of all.</p>
      <p class="eyebrow">Vision</p>
      <p class="lede">To create coaching programmes, books, apps and products that further people&rsquo;s wellbeing, by anchoring their identity in the truth of love.</p>
      <p class="small"><a href="about.html#v-t">Read my seven values</a></p>
    </section>

    <section class="sec" aria-labelledby="i-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">The house</p>
      <h2 class="h2" id="i-t">Seven rooms, one door.</h2>
      <ol class="index">
        <li><span class="n">i</span><a class="t" href="{APP}" rel="noopener">Illuminated Life</a><span class="state open">Open</span><span class="d">A rule of life across eight fields, numbered 0 to 7, with the soul at the centre. No streaks, no points; the saints managed without a leaderboard.</span></li>
        <li><span class="n">ii</span><a class="t" href="coaching.html">Health and lifestyle coaching</a><span class="state open">Open</span><span class="d">One to one, online or in Amsterdam. My 24-week programme <a href="coaching.html#programme">Virtue Made Habit</a>, or single sessions at &euro;95.</span></li>
        <li><span class="n">iii</span><a class="t" href="photography.html">Photography</a><span class="state open">Open</span><span class="d">Weddings, engagements, families and portraits. From &euro;195.</span></li>
        <li><span class="n">iv</span><a class="t" href="letter.html">The Letter</a><span class="state open">Free</span><span class="d">Once a week: one thing for the body, one for the mind, one story for the soul.</span></li>
        <li><span class="n">v</span><a class="t" href="atelier.html#digital">Digital products</a><span class="state">In the making</span><span class="d">Catholic Healing Arts.</span></li>
        <li><span class="n">vi</span><a class="t" href="atelier.html#gifts">Clothing and art prints</a><span class="state open">Open</span><span class="d">Illuminated Heart: ethical and sustainably produced clothing. Art prints in gold fine line are in the making.</span></li>
        <li><span class="n">vii</span><a class="t" href="atelier.html#apps">Apps</a><span class="state">In the making</span><span class="d">Global Holy Rosary, Beatitude, Eternal Camino.</span></li>
      </ol>
    </section>

{guide()}

{contact("Begin with a conversation.")}"""

COACHING = f"""    <section class="sec" aria-labelledby="h-t">
      <p class="eyebrow">Health and lifestyle coaching</p>
      <h1 class="display" id="h-t">Your whole life, <em>in order</em>.</h1>
      <p class="lede">Most people do not need more information about sleep, food or exercise. They need someone patient, honest and on their side while they change one thing. That is the whole job, and it is a beautiful one.</p>
    </section>

{programme()}

    <section class="sec" aria-labelledby="w-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="w-t">How I work</h2>
      <ol class="steps">
        <li><b>Begin with yourself</b><span>You fill in the <a href="#intake">short intake</a> below: eight sentences, five minutes. You see at once where you stand, and I know what you need before we first speak.</span></li>
        <li><b>A first conversation</b><span>Free, and without obligation. You tell me where you are and what you hope for. I tell you honestly whether I can help, and if I cannot, who can.</span></li>
        <li><b>The whole picture</b><span>Together we look at your life as it really is: sleep, food, movement, work, the people you love, rest, and prayer if that is part of your life. Without judgement, and with a good deal of gratitude for what is already there.</span></li>
        <li><b>One field at a time</b><span>We choose the one change that carries the others with it, and make it small enough to survive your hardest week. Small is not modest. Small is what lasts.</span></li>
        <li><b>Habits that hold</b><span>We meet regularly, adjust what did not work, celebrate what did, and keep building until the habit no longer needs me. That is the day I am happiest.</span></li>
      </ol>
    </section>

{intake()}

    <section class="sec" aria-labelledby="f-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="f-t">Fees</h2>
      <dl class="terms">
        <dt>First conversation</dt><dd>Free. 20 minutes for single sessions, 50 minutes for the programme. You and I find out whether this suits.</dd>
        <dt>Single session</dt><dd><b>&euro;95</b> &middot; 60 minutes, online or in Amsterdam.</dd>
        <dt>Virtue Made Habit</dt><dd><b>&euro;750</b> &middot; 24 weeks, ten sessions of 50 minutes. Everything about it is <a href="#programme">above</a>.</dd>
      </dl>
      <p class="small">Fees are the full amount you pay, including any VAT.</p>
      <p class="small">If the fee is the only thing standing between you and help, write to me anyway. I will find a way with you.</p>
    </section>

    <section class="sec" aria-labelledby="p-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="p-t">Practical</h2>
      <dl class="terms">
        <dt>Where</dt><dd>Online, or in person in Amsterdam.</dd>
        <dt>Languages</dt><dd>English and Dutch.</dd>
        <dt>Coach</dt><dd>Wietske, certified holistic health coach (Institute for Integrative Nutrition), studying for a bachelor&rsquo;s degree in Psychology.</dd>
      </dl>
      <p class="small">Coaching supports healthy living. It does not diagnose or treat illness and is no substitute for your doctor, dietitian or therapist. It is not spiritual direction or confession either.</p>
    </section>

{contact("Tell me where you are.")}"""

PHOTO = f"""    <section class="sec" aria-labelledby="h-t">
      <p class="eyebrow">Photography</p>
      <h1 class="display" id="h-t">Capturing beauty through the <em>art</em> of photography.</h1>
      <p class="lede">People as they really are make me happy: the laugh that comes out a little too loud, the tear nobody planned, the grandfather who dozes off during the speeches. Every person is unique, and I count it a privilege to capture the love between people. I work calmly, in natural light, and you do not have to pose. Laughing is always allowed.</p>
    </section>

    <section class="sec" aria-labelledby="g-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="g-t">Portfolio</h2>
      <div class="mounts">
        <div class="mount wide"><img src="assets/photos/bruiloft-01-basiliek.jpg" alt="A bride and groom embracing on the steps before a pale stone basilica." width="1800" height="1200"></div>
        <div class="mount"><img src="assets/photos/bruiloft-02-bruid.jpg" alt="A bride in profile, in her veil, beside a small painting in a gold frame." width="1200" height="1500" loading="lazy"></div>
        <div class="mount"><img src="assets/photos/bruiloft-03-bibliotheek.jpg" alt="A bride and groom laughing together in front of a wall of books." width="1200" height="1500" loading="lazy"></div>
        <div class="mount"><img src="assets/photos/bruiloft-04-sluier.jpg" alt="A groom kissing his laughing bride on the cheek, both under her veil." width="1200" height="1500" loading="lazy"></div>
        <div class="mount"><img src="assets/photos/bruiloft-05-regen.jpg" alt="A bride and groom walking away under clear umbrellas on wet cobblestones." width="1200" height="1500" loading="lazy"></div>
        <div class="mount wide"><img src="assets/photos/bruiloft-08-raam.jpg" alt="A bride seen from behind, standing at a tall window." width="1800" height="1200" loading="lazy"></div>
        <div class="mount"><img src="assets/photos/bruiloft-06-boeket.jpg" alt="A bride raising her bouquet in a side chapel, the groom beside her." width="1200" height="1500" loading="lazy"></div>
        <div class="mount"><img src="assets/photos/bruiloft-07-gevel.jpg" alt="A small bride and groom dancing before the tall facade of a basilica." width="1200" height="1500" loading="lazy"></div>
        <div class="mount"><img src="assets/photos/bruiloft-09-ringen.jpg" alt="Two hands laid over each other, each with a gold wedding ring." width="1200" height="1500" loading="lazy"></div>
        <div class="mount"><img src="assets/photos/bruiloft-10-schoenen.jpg" alt="A bride holding a pair of red shoes beside her white dress." width="1200" height="1500" loading="lazy"></div>
        <div class="mount wide"><img src="assets/photos/bruiloft-b1-kerkzaal.jpg" alt="A bride and groom on opposite sides of a church gallery, a brass chandelier between them." width="1728" height="1152" loading="lazy"></div>
        <div class="mount"><img src="assets/photos/bruiloft-b2-kerkje.jpg" alt="A bride and groom standing small beside a brick church under a blue sky." width="1152" height="1440" loading="lazy"></div>
        <div class="mount"><img src="assets/photos/bruiloft-b3-bloemen.jpg" alt="A bride and groom smiling at each other behind a mass of wild flowers." width="1152" height="1440" loading="lazy"></div>
        <div class="mount"><img src="assets/photos/bruiloft-b4-raam.jpg" alt="A bride with a bright bouquet, looking up towards a tall window." width="1152" height="1440" loading="lazy"></div>
        <div class="mount"><img src="assets/photos/bruiloft-b5-tuin.jpg" alt="A bride and groom walking through an autumn garden, her veil in the wind." width="1152" height="1440" loading="lazy"></div>
        <div class="mount wide"><img src="assets/photos/bruiloft-c1-altaar.jpg" alt="A bride and groom kneeling before a gilded altarpiece." width="1785" height="1190" loading="lazy"></div>
        <div class="mount"><img src="assets/photos/bruiloft-c2-sluier.jpg" alt="A bride in a lace mantilla, looking down at her bouquet." width="1152" height="1440" loading="lazy"></div>
        <div class="mount"><img src="assets/photos/bruiloft-c3-spiegel.jpg" alt="A bride putting on her lipstick in front of a mirror." width="1152" height="1440" loading="lazy"></div>
        <div class="mount"><img src="assets/photos/bruiloft-c4-boeket.jpg" alt="Hands tying the ribbon of a white bridal bouquet." width="1152" height="1440" loading="lazy"></div>
        <div class="mount"><img src="assets/photos/bruiloft-c5-deur.jpg" alt="A bride and groom laughing together at a church door." width="1191" height="1489" loading="lazy"></div>
      </div>
      <p class="small">From three weddings. Engagements, families and portraits will follow.</p>
    </section>

    <section class="sec" aria-labelledby="s-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="s-t">What I photograph, and what it costs</h2>
      <dl class="terms">
        <dt>Weddings</dt><dd><b>&euro;1,950</b> &middot; I am with you the whole day, from the nerves while getting dressed to the last dance. Afterwards you receive the full edited gallery.</dd>
        <dt>Engagements</dt><dd><b>&euro;295</b> &middot; An hour or two in a place you both love. We get to know each other, you get used to the camera, and mostly there is a great deal of laughing.</dd>
        <dt>Families</dt><dd><b>&euro;325</b> &middot; At home or outdoors, also during pregnancy or with a newborn. Children do not have to sit still. Running, funny faces and muddy boots are warmly welcome.</dd>
        <dt>Portraits</dt><dd><b>&euro;195</b> &middot; A portrait in which you recognise yourself, at your best. I take my time, and after a few minutes you forget the camera is there.</dd>
        <dt>Business portraits</dt><dd><b>&euro;195</b> &middot; Professional photographs for your work or website, in which you look like yourself and not like your passport photo.</dd>
      </dl>
      <p class="small">Prices are in euros and include VAT. Travel within Amsterdam is included; further afield, I agree it with you beforehand.</p>
    </section>

    <section class="sec" id="business" aria-labelledby="z-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">For freelancers and founders</p>
      <h2 class="h2" id="z-t">A portrait for your work</h2>
      <p class="lede">People choose a person first, and a service second. A good portrait shows who stands behind the work.</p>
      <div class="prose">
        <p>I come to the place where you work or feel at home: your studio, your practice, a caf&eacute;, outdoors. No studio and no fixed backdrop, but natural light and time to settle in. You receive photographs for your website, LinkedIn and proposals in which you recognise yourself.</p>
      </div>
      <ol class="steps">
        <li><b>You write to me</b><span>Tell me in a few sentences what you do and what the photographs are for.</span></li>
        <li><b>We plan it together</b><span>We choose the place and the moment, and you receive my styling advice: what to wear, and which colours suit your work.</span></li>
        <li><b>The shoot</b><span>I work in natural light and without posing. The first ten minutes are for getting used to the camera; after that it goes by itself.</span></li>
        <li><b>Your photographs</b><span>Within one week you receive a selection of edited photographs, ready for your website and social media.</span></li>
      </ol>
      <dl class="terms">
        <dt>Business portrait</dt><dd><b>&euro;195</b> &middot; One person, on location in Amsterdam.</dd>
        <dt>Styling advice</dt><dd>Included. Before the shoot I help you choose what to wear and where, so that the photographs suit you and your work.</dd>
        <dt>Delivery</dt><dd>Your edited photographs within one week.</dd>
        <dt>Charity</dt><dd>Ten per cent of what you pay goes to <a href="{FOPG}" rel="noopener">Family of Pure Grace</a>, a home for orphaned children in Bugiri, Uganda.</dd>
        <dt>Duos and teams</dt><dd>On request. Write to me with how many you are.</dd>
      </dl>
    </section>

{testimonials()}{contact("Tell me about your day.")}"""

ATELIER = f"""    <section class="sec" aria-labelledby="h-t">
      <p class="eyebrow">Atelier</p>
      <h1 class="display" id="h-t">Made with love, to create order, <em>so that you can love in peace</em>.</h1>
      <p class="lede">Tools, prints and gifts from the same house. Two are open today. The rest are in the making, and I would sooner tell you that than pretend otherwise.</p>
    </section>

    <section class="sec" aria-labelledby="il-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">Open &middot; free</p>
      <h2 class="h2" id="il-t">Illuminated Life</h2>
      <div class="prose">
        <p>One Master entrusts one steward with eight fields, numbered 0 to 7. Soul and Holiness stands at the centre; the other seven lie in three rings: Person, Household and World. You tend one field at a time, for about ninety days.</p>
        <p>The app keeps your rule of life, your diary and the Church&rsquo;s year, and can place your rule in your own calendar. It never scores you, a missed day is simply left unmarked, and everything stays on your own device: no account, no tracking.</p>
        <p>With it comes the book, <i>Illuminated: The Image of God, Embodied</i>.</p>
      </div>
      <div class="row"><a class="btn" href="{APP}" rel="noopener">Open Illuminated Life</a></div>
      <dl class="terms">
        <dt>On your computer</dt><dd>Open the app in Chrome or Edge and choose the install icon in the address bar. In Safari on a Mac, choose File, then Add to Dock. It then opens in its own window, like any other program.</dd>
        <dt>On your phone</dt><dd>Open the app in your browser, choose Share or the menu, then Add to Home Screen.</dd>
      </dl>
    </section>

    <section class="sec" id="digital" aria-labelledby="d-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">In the making</p>
      <h2 class="h2" id="d-t">Digital products</h2>
      <dl class="terms">
        <dt>Catholic Healing Arts</dt><dd>Details to follow.</dd>
      </dl>
    </section>

    <section class="sec" id="apps" aria-labelledby="a-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">In the making</p>
      <h2 class="h2" id="a-t">Apps</h2>
      <dl class="terms">
        <dt>Global Holy Rosary</dt><dd>Pray the Rosary for every nation in its own language and watch the world map turn gold.</dd>
        <dt>Beatitude</dt><dd>A Catholic social app that rewards love instead of popularity. An unusual business model, I admit.</dd>
        <dt>Eternal Camino</dt><dd>A travel companion with a page for each of 197 countries. Colour in the places you have been on a world map, convert currency on the spot, and see which plug you will need. Thirty-two countries already have a full guide: highlights, phrases in the local language, culture and customs. A tenth of whatever the app earns is set aside for humanitarian work.</dd>
      </dl>
    </section>

    <section class="sec" id="prints" aria-labelledby="pr-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">In the making</p>
      <h2 class="h2" id="pr-t">Art prints</h2>
      <p class="prose">Drawings in gold fine line on natural paper.</p>
    </section>

    <section class="sec" id="gifts" aria-labelledby="gf-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">Open</p>
      <h2 class="h2" id="gf-t">Illuminated Heart</h2>
      <div class="prose">
        <p>Ethical and sustainably produced clothing, printed to order so nothing is made that nobody wants. Proceeds help build the Family of Pure Grace home in Bugiri, Uganda.</p>
        <p class="small">The shop is run with Teemill, which prints and ships each order. Prices there are in pounds sterling.</p>
      </div>
      <div class="row"><a class="btn" href="https://illuminated-heart.teemill.com/" rel="noopener">Visit the shop</a><a href="https://illuminated-heart.teemill.com/collection/all-clothing-men/" rel="noopener">Men</a><a href="https://illuminated-heart.teemill.com/men-woman-collection-landing-page/" rel="noopener">Women</a><a href="https://illuminated-heart.teemill.com/collection/children/" rel="noopener">Children</a></div>
    </section>

{contact("Ask to be told when something opens.")}"""

LETTER = f"""    <section class="sec" aria-labelledby="h-t">
      <p class="eyebrow">The Letter &middot; weekly &middot; free</p>
      <h1 class="display" id="h-t">One letter a week, for the <em>whole</em> of you.</h1>
      <p class="lede">Short enough to read with one coffee. Three parts, every week, for body, mind and soul.</p>
    </section>

    <section class="sec" aria-labelledby="w-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="w-t">What arrives</h2>
      <ol class="steps">
        <li><b>The body</b><span>One practice from the world of biohacking, examined honestly: what the evidence supports, what is hype, and what your grandmother already knew.</span></li>
        <li><b>The mind</b><span>A short reflection from the Catholic theology of health and flourishing. The body as gift, rest as obedience, and why holiness and wellbeing are friends.</span></li>
        <li><b>The story</b><span>One Bible story read with a psychologist&rsquo;s eye, drawn from the books I am writing. Scripture has been reading us for a long time.</span></li>
      </ol>
    </section>

    <section class="sec" aria-labelledby="s-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="s-t">Sign up</h2>
      <div class="panel">
        <p class="lede">Send one email with the word <i>Subscribe</i>, and you are in.</p>
        <p class="addr">{EMAIL}</p>
        <div class="row"><a class="btn" href="{SUBSCRIBE}">Subscribe by email</a></div>
        <p class="small">I keep your email address and nothing else, and use it only for this letter. To stop, reply <i>stop</i> to any issue. No tricks, no selling of lists.</p>
      </div>
      <p class="small">The Letter shares ideas for healthy living and is not medical advice. Talk to your doctor before changing treatment, fasting or supplements.</p>
    </section>

{contact("Or simply say hello.")}"""

ABOUT = f"""    <section class="sec" aria-labelledby="h-t">
      <p class="eyebrow">About</p>
      <h1 class="display" id="h-t">The art of <em>love</em>, practised.</h1>
      <p class="lede">Welcome. I am Wietske: a health and lifestyle coach, a photographer, and an adventurous lifelong student of the science of psychology, theology and philosophy. I see life as a pilgrimage that invites us to be perfected in the wise truth of love, which creates structure, order and harmony.</p>
      <figure class="portrait"><img src="assets/wietske-3.webp" width="900" height="1125" alt="Wietske, in a cream crochet knit and white flower earrings, against a light blue background."></figure>
    </section>

    <section class="sec" aria-labelledby="l-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">A life in motion</p>
      <h2 class="h2" id="l-t">Fifty-eight countries, and still learning.</h2>
      <div class="prose">
        <p>I have had the privilege of travelling, working and studying in 58 different countries. This beautiful adventure has made me think deeply. Why is there so much injustice in the world? What is good? What is evil? What does it mean to be a good person and to live a life of value? How do you define good? Why do I have the habits and customs I have?</p>
        <p>One universal need I have observed is every person&rsquo;s longing to be loved and to love, by belonging somewhere and contributing something of value.</p>
        <p>I love to move. I am a ski instructor, and I love the sports that demand your whole attention: kitesurfing, ballet, surfing and running. The sea and the mountain are excellent teachers of humility; they do not grade on effort. They taught me what I now teach: the body is a gift to be lived in, and courage is a habit.</p>
      </div>
    </section>

    <section class="sec" aria-labelledby="w-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">Work and study</p>
      <h2 class="h2" id="w-t">The wonderful gift of family, which we so often take for granted.</h2>
      <div class="prose">
        <p>Over the years I have worked for more than 35 families, many of them high-profile. Inside a household you learn how a life really runs: its rhythms, its strains, and the quiet things that hold it together. I have learned that every home has its cross to bear, and that what makes a family succeed is a good dose of humour, forgiveness and loving grace. We all make mistakes; we can learn from them or be irritated by them. The families who choose the first grow in friendship, and there is beauty in that. You also learn discretion, which is love with its mouth closed.</p>
      </div>
      <dl class="terms">
        <dt>Coaching</dt><dd>Certified holistic health coach (Institute for Integrative Nutrition).</dd>
        <dt>Study</dt><dd>Bachelor&rsquo;s degree in Psychology, in progress.</dd>
        <dt>Photography</dt><dd>Weddings, families and portraits.</dd>
        <dt>Mountains</dt><dd>Ski instructor.</dd>
        <dt>Languages</dt><dd>English and Dutch.</dd>
        <dt>Volunteering</dt><dd>Effet&aacute; Amsterdam, Our Lady&rsquo;s Church, Look Up Amsterdam, and Family of Pure Grace.</dd>
        <dt>Built</dt><dd>Payag Experience, Siargao.</dd>
      </dl>
    </section>

    <section class="sec" aria-labelledby="f-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">Charity</p>
      <h2 class="h2" id="f-t">Family of Pure Grace</h2>
      <div class="panel">
        <p class="lede">A home for orphaned children in Bugiri, Uganda.</p>
        <div class="prose">
          <p>Family of Pure Grace gives orphaned children care, shelter, food and schooling. I help raise funds to build a home for its 28 children.</p>
          <p>Would you like to give to them directly? <a href="{DONATE}" rel="noopener">Click here</a>. Gifts go straight to Family of Pure Grace, through their own page.</p>
        </div>
        <div class="row"><a class="btn" href="https://familyofpuregrace.wixsite.com/my-site/donate" rel="noopener">Donate to Family of Pure Grace</a><a href="https://familyofpuregrace.wixsite.com/my-site" rel="noopener">Meet the children</a></div>
      </div>
    </section>

    <section class="sec" aria-labelledby="b-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="b-t">What I believe</h2>
      <div class="prose">
        <p>I believe every person is unique and carries a dignity that is given. It cannot be earned, and so it cannot be lost.</p>
        <p>I believe a good life is a devoted one: humbly in the service of the highest good. It is there, in the serving, that love shows its truth. Saint Paul calls it patient and kind (1 Corinthians 13:4). That sounds gentle, until you try it on an ordinary Tuesday.</p>
      </div>
    </section>

    <section class="sec" aria-labelledby="v-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="v-t">Mission, vision and values</h2>
      <div class="panel">
        <p class="eyebrow">Mission</p>
        <p class="lede">I help people examine their conscience and turn virtue into habit, so that they can live a life of value and joy, in humble and loving service to the highest good of all.</p>
        <p class="eyebrow">Vision</p>
        <p class="lede">To create coaching programmes, books, apps and products that further people&rsquo;s wellbeing, by anchoring their identity in the truth of love.</p>
      </div>
      <dl class="terms">
        <dt>Human dignity</dt><dd>Every person has a worth that is given, not earned, and that no circumstance can remove.</dd>
        <dt>Charity</dt><dd>Love that acts for the good of another is the measure of everything I make. Charity is the crown of life.</dd>
        <dt>Truth</dt><dd>I begin with honest self-examination and I tell people the truth with gentleness.</dd>
        <dt>Integral development</dt><dd>I serve the whole person: body, mind, heart, home, work and spirit.</dd>
        <dt>Solidarity with the poor</dt><dd>My work is not complete unless it reaches those who have least.</dd>
        <dt>Humility</dt><dd>I am being perfected, not perfect. I serve one person at a time and begin again as often as needed.</dd>
        <dt>Beauty</dt><dd>What I make should be worthy of the people it serves, because beauty awakens the desire for the good.</dd>
      </dl>
    </section>

{contact("Write to me.")}"""


# ───────────────────────── Nederlands ─────────────────────────
ABONNEER = f"mailto:{EMAIL}?subject=Aanmelden%20voor%20De%20Brief"

NL_HOME = f"""    <section class="crest" aria-labelledby="h-t">
      <p class="eyebrow">Amsterdam &middot; coaching, fotografie, en dingen die met de hand en met code zijn gemaakt</p>
      <h1 class="display" id="h-t">Liefdadigheid is de <em>kroon</em> van het leven.</h1>
      <p class="lede">L&rsquo;arte dell&rsquo;amore is een klein huis met een grote hoop: dat je je leven als &eacute;&eacute;n geheel mag zien, en het leert besteden aan de liefde. Ik leer dat zelf ook nog, en daarom staat de deur open.</p>
    </section>

    <section class="sec" aria-labelledby="m-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">Missie</p>
      <h2 class="h2" id="m-t">Het hele leven richten op de liefde.</h2>
      <p class="lede">Ik help mensen hun geweten te onderzoeken en deugd tot gewoonte te maken, om een waardevol en vreugdevol leven te leiden, in nederige en liefdevolle dienstbaarheid aan het hoogste goed van allen.</p>
      <p class="eyebrow">Visie</p>
      <p class="lede">Coachingprogramma&rsquo;s, boeken, applicaties en producten cre&euml;ren die het welzijn van mensen bevorderen, door hun identiteit te verankeren in de waarheid van de liefde.</p>
      <p class="small"><a href="about.html#v-t">Lees mijn zeven waarden</a></p>
    </section>

    <section class="sec" aria-labelledby="i-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">Het huis</p>
      <h2 class="h2" id="i-t">Zeven kamers, &eacute;&eacute;n deur.</h2>
      <ol class="index">
        <li><span class="n">i</span><a class="t" href="{APP}" rel="noopener">Illuminated Life</a><span class="state open">Open</span><span class="d">Een leefregel over acht velden, genummerd van 0 tot 7, met de ziel in het midden. Geen streaks, geen punten; de heiligen redden het ook zonder ranglijst. (De app is in het Engels.)</span></li>
        <li><span class="n">ii</span><a class="t" href="coaching.html">Gezondheids- en leefstijlcoaching</a><span class="state open">Open</span><span class="d">E&eacute;n op &eacute;&eacute;n, online of in Amsterdam. Mijn programma van 24 weken, <a href="coaching.html#programme">Virtue Made Habit</a>, of losse sessies voor &euro;95.</span></li>
        <li><span class="n">iii</span><a class="t" href="photography.html">Fotografie</a><span class="state open">Open</span><span class="d">Bruiloften, verlovingen, gezinnen en portretten. Vanaf &euro;195.</span></li>
        <li><span class="n">iv</span><a class="t" href="letter.html">De Brief</a><span class="state open">Gratis</span><span class="d">Eens per week: iets voor het lichaam, iets voor de geest, een verhaal voor de ziel.</span></li>
        <li><span class="n">v</span><a class="t" href="atelier.html#digital">Digitale producten</a><span class="state">In de maak</span><span class="d">Catholic Healing Arts.</span></li>
        <li><span class="n">vi</span><a class="t" href="atelier.html#gifts">Kleding en kunstprints</a><span class="state open">Open</span><span class="d">Illuminated Heart: ethisch en duurzaam geproduceerde kleding. Kunstprints in een fijne gouden lijn zijn in de maak.</span></li>
        <li><span class="n">vii</span><a class="t" href="atelier.html#apps">Apps</a><span class="state">In de maak</span><span class="d">Global Holy Rosary, Beatitude, Eternal Camino.</span></li>
      </ol>
    </section>

{guide("nl")}

{contact("Begin met een gesprek.", "nl")}"""

NL_COACHING = f"""    <section class="sec" aria-labelledby="h-t">
      <p class="eyebrow">Gezondheids- en leefstijlcoaching</p>
      <h1 class="display" id="h-t">Je hele leven, <em>op orde</em>.</h1>
      <p class="lede">De meeste mensen hebben niet meer informatie nodig over slaap, eten of bewegen. Ze hebben iemand nodig die geduldig en eerlijk is en aan hun kant staat, terwijl zij &eacute;&eacute;n ding veranderen. Dat is het hele werk, en het is mooi werk.</p>
    </section>

{programme("nl")}

    <section class="sec" aria-labelledby="w-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="w-t">Hoe ik werk</h2>
      <ol class="steps">
        <li><b>Begin bij jezelf</b><span>Je vult hieronder de <a href="#intake">korte intake</a> in: acht zinnen, vijf minuten. Je ziet meteen waar je staat, en ik weet wat je nodig hebt voordat we elkaar spreken.</span></li>
        <li><b>Een eerste gesprek</b><span>Gratis en vrijblijvend. Jij vertelt waar je staat en waar je op hoopt. Ik zeg eerlijk of ik je kan helpen, en zo niet, wie wel.</span></li>
        <li><b>Het hele plaatje</b><span>Samen kijken we naar je leven zoals het werkelijk is: slaap, eten, beweging, werk, de mensen van wie je houdt, rust, en gebed als dat bij je leven hoort. Zonder oordeel, en met veel dankbaarheid voor wat er al is.</span></li>
        <li><b>E&eacute;n veld tegelijk</b><span>We kiezen de ene verandering die de andere meetrekt, en maken haar klein genoeg om ook je zwaarste week te doorstaan. Klein is niet bescheiden. Klein is wat blijft.</span></li>
        <li><b>Gewoonten die blijven</b><span>We spreken elkaar regelmatig, stellen bij wat niet werkte, vieren wat wel werkte, en bouwen door tot de gewoonte mij niet meer nodig heeft. Dat is de dag waarop ik het gelukkigst ben.</span></li>
      </ol>
    </section>

{intake("nl")}

    <section class="sec" aria-labelledby="f-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="f-t">Tarieven</h2>
      <dl class="terms">
        <dt>Kennismaking</dt><dd>Gratis. 20 minuten voor losse sessies, 50 minuten voor het programma. Samen ontdekken jij en ik of het klikt.</dd>
        <dt>Losse sessie</dt><dd><b>&euro;95</b> &middot; 60 minuten, online of in Amsterdam.</dd>
        <dt>Virtue Made Habit</dt><dd><b>&euro;750</b> &middot; 24 weken, tien sessies van 50 minuten. Je leest er <a href="#programme">hierboven</a> alles over.</dd>
      </dl>
      <p class="small">Tarieven zijn het volledige bedrag dat je betaalt, inclusief eventuele btw.</p>
      <p class="small">Is het tarief het enige wat tussen jou en hulp in staat? Schrijf me toch. Dan zoek ik met je naar een oplossing.</p>
    </section>

    <section class="sec" aria-labelledby="p-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="p-t">Praktisch</h2>
      <dl class="terms">
        <dt>Waar</dt><dd>Online, of persoonlijk in Amsterdam.</dd>
        <dt>Talen</dt><dd>Nederlands en Engels.</dd>
        <dt>Coach</dt><dd>Wietske, gecertificeerd holistisch gezondheidscoach (Institute for Integrative Nutrition), bezig met een bachelor Psychologie.</dd>
      </dl>
      <p class="small">Coaching ondersteunt een gezonde leefstijl. Ik stel geen diagnoses, behandel geen ziekten en vervang je arts, di&euml;tist of therapeut niet. Ook is het geen geestelijke begeleiding of biecht.</p>
    </section>

{contact("Vertel me waar je staat.", "nl")}"""

NL_PHOTO = f"""    <section class="sec" aria-labelledby="h-t">
      <p class="eyebrow">Fotografie</p>
      <h1 class="display" id="h-t">Schoonheid vastleggen met de <em>kunst</em> van de fotografie.</h1>
      <p class="lede">Ik word blij van mensen zoals ze werkelijk zijn: de lach die net iets te hard is, de traan die niemand had gepland, de opa die in slaap valt tijdens de speeches. Ieder mens is uniek, en ik vind het een voorrecht om de liefde tussen mensen vast te leggen. Ik werk rustig, met natuurlijk licht, en poseren hoeft niet. Lachen mag altijd.</p>
    </section>

    <section class="sec" aria-labelledby="g-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="g-t">Portfolio</h2>
      <div class="mounts">
        <div class="mount wide"><img src="../assets/photos/bruiloft-01-basiliek.jpg" alt="Een bruidspaar dat elkaar omhelst op de treden voor een lichte stenen basiliek." width="1800" height="1200"></div>
        <div class="mount"><img src="../assets/photos/bruiloft-02-bruid.jpg" alt="Een bruid en profil, met sluier, naast een klein schilderij in een gouden lijst." width="1200" height="1500" loading="lazy"></div>
        <div class="mount"><img src="../assets/photos/bruiloft-03-bibliotheek.jpg" alt="Een bruidspaar dat samen lacht voor een wand vol boeken." width="1200" height="1500" loading="lazy"></div>
        <div class="mount"><img src="../assets/photos/bruiloft-04-sluier.jpg" alt="Een bruidegom kust zijn lachende bruid op de wang, samen onder haar sluier." width="1200" height="1500" loading="lazy"></div>
        <div class="mount"><img src="../assets/photos/bruiloft-05-regen.jpg" alt="Een bruidspaar dat wegloopt onder doorzichtige paraplu&rsquo;s over natte kasseien." width="1200" height="1500" loading="lazy"></div>
        <div class="mount wide"><img src="../assets/photos/bruiloft-08-raam.jpg" alt="Een bruid van achteren gezien, bij een hoog raam." width="1800" height="1200" loading="lazy"></div>
        <div class="mount"><img src="../assets/photos/bruiloft-06-boeket.jpg" alt="Een bruid die haar boeket omhooghoudt in een zijkapel, de bruidegom naast haar." width="1200" height="1500" loading="lazy"></div>
        <div class="mount"><img src="../assets/photos/bruiloft-07-gevel.jpg" alt="Een klein bruidspaar dat danst voor de hoge gevel van een basiliek." width="1200" height="1500" loading="lazy"></div>
        <div class="mount"><img src="../assets/photos/bruiloft-09-ringen.jpg" alt="Twee handen over elkaar, elk met een gouden trouwring." width="1200" height="1500" loading="lazy"></div>
        <div class="mount"><img src="../assets/photos/bruiloft-10-schoenen.jpg" alt="Een bruid met een paar rode schoenen in de hand, naast haar witte jurk." width="1200" height="1500" loading="lazy"></div>
        <div class="mount wide"><img src="../assets/photos/bruiloft-b1-kerkzaal.jpg" alt="Een bruid en bruidegom aan weerszijden van een kerkgalerij, met een koperen kroonluchter ertussen." width="1728" height="1152" loading="lazy"></div>
        <div class="mount"><img src="../assets/photos/bruiloft-b2-kerkje.jpg" alt="Een bruidspaar, klein naast een bakstenen kerk onder een blauwe lucht." width="1152" height="1440" loading="lazy"></div>
        <div class="mount"><img src="../assets/photos/bruiloft-b3-bloemen.jpg" alt="Een bruidspaar dat elkaar toelacht achter een zee van wilde bloemen." width="1152" height="1440" loading="lazy"></div>
        <div class="mount"><img src="../assets/photos/bruiloft-b4-raam.jpg" alt="Een bruid met een kleurig boeket die opkijkt naar een hoog raam." width="1152" height="1440" loading="lazy"></div>
        <div class="mount"><img src="../assets/photos/bruiloft-b5-tuin.jpg" alt="Een bruidspaar dat door een herfsttuin loopt, haar sluier in de wind." width="1152" height="1440" loading="lazy"></div>
        <div class="mount wide"><img src="../assets/photos/bruiloft-c1-altaar.jpg" alt="Een bruidspaar geknield voor een verguld altaarstuk." width="1785" height="1190" loading="lazy"></div>
        <div class="mount"><img src="../assets/photos/bruiloft-c2-sluier.jpg" alt="Een bruid met een kanten mantilla die naar haar boeket kijkt." width="1152" height="1440" loading="lazy"></div>
        <div class="mount"><img src="../assets/photos/bruiloft-c3-spiegel.jpg" alt="Een bruid die haar lippenstift opdoet voor een spiegel." width="1152" height="1440" loading="lazy"></div>
        <div class="mount"><img src="../assets/photos/bruiloft-c4-boeket.jpg" alt="Handen die het lint van een wit bruidsboeket strikken." width="1152" height="1440" loading="lazy"></div>
        <div class="mount"><img src="../assets/photos/bruiloft-c5-deur.jpg" alt="Een bruidspaar dat samen lacht bij een kerkdeur." width="1191" height="1489" loading="lazy"></div>
      </div>
      <p class="small">Uit drie bruiloften. Verlovingen, gezinnen en portretten volgen.</p>
    </section>

    <section class="sec" aria-labelledby="s-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="s-t">Wat ik fotografeer, en wat het kost</h2>
      <dl class="terms">
        <dt>Bruiloften</dt><dd><b>&euro;1.950</b> &middot; Ik ben de hele dag bij jullie, van de zenuwen bij het aankleden tot de laatste dans. Daarna ontvangen jullie de volledige bewerkte galerij.</dd>
        <dt>Verlovingsreportages</dt><dd><b>&euro;295</b> &middot; Een uur of twee op een plek waar jullie graag zijn. We leren elkaar kennen, jullie wennen aan de camera, en meestal wordt er vooral veel gelachen.</dd>
        <dt>Gezinnen</dt><dd><b>&euro;325</b> &middot; Thuis of buiten, ook tijdens de zwangerschap of met een pasgeboren baby. Kinderen hoeven niet stil te zitten. Rennen, gekke bekken en modderlaarzen zijn van harte welkom.</dd>
        <dt>Portretten</dt><dd><b>&euro;195</b> &middot; Een portret waarin je jezelf herkent, op je best. Ik neem de tijd, en na een paar minuten vergeet je dat de camera er is.</dd>
        <dt>Zakelijke portretten</dt><dd><b>&euro;195</b> &middot; Professionele foto&rsquo;s voor je werk of website, waarop je eruitziet als jezelf en niet als je pasfoto.</dd>
      </dl>
      <p class="small">Prijzen in euro&rsquo;s, inclusief btw. Reiskosten binnen Amsterdam zijn inbegrepen; daarbuiten spreek ik ze vooraf met je af.</p>
    </section>

    <section class="sec" id="business" aria-labelledby="z-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">Voor zzp&rsquo;ers en ondernemers</p>
      <h2 class="h2" id="z-t">Een portret voor je werk</h2>
      <p class="lede">Mensen kiezen eerst voor een mens, en dan pas voor een dienst. Een goed portret laat zien wie er achter het werk staat.</p>
      <div class="prose">
        <p>Ik kom naar de plek waar je werkt of waar je je thuis voelt: je atelier, je praktijk, een caf&eacute;, buiten. Geen studio en geen vaste achtergrond, wel natuurlijk licht en de tijd om te wennen. Je ontvangt foto&rsquo;s voor je website, LinkedIn en je offertes waarop je jezelf herkent.</p>
      </div>
      <ol class="steps">
        <li><b>Je schrijft me</b><span>Vertel in een paar zinnen wat je doet en waar je de foto&rsquo;s voor nodig hebt.</span></li>
        <li><b>We stemmen af</b><span>Samen kiezen we de plek en het moment, en je krijgt mijn stylingadvies: wat je draagt, en welke kleuren bij je werk passen.</span></li>
        <li><b>De shoot</b><span>Ik werk met natuurlijk licht en zonder poseren. De eerste tien minuten zijn om aan de camera te wennen; daarna gaat het vanzelf.</span></li>
        <li><b>Je foto&rsquo;s</b><span>Binnen &eacute;&eacute;n week ontvang je een selectie bewerkte foto&rsquo;s, klaar voor je website en sociale media.</span></li>
      </ol>
      <dl class="terms">
        <dt>Zakelijk portret</dt><dd><b>&euro;195</b> &middot; E&eacute;n persoon, op locatie in Amsterdam.</dd>
        <dt>Stylingadvies</dt><dd>Inbegrepen. V&oacute;&oacute;r de shoot help ik je kiezen wat je draagt en waar, zodat de foto&rsquo;s bij jou en je werk passen.</dd>
        <dt>Levering</dt><dd>Je bewerkte foto&rsquo;s binnen &eacute;&eacute;n week.</dd>
        <dt>Goed doel</dt><dd>Tien procent van wat je betaalt gaat naar <a href="{FOPG}" rel="noopener">Family of Pure Grace</a>, een thuis voor weeskinderen in Bugiri, Oeganda.</dd>
        <dt>Duo&rsquo;s en teams</dt><dd>Op aanvraag. Schrijf me met hoeveel jullie zijn.</dd>
      </dl>
    </section>

{testimonials("nl")}{contact("Vertel me over jullie dag.", "nl")}"""

NL_ATELIER = f"""    <section class="sec" aria-labelledby="h-t">
      <p class="eyebrow">Atelier</p>
      <h1 class="display" id="h-t">Met liefde gemaakt, om orde te scheppen, <em>zodat je in vrede kunt liefhebben</em>.</h1>
      <p class="lede">Hulpmiddelen, prints en geschenken uit hetzelfde huis. Twee ervan zijn nu open. De rest is in de maak, en dat zeg ik liever dan dat ik doe alsof.</p>
    </section>

    <section class="sec" aria-labelledby="il-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">Open &middot; gratis</p>
      <h2 class="h2" id="il-t">Illuminated Life</h2>
      <div class="prose">
        <p>E&eacute;n Meester vertrouwt &eacute;&eacute;n rentmeester acht velden toe, genummerd van 0 tot 7. Ziel en heiligheid staat in het midden; de andere zeven liggen in drie ringen: Persoon, Huishouden en Wereld. Je verzorgt &eacute;&eacute;n veld tegelijk, ongeveer negentig dagen lang.</p>
        <p>De app bewaart je leefregel, je dagboek en het kerkelijk jaar, en kan je leefregel in je eigen agenda zetten. Ze geeft je nooit een score, een gemiste dag blijft gewoon ongemarkeerd, en alles blijft op je eigen toestel: geen account, geen tracking.</p>
        <p>Erbij hoort het boek <i>Illuminated: The Image of God, Embodied</i>. App en boek zijn in het Engels.</p>
      </div>
      <div class="row"><a class="btn" href="{APP}" rel="noopener">Open Illuminated Life</a></div>
      <dl class="terms">
        <dt>Op je computer</dt><dd>Open de app in Chrome of Edge en kies het installatie-icoon in de adresbalk. In Safari op een Mac kies je Archief en dan Zet in Dock. Daarna opent de app in een eigen venster, net als elk ander programma.</dd>
        <dt>Op je telefoon</dt><dd>Open de app in je browser, kies Deel of het menu, en dan Zet op beginscherm.</dd>
      </dl>
    </section>

    <section class="sec" id="digital" aria-labelledby="d-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">In de maak</p>
      <h2 class="h2" id="d-t">Digitale producten</h2>
      <dl class="terms">
        <dt>Catholic Healing Arts</dt><dd>Meer volgt.</dd>
      </dl>
    </section>

    <section class="sec" id="apps" aria-labelledby="a-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">In de maak</p>
      <h2 class="h2" id="a-t">Apps</h2>
      <dl class="terms">
        <dt>Global Holy Rosary</dt><dd>Bid de rozenkrans voor elk land in zijn eigen taal en zie de wereldkaart goud kleuren.</dd>
        <dt>Beatitude</dt><dd>Een katholieke sociale app die liefde beloont in plaats van populariteit. Een ongebruikelijk verdienmodel, dat geef ik toe.</dd>
        <dt>Eternal Camino</dt><dd>Een reisgezel met een pagina voor elk van de 197 landen. Kleur op de wereldkaart in waar je bent geweest, reken ter plekke valuta om en zie welke stekker je nodig hebt. Tweeëndertig landen hebben al een volledige gids: hoogtepunten, zinnen in de plaatselijke taal, cultuur en gebruiken. Een tiende van wat de app verdient, is bestemd voor humanitair werk.</dd>
      </dl>
    </section>

    <section class="sec" id="prints" aria-labelledby="pr-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">In de maak</p>
      <h2 class="h2" id="pr-t">Kunstprints</h2>
      <p class="prose">Tekeningen in een fijne gouden lijn op natuurlijk papier.</p>
    </section>

    <section class="sec" id="gifts" aria-labelledby="gf-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">Open</p>
      <h2 class="h2" id="gf-t">Illuminated Heart</h2>
      <div class="prose">
        <p>Ethisch en duurzaam geproduceerde kleding, op bestelling gedrukt, zodat er niets wordt gemaakt wat niemand wil. De opbrengst helpt het huis van Family of Pure Grace in Bugiri, Oeganda, te bouwen.</p>
        <p class="small">De winkel draait bij Teemill, dat elke bestelling drukt en verstuurt. De winkel is in het Engels en de prijzen staan in Britse ponden.</p>
      </div>
      <div class="row"><a class="btn" href="https://illuminated-heart.teemill.com/" rel="noopener">Naar de winkel</a><a href="https://illuminated-heart.teemill.com/collection/all-clothing-men/" rel="noopener">Heren</a><a href="https://illuminated-heart.teemill.com/men-woman-collection-landing-page/" rel="noopener">Dames</a><a href="https://illuminated-heart.teemill.com/collection/children/" rel="noopener">Kinderen</a></div>
    </section>

{contact("Vraag me om een seintje zodra er iets opengaat.", "nl")}"""

NL_LETTER = f"""    <section class="sec" aria-labelledby="h-t">
      <p class="eyebrow">De Brief &middot; wekelijks &middot; gratis</p>
      <h1 class="display" id="h-t">E&eacute;n brief per week, voor <em>heel</em> de mens.</h1>
      <p class="lede">Kort genoeg voor bij &eacute;&eacute;n kop koffie. Drie delen, elke week, voor lichaam, geest en ziel. De Brief is voorlopig in het Engels.</p>
    </section>

    <section class="sec" aria-labelledby="w-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="w-t">Wat je ontvangt</h2>
      <ol class="steps">
        <li><b>Het lichaam</b><span>E&eacute;n gewoonte uit de wereld van het biohacken, eerlijk bekeken: wat het bewijs laat zien, wat hype is, en wat je grootmoeder allang wist.</span></li>
        <li><b>De geest</b><span>Een korte overweging uit de katholieke theologie van gezondheid en bloei. Het lichaam als gave, rust als gehoorzaamheid, en waarom heiligheid en welzijn vrienden zijn.</span></li>
        <li><b>Het verhaal</b><span>E&eacute;n Bijbelverhaal gelezen met de blik van een psycholoog, uit de boeken die ik schrijf. De Schrift leest ons al heel lang.</span></li>
      </ol>
    </section>

    <section class="sec" aria-labelledby="s-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="s-t">Aanmelden</h2>
      <div class="panel">
        <p class="lede">Stuur &eacute;&eacute;n e-mail met het woord <i>Aanmelden</i>, en je staat op de lijst.</p>
        <p class="addr">{EMAIL}</p>
        <div class="row"><a class="btn" href="{ABONNEER}">Aanmelden per e-mail</a></div>
        <p class="small">Ik bewaar je e-mailadres en verder niets, en gebruik het alleen voor deze brief. Stoppen? Antwoord <i>stop</i> op een willekeurige brief. Geen trucs, en ik verkoop geen adressen.</p>
      </div>
      <p class="small">De Brief deelt idee&euml;n voor gezond leven en is geen medisch advies. Overleg met je arts voordat je iets verandert aan behandeling, vasten of supplementen.</p>
    </section>

{contact("Of zeg gewoon gedag.", "nl")}"""

NL_ABOUT = f"""    <section class="sec" aria-labelledby="h-t">
      <p class="eyebrow">Over mij</p>
      <h1 class="display" id="h-t">De kunst van de <em>liefde</em>, in de praktijk.</h1>
      <p class="lede">Welkom. Ik ben Wietske: gezondheids- en leefstijlcoach, fotograaf en een avontuurlijke, levenslange leerling van de wetenschap van de psychologie, de theologie en de filosofie. Ik zie het leven als een pelgrimage die ons uitnodigt volmaakt te worden in de wijze waarheid van de liefde, die structuur, orde en harmonie schept.</p>
      <figure class="portrait"><img src="../assets/wietske-3.webp" width="900" height="1125" alt="Wietske, in een cr&egrave;mekleurige gehaakte trui met witte bloemoorbellen, tegen een lichtblauwe achtergrond."></figure>
    </section>

    <section class="sec" aria-labelledby="l-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">Een leven in beweging</p>
      <h2 class="h2" id="l-t">Achtenvijftig landen, en nog altijd lerende.</h2>
      <div class="prose">
        <p>Ik heb het voorrecht gehad om in 58 verschillende landen te reizen, te werken en te studeren. Dit prachtige avontuur heeft me diep aan het denken gezet. Waarom bestaat er zoveel onrecht in de wereld? Wat is goed? Wat is kwaad? Wat betekent het om een goed mens te zijn en een waardevol leven te leiden? Hoe definieer je goed? Waarom heb ik de gewoonten en gebruiken die ik heb?</p>
        <p>E&eacute;n universele behoefte die ik heb waargenomen, is het verlangen van ieder mens om geliefd te zijn en lief te hebben, door ergens bij te horen en iets van waarde bij te dragen.</p>
        <p>Ik houd er enorm van om te bewegen. Ik ben skilerares, en ik houd van de sporten die je hele aandacht vragen: kitesurfen, ballet, surfen en hardlopen. De zee en de berg zijn uitstekende leermeesters in nederigheid; ze geven geen punten voor inzet. Ze leerden mij wat ik nu doorgeef: het lichaam is een gave om in te wonen, en moed is een gewoonte.</p>
      </div>
    </section>

    <section class="sec" aria-labelledby="w-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">Werk en studie</p>
      <h2 class="h2" id="w-t">Het wonderlijke geschenk van familie, dat we vaak als vanzelfsprekend beschouwen.</h2>
      <div class="prose">
        <p>Door de jaren heen heb ik voor meer dan 35 gezinnen gewerkt, veelal vooraanstaande. Binnen een huishouden leer je hoe een leven werkelijk loopt: zijn ritmes, zijn spanningen, en de stille dingen die het bijeenhouden. Ik heb geleerd dat elk huisje zijn kruisje heeft, en dat een gezin slaagt dankzij een goede dosis humor, vergeving en liefdevolle genade. We maken allemaal fouten; we kunnen ervan leren of ons eraan ergeren. De gezinnen die voor het eerste kiezen, groeien in vriendschap, en daarin wordt schoonheid zichtbaar. Je leert er ook discretie, en dat is liefde met de mond dicht.</p>
      </div>
      <dl class="terms">
        <dt>Coaching</dt><dd>Gecertificeerd holistisch gezondheidscoach (Institute for Integrative Nutrition).</dd>
        <dt>Studie</dt><dd>Bachelor Psychologie, nog bezig.</dd>
        <dt>Fotografie</dt><dd>Bruiloften, gezinnen en portretten.</dd>
        <dt>Bergen</dt><dd>Skilerares.</dd>
        <dt>Talen</dt><dd>Nederlands en Engels.</dd>
        <dt>Vrijwilligerswerk</dt><dd>Effet&aacute; Amsterdam, de Onze Lieve Vrouwekerk, Look Up Amsterdam en Family of Pure Grace.</dd>
        <dt>Gebouwd</dt><dd>Payag Experience, Siargao.</dd>
      </dl>
    </section>

    <section class="sec" aria-labelledby="f-t">
      <span class="rule" aria-hidden="true"></span>
      <p class="eyebrow">Liefdadigheid</p>
      <h2 class="h2" id="f-t">Family of Pure Grace</h2>
      <div class="panel">
        <p class="lede">Een thuis voor weeskinderen in Bugiri, Oeganda.</p>
        <div class="prose">
          <p>Family of Pure Grace geeft weeskinderen zorg, onderdak, eten en onderwijs. Ik help geld inzamelen om een huis te bouwen voor de 28 kinderen.</p>
          <p>Wil je hun graag rechtstreeks iets geven? <a href="{DONATE}" rel="noopener">Klik hier</a>. Giften gaan rechtstreeks naar Family of Pure Grace, via hun eigen pagina.</p>
        </div>
        <div class="row"><a class="btn" href="{DONATE}" rel="noopener">Doneer aan Family of Pure Grace</a><a href="{FOPG}" rel="noopener">Ontmoet de kinderen</a></div>
      </div>
    </section>

    <section class="sec" aria-labelledby="b-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="b-t">Wat ik geloof</h2>
      <div class="prose">
        <p>Ik geloof dat ieder mens uniek is en een waardigheid in zich draagt die gegeven is. Je kunt haar niet verdienen, en dus ook niet verliezen.</p>
        <p>Ik geloof dat een goed leven een toegewijd leven is: nederig in dienst van het hoogste goed. Juist daar, in het dienen, laat de liefde haar waarheid zien. Paulus noemt haar geduldig en vriendelijk (1 Korinti&euml;rs 13,4). Dat klinkt zacht, tot je het op een gewone dinsdag probeert.</p>
      </div>
    </section>

    <section class="sec" aria-labelledby="v-t">
      <span class="rule" aria-hidden="true"></span>
      <h2 class="h2" id="v-t">Missie, visie en waarden</h2>
      <div class="panel">
        <p class="eyebrow">Missie</p>
        <p class="lede">Ik help mensen hun geweten te onderzoeken en deugd tot gewoonte te maken, om een waardevol en vreugdevol leven te leiden, in nederige en liefdevolle dienstbaarheid aan het hoogste goed van allen.</p>
        <p class="eyebrow">Visie</p>
        <p class="lede">Coachingprogramma&rsquo;s, boeken, applicaties en producten cre&euml;ren die het welzijn van mensen bevorderen, door hun identiteit te verankeren in de waarheid van de liefde.</p>
      </div>
      <dl class="terms">
        <dt>Menselijke waardigheid</dt><dd>Ieder mens heeft een waarde die gegeven is, niet verdiend, en die geen omstandigheid kan wegnemen.</dd>
        <dt>Liefdadigheid</dt><dd>Liefde die het goede voor de ander doet, is de maat van alles wat ik maak. Liefdadigheid is de kroon van het leven.</dd>
        <dt>Waarheid</dt><dd>Ik begin met eerlijk zelfonderzoek en vertel mensen de waarheid, met zachtheid.</dd>
        <dt>Integrale ontwikkeling</dt><dd>Ik dien de hele mens: lichaam, geest, hart, huis, werk en ziel.</dd>
        <dt>Solidariteit met de armen</dt><dd>Mijn werk is niet af zolang het de mensen die het minst hebben niet bereikt.</dd>
        <dt>Nederigheid</dt><dd>Ik ben in wording, niet volmaakt. Ik dien &eacute;&eacute;n mens tegelijk en begin opnieuw zo vaak als nodig is.</dd>
        <dt>Schoonheid</dt><dd>Wat ik maak, moet de mensen voor wie het bedoeld is waardig zijn, want schoonheid wekt het verlangen naar het goede.</dd>
      </dl>
    </section>

{contact("Schrijf me.", "nl")}"""

PAGES = [
    ("index.html", "L'arte dell'amore", "Coaching, photography and tools for a life ordered to love. Amsterdam.", "L&rsquo;arte dell&rsquo;amore &nbsp;&middot;&nbsp; <b>Amsterdam</b>", HOME, "en"),
    ("coaching.html", "Coaching · L'arte dell'amore", "One-to-one health and lifestyle coaching, online or in Amsterdam: the 24-week programme Virtue Made Habit, or single sessions.", "Coaching &nbsp;&middot;&nbsp; <b>one to one</b>", COACHING, "en"),
    ("photography.html", "Photography · L'arte dell'amore", "Wedding, engagement, family and portrait photography from Amsterdam.", "Photography &nbsp;&middot;&nbsp; <b>natural light</b>", PHOTO, "en"),
    ("atelier.html", "Atelier · L'arte dell'amore", "Illuminated Life, digital products, apps, art prints and gifts.", "Atelier &nbsp;&middot;&nbsp; <b>made with love</b>", ATELIER, "en"),
    ("letter.html", "The Letter · L'arte dell'amore", "A free weekly letter for body, mind and soul.", "The Letter &nbsp;&middot;&nbsp; <b>weekly</b>", LETTER, "en"),
    ("about.html", "About · L'arte dell'amore", "Wietske, holistic health coach and photographer in Amsterdam.", "About &nbsp;&middot;&nbsp; <b>Wietske</b>", ABOUT, "en"),
    ("index.html", "L'arte dell'amore", "Coaching, fotografie en hulpmiddelen voor een leven gericht op liefde. Amsterdam.", "L&rsquo;arte dell&rsquo;amore &nbsp;&middot;&nbsp; <b>Amsterdam</b>", NL_HOME, "nl"),
    ("coaching.html", "Coaching · L'arte dell'amore", "Gezondheids- en leefstijlcoaching, één op één, online of in Amsterdam: het programma Virtue Made Habit van 24 weken, of losse sessies.", "Coaching &nbsp;&middot;&nbsp; <b>&eacute;&eacute;n op &eacute;&eacute;n</b>", NL_COACHING, "nl"),
    ("photography.html", "Fotografie · L'arte dell'amore", "Bruidsfotografie, verlovingsreportages, gezins- en portretfotografie vanuit Amsterdam.", "Fotografie &nbsp;&middot;&nbsp; <b>natuurlijk licht</b>", NL_PHOTO, "nl"),
    ("atelier.html", "Atelier · L'arte dell'amore", "Illuminated Life, digitale producten, apps, kunstprints en geschenken.", "Atelier &nbsp;&middot;&nbsp; <b>met liefde gemaakt</b>", NL_ATELIER, "nl"),
    ("letter.html", "De Brief · L'arte dell'amore", "Een gratis wekelijkse brief voor lichaam, geest en ziel.", "De Brief &nbsp;&middot;&nbsp; <b>wekelijks</b>", NL_LETTER, "nl"),
    ("about.html", "Over mij · L'arte dell'amore", "Wietske, holistisch gezondheidscoach en fotograaf in Amsterdam.", "Over mij &nbsp;&middot;&nbsp; <b>Wietske</b>", NL_ABOUT, "nl"),
]



def without_letter(home):
    """The home page with the Letter's room taken out and the rooms renumbered."""
    home = re.sub(r'\n *<li><span class="n">iv</span><a class="t" href="letter\.html">.*?</li>', "", home)
    for old, new in (("v", "iv"), ("vi", "v"), ("vii", "vi")):
        home = home.replace(f'<span class="n">{old}</span>', f'<span class="n">{new}</span>')
    return home.replace("Seven rooms", "Six rooms").replace("Zeven kamers", "Zes kamers")


(ROOT / "nl").mkdir(exist_ok=True)
for slug, title, desc, rail, body, lang in PAGES:
    out = ROOT / slug if lang == "en" else ROOT / "nl" / slug
    if not SHOW_LETTER:
        if slug == "letter.html":
            out.unlink(missing_ok=True)
            continue
        if slug == "index.html":
            body = without_letter(body)
    out.write_text(page(slug, title, desc, rail, body, lang), encoding="utf-8")

# A body-only copy of the home page with the stylesheet inlined, for previewing outside GitHub.
css = (ROOT / "css/site.css").read_text(encoding="utf-8").replace('url("../assets/', 'url("assets/')
home = (ROOT / "index.html").read_text(encoding="utf-8")
inner = re.search(r"<body>(.*)</body>", home, re.S).group(1)
(ROOT / "tools/preview.html").write_text(f"<title>L'arte dell'amore</title>\n<style>\n{css}\n</style>\n{inner}", encoding="utf-8")
print("built", len(PAGES), "pages")
