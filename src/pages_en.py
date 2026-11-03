"""English pages, part 1: navigation, form, home, projects, FAQ, contact, privacy, 404.
Same keys as pages_el*.py (the build stops if one language is missing a page)."""

AREA = "Attica, the islands and all of Greece"

NAV = [("rect", "Pools"), ("liner", "Membrane"), ("process", "How it works"), ("projects", "Projects"),
       ("faq", "Questions"), ("contact", "Contact")]

MENU = [
    ("Pool types", [("rect", "Rectangular family pool"), ("infinity", "Infinity / overflow"), ("mini", "Small pool"),
                    ("plunge", "Plunge pool"), ("slope", "Pool on a slope"), ("roof", "Rooftop pool"),
                    ("hotel", "Hotels & holiday rentals"), ("kids", "Family pool with shallow area"), ("swim", "Counter-current swimming"),
                    ("spa", "Spa & hydromassage"), ("renovation", "Old pool renovation"), ("islands", "Pools on the islands")]),
    ("Materials & equipment", [("steel", "Galvanised steel walls"), ("liner", "Haogenplast membrane"), ("filtration", "Filtration"),
                               ("pump", "Inverter pump"), ("heatpump", "Heat pump"), ("lighting", "RGB lighting"),
                               ("automation", "Automation & Wi-Fi"), ("cover", "Pool covers")]),
    ("Planning", [("budget", "What drives the cost"), ("permit", "Small-scale works permit"), ("location", "Where to put the pool"),
                  ("size", "Size & depth"), ("process", "Step by step"), ("dig", "Excavation & base"),
                  ("compare", "Prefab, fibreglass or concrete")]),
    ("After handover", [("opening", "Spring opening"), ("chemistry", "pH & chlorine"), ("warranty", "Warranty & service")]),
    ("Pisina Prokat", [("projects", "Projects"), ("faq", "Questions"), ("contact", "Contact")]),
]

FORM = dict(eb="Free survey", h="Tell us where you want the pool. We will do the measuring.",
            card="Ask for a written quote",
            p="Leave your name and phone number. The same technician who will visit your site calls you back, not a call centre.",
            perks=["You message or call us", "We visit, measure and take photos", "You get a written costing, line by line"],
            name="Full name", phone="Mobile or landline", area="Area / island", type="Interested in",
            opts=["New pool", "Infinity / overflow", "Small or plunge pool", "Spa with hydromassage", "Renovating an old pool", "I need advice first"],
            msg="A few words about the space", ph="e.g. garden 10 × 6 m, gentle slope, access from the road",
            send="Send the request", alt="Or send the same message by",
            note="Only our technician sees your details.", privt="Personal data")


def _home(p, B):
    L = lambda k: B.path_of("en", k)  # noqa: E731
    pc = lambda n, s="(min-width: 1000px) 30vw, 100vw": B.pic(n, "en", s, zoom=False)  # noqa: E731
    tiles = [("rect", "pisina-me-gkazon-kai-xylo", "Rectangular family pool", "The classic garden pool, with steps across its full width."),
             ("infinity", "infinity-pisina-thea-chorio", "Infinity / overflow", "Water level with the paving, for plots with a view."),
             ("mini", "mikri-pisina-aulis-thea-kolpos", "Small pool", "For courtyards and back gardens of a few square metres."),
             ("slope", "ypsomeni-pisina-pagkos-maxilaria", "On a sloping plot", "Half in the ground, half out, with a bench to sit on."),
             ("spa", "spa-pisina-kalamoti-pergola-limnos", "Spa & hydromassage", "Warm water and massage jets, all year round."),
             ("renovation", "membrani-gkri-meta-tin-kollisi", "Renovation", "An old concrete pool? We reline it with a new membrane.")]
    cards = "".join('<a class="tile" href="%s">%s<span class="tile-t"><b>%s</b><small>%s</small><i>Read more →</i></span></a>' % (L(k), pc(n), t, s) for k, n, t, s in tiles)
    places = "".join("<span>%s</span>" % x for x in ["Limnos", "Mykonos", "Rhodes", "Corfu", "Salamina", "Oropos", "Trikala", "Kallithea", "Northern Athens"] * 2)
    sw = B.gallery(["haogenplast-white-deigma", "haogenplast-sand-deigma", "haogenplast-navy-blue-deigma", "haogenplast-black-deigma"], "en", "gal sw")
    return """<section class="hero" id="prosfora">
 <div class="hero-bg">{hero}</div>
 <div class="w hero-in">
  <div>
   <p class="kick">Pisina Prokat - Spartakos · {area}</p>
   <h1>A permanent prefab pool, <em>filled with water in a few weeks</em></h1>
   <p class="lead">Factory-made galvanised steel walls, a Haogenplast membrane with a ten-year warranty and one crew that does the whole job, from the first measurement to the first swim.</p>
   <ul class="ticks"><li>Site visit and written costing at no charge</li><li>Pools up to 50 m² under the small-scale works permit</li><li>Projects in Attica, the Cyclades, Dodecanese, Ionian and North Aegean</li></ul>
   <p class="hero-note">Prefer to talk? <a href="tel:+302121048320">+30 212 104 8320</a> or WhatsApp <a href="https://wa.me/{wa}">+30 693 650 5824</a></p>
  </div>
  {card}
 </div>
 <p class="hero-cap">{hero_cap}</p>
</section>
{trust}
<div class="places" aria-label="Places where we have built pools"><div class="places-t">{places}</div></div>
<section class="band"><div class="w"><div class="bh"><div><p class="kick">What we build</p><h2>One construction method, many pool shapes</h2></div><a class="more" href="{hotel}">Pools for hotels →</a></div>
<div class="tiles">{cards}</div></div></section>
<section class="band band-mint"><div class="w two">
 <div><p class="kick">Why prefab</p><h2>A pool assembled like precision engineering, not poured like a building</h2>
  <p>A concrete pool is built on site: formwork, rebar, concrete, days of curing and waterproofing at the end. Our pools have walls that are cut and folded in a factory. On site they are bolted together, levelled and tied into a concrete ring at the base. Watertightness does not depend on render, but on a welded PVC membrane.</p>
  <ul class="ticks"><li>Fewer days with crews at your house</li><li>Very little rubble and fewer lorries in the street</li><li>When the years go by, only the membrane is replaced</li></ul>
  <p><a class="more" href="{compare}">Compared with fibreglass and concrete →</a></p></div>
 <div class="mosaic">{m1}{m2}{m3}</div>
</div></section>
<section class="band band-pine"><div class="w">
 <div class="bh"><div><p class="kick">How it works</p><h2>Five stops from the first call to the water</h2></div><a class="more" href="{process}">Step by step in detail →</a></div>
 <ol class="proc"><li><b>Talk</b>You send photos and tell us what you have in mind.</li><li><b>Visit</b>We measure levels, access and utilities.</li><li><b>Costing</b>In writing, with a drawing and every item listed.</li><li><b>Build</b>Dig, walls, pipework, membrane.</li><li><b>Handover</b>Filling, set-up and a walk-through of everything.</li></ol>
</div></section>
<section class="band"><div class="w two">
 <div>{liner_fig}</div>
 <div><p class="kick">Haogenplast membrane</p><h2>The colour of the water is a choice, not luck</h2>
  <p>The membrane is the only thing your eye sees under the water. White gives a bright turquoise, sand makes the pool look like a shallow beach, charcoal and black deepen it to emerald or almost a mirror. We bring samples to the visit so you can look at them in the light of your own garden.</p>
  <p><a class="more" href="{liner}">Membrane ranges and colours →</a></p></div>
</div>
<div class="w" style="margin-top:36px">{sw}</div></section>
{reviews}
<section class="band"><div class="w two">
 <div class="card"><p class="kick">Before you decide</p><h2>Guides that will save you from mistakes</h2>
  <ul class="ticks"><li><a href="{permit}">What paperwork a pool up to 50 m² needs</a></li><li><a href="{budget}">What raises and what lowers the cost</a></li><li><a href="{location}">Where on the plot the pool should go</a></li><li><a href="{size}">What size and depth to choose</a></li><li><a href="{heatpump}">How to swim from April</a></li><li><a href="{chemistry}">pH and chlorine without the stress</a></li></ul></div>
 <div><p class="kick">Projects</p><h2>A few of the pools we have handed over</h2>{gal}<p style="margin-top:18px"><a class="more" href="{erga}">All project photos →</a></p></div>
</div></section>
""".format(area="Attica & islands", wa=B.WA, card=B.form_card("en", "Free site visit & quote"),
           trust=B.trust("en"), reviews=B.reviews("en"), places=places, cards=cards, sw=sw,
           hero=B.pic("pisina-prokat-taratsa-thalassa-sourouro", "en", "100vw", eager=True, zoom=False),
           hero_cap=B.PHOTOS["pisina-prokat-taratsa-thalassa-sourouro"][1],
           m1=B.fig("chalyvdina-panels-sti-seira", "en", "(min-width: 1000px) 30vw, 100vw", "gfig"),
           m2=B.fig("lefki-membrani-prin-to-nero", "en", "(min-width: 1000px) 15vw, 50vw", "gfig"),
           m3=B.fig("lefki-membrani-tirkouaz-ilios", "en", "(min-width: 1000px) 15vw, 50vw", "gfig"),
           liner_fig=B.fig("membrani-mosaiko-gemisma", "en"),
           gal=B.gallery(["galazio-nero-petrinos-toichos-limnos", "infinity-pisina-skouri-membrani"], "en", "gal gal-2"),
           hotel=L("hotel"), compare=L("compare"), process=L("process"), liner=L("liner"), erga=L("projects"),
           permit=L("permit"), budget=L("budget"), location=L("location"), size=L("size"), heatpump=L("heatpump"), chemistry=L("chemistry"))


HOME = dict(path="/en/", title="Prefab swimming pools in Greece | Pisina Prokat - Spartakos",
            desc="Permanent prefab pools in galvanised steel with a Haogenplast membrane. Infinity, small pools, spa, renovation. Free site visit and a written quote.",
            h1="Prefab swimming pools", short="Home", hero="pisina-prokat-taratsa-thalassa-sourouro", body=_home, cls="home", form_id="prosfora-2",
            form_title="Let's look at your space together",
            faq=[("How soon will I have a pool?", "Work on site takes a few weeks, because the walls arrive ready-made and we do not wait for a whole concrete shell to cure. Before that comes the time for the paperwork. We put the schedule in the quote."),
                 ("Why are there no prices?", "Because two pools of the same size can cost very different amounts depending on the ground, access and equipment. We would rather give you a figure that holds, in writing, after the visit."),
                 ("Do you work on the islands?", "Yes. We have built pools on Limnos, Mykonos, Rhodes, Corfu and Salamina. The materials travel easily by ferry."),
                 ("What does the warranty cover?", "The Haogenplast membrane has a written ten-year warranty from the manufacturer. Equipment carries each brand's warranty, and we stand behind the construction.")],
            faq_title="Four questions we hear first")


def _projects(p, B):
    groups = [("Finished pools in gardens", ["galazio-nero-petrinos-toichos-limnos", "pisina-me-gkazon-kai-xylo", "pisina-deck-xaplostres-kipos",
                                             "skouro-nero-pisinas-deck", "anthraki-membrani-skalopatia-deck", "pisina-prokat-taratsa-thalassa-sourouro"]),
              ("Infinity, spa and above-ground pools", ["infinity-pisina-skouri-membrani", "infinity-pisina-thea-chorio", "spa-pisina-kalamoti-pergola-limnos",
                                                       "ypsomeni-pisina-pagkos-maxilaria", "ypsomeni-pisina-xylo-nychta", "schara-kanaliou-infinity-leptomereia"]),
              ("After sunset", ["pisina-limnos-nychterini-fotografia", "provoleis-led-nychta-pisina", "mosaiko-kai-deck-to-vrady"]),
              ("Construction from the inside", ["chalyvdina-panels-sti-seira", "panels-kai-solinoseis-ekskafi", "trigones-antiridies-panels",
                                                "pyzmenas-pisinas-etoimos", "skalopatia-gonia-prin-membrani", "skeletos-ypsomenis-pisinas-solines",
                                                "metalliko-kanali-yperxeilisis-ergo", "skimmer-se-chalyvdino-toichoma", "deck-se-kataskevi-mprosta-spiti"]),
              ("Membrane, steps, edges", ["membrani-gkri-meta-tin-kollisi", "skalopatia-lefki-membrani", "skalopatia-oloklira-plati",
                                          "membrani-mosaiko-gemisma", "proto-nero-membrani-bez", "akrofysio-epistrofis-nerou-pisina",
                                          "inox-skala-tria-skalopatia", "marmarino-cheilos-pisinas", "xylino-cheilos-pisinas-konta"])]
    out = """<section class="phero phero-plain"><div class="w phero-in">{crumbs}<p class="kick">Projects</p><h1>Photos of prefab pools we have built</h1>
<p class="lead">Real pools, not renders: from Limnos to Corfu, finished, lit at night and in the middle of construction. Tap any photo to see it large.</p>
<div class="cta"><a class="pill" href="#prosfora">I want a quote too<i aria-hidden="true">→</i></a><a class="pill pill-glass" href="https://wa.me/{wa}">{wai}WhatsApp</a></div></div></section>""".format(
        crumbs=B.crumbs(p), wa=B.WA, wai=B.WA_ICON)
    for i, (h, names) in enumerate(groups):
        out += '<section class="band%s"><div class="w"><h2>%s</h2>%s</div></section>' % (" band-mint" if i % 2 else "", h, B.gallery(names, "en"))
    out += B.trust("en") + B.reviews("en")
    return out


PAGES = {"home": HOME}

PAGES["projects"] = dict(
    slug="project-photos", short="Projects", title="Project photos: prefab pools | Pisina Prokat - Spartakos",
    desc="Photos of prefab pools we have built: Limnos, infinity pools, spa, above-ground pools, night lighting and the stages of construction.",
    h1="Projects", hero="mosaiko-kai-deck-to-vrady", body=_projects,
    rel=["infinity", "spa", "slope", "islands"])


def _faq(p, B):
    return """<section class="phero phero-plain"><div class="w phero-in">{crumbs}<p class="kick">Questions</p><h1>Questions about prefab pools, with straight answers</h1>
<p class="lead">What people ask us most often on the phone and at the first visit. If your question is not here, send it on WhatsApp.</p></div></section>""".format(crumbs=B.crumbs(p))


PAGES["faq"] = dict(
    slug="questions", short="Questions", title="Prefab pool questions and answers | Pisina Prokat - Spartakos",
    desc="Answers about prefab pools: durability, paperwork, build time, membrane, electricity, first fill, winter, warranty and how a pool is costed.",
    h1="Questions", hero="proto-nero-membrani-bez", body=_faq, faq_title="The questions",
    faq=[("What does “prefab pool” mean?", 'A permanent, in-ground pool with walls of galvanised steel made in a factory, sealed with a PVC membrane. It is not inflatable or portable. See <a href="/en/galvanised-steel-pool-walls/">the walls up close</a>.'),
         ("Does it last as long as a concrete pool?", "The walls never touch the pool water, because the membrane is in between, and galvanising protects them from the soil. The structure lasts for decades. The membrane has a ten-year warranty and usually lives longer."),
         ("Do I need a building permit?", 'For a water surface up to 50 m², a small-scale works approval is usually enough, filed by an engineer. More on the <a href="/en/small-scale-works-permit/">permit page</a>.'),
         ("How many days will the crew be at my house?", 'A few weeks, depending on size, ground and equipment. See <a href="/en/how-a-prefab-pool-is-built/">the process</a>.'),
         ("Can it be curved or free-form?", "The walls give straight lines and right angles. We build rectangular pools, L-shapes and pools with recesses for steps or benches. The membrane is cut to the exact shape."),
         ("How deep should it be?", 'For families we suggest 1.20 to 1.50 m. Shallower for plunge pools and spas. See <a href="/en/pool-size-and-depth/">size and depth</a>.'),
         ("Will my electricity bill go up a lot?", 'The main consumer is the pump. With an inverter pump running at low speed most of the time, consumption drops a lot. See <a href="/en/inverter-pool-pump/">inverter pump</a>.'),
         ("Where does the water for the first fill come from?", "From the mains, a borehole or a water tanker. Volume is length × width × average depth: a 7 × 3.5 m pool with an average depth of 1.35 m needs about 33 cubic metres."),
         ("Is it emptied in winter?", 'No. It stays full, with the level lowered, pipes protected and a cover on. In spring comes the <a href="/en/opening-the-pool-in-spring/">opening</a>.'),
         ("Do you build pools on the islands?", 'Yes, often. See <a href="/en/prefab-pools-greek-islands/">pools on the islands</a>.'),
         ("How do I find out the cost?", 'With a written quote after the visit. We do not give “from” prices. See <a href="/en/prefab-pool-cost/">what drives the cost</a>.'),
         ("Do you take on a pool someone else built?", 'Yes, for renovation with a new membrane, once we have seen the condition of the shell. See <a href="/en/old-pool-renovation/">renovation</a>.')],
    rel=["budget", "permit", "process", "warranty"])


def _contact(p, B):
    return """<section class="phero phero-plain"><div class="w phero-in">{crumbs}<p class="kick">Contact</p><h1>Contact Pisina Prokat - Spartakos</h1>
<p class="lead">The quickest way: two or three photos of the spot on WhatsApp or Viber, with the area and rough dimensions. We usually reply the same day.</p>
<div class="cta"><a class="pill" href="tel:{tel}">Call {phone}<i aria-hidden="true">→</i></a><a class="pill pill-glass" href="https://wa.me/{wa}">{wai}WhatsApp {mobile}</a></div></div></section>
<section class="band"><div class="w contact-g">
 <div class="card"><h2>How to reach us</h2><p><b>Landline:</b> <a href="tel:{tel}">{phone}</a><br><b>Mobile, WhatsApp, Viber:</b> <a href="https://wa.me/{wa}">{mobile}</a><br><b>Email:</b> <a href="mailto:{email}">{email}</a><br><b>Hours:</b> Monday to Saturday, 8:00–20:00</p>
 <p><b>Office:</b> {addr}</p><p>Pools are built at your own property, anywhere in the country.</p>
 <ul class="chips"><li>Athens & Attica</li><li>Salamina</li><li>Cyclades</li><li>Dodecanese</li><li>Ionian Islands</li><li>North Aegean</li><li>Thessaly</li></ul></div>
 <div><iframe class="map" title="Office map" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=SPARTAKOS%20PISINA%20%CE%9E%CE%B5%CE%BD%CE%BF%CF%86%CF%8E%CE%BD%CF%84%CE%BF%CF%82%20112%20%CE%9A%CE%B1%CE%BB%CE%BB%CE%B9%CE%B8%CE%AD%CE%B1&output=embed"></iframe>
 <p class="small"><a href="{maps}" rel="noopener">Open in Google Maps</a></p></div>
</div></section>""".format(crumbs=B.crumbs(p), tel=B.PHONE_TEL, phone=B.PHONE, wa=B.WA, wai=B.WA_ICON, mobile=B.MOBILE, email=B.EMAIL,
                           addr=B.ADDR["en"], maps=B.MAPS)


PAGES["contact"] = dict(
    slug="contact", short="Contact", title="Contact us about a prefab pool | Pisina Prokat - Spartakos",
    desc="Phone, WhatsApp, Viber and email for a prefab pool. Send photos of your space and book a free site visit with a written quote.",
    h1="Contact", hero="schara-kanaliou-infinity-leptomereia", body=_contact)


PAGES["privacy"] = dict(
    slug="privacy", short="Personal data", title="Personal data and photo use | Pisina Prokat - Spartakos",
    desc="What we do with the details you send through the quote form, and on what terms the photos on this website may be used.",
    h1="Personal data", hero="skeletos-ypsomenis-pisinas-solines", no_form=True,
    body="""<section class="phero phero-plain"><div class="w phero-in"><h1>Personal data and photos</h1></div></section>
<section class="band"><div class="w prose">
<h2>Who is responsible</h2><p>The website “Pisina Prokat - Spartakos” belongs to the business Spartakos Pools (Πισίνες Σπάρτακος), Xenofontos 112, 176 74 Kallithea, Greece, email pisina.gr@gmail.com.</p>
<h2>What we keep</h2><p>Only what you type into the form: name, phone, area, the type of pool and your message. It reaches our technician by email so they can reply to you. We do not sell it and we do not pass it to anyone else.</p>
<p>We do not use tracking cookies or advertising tools. Fonts are loaded from Google Fonts and the map from Google Maps, under their own terms.</p>
<p>To have your details deleted, just send an email to pisina.gr@gmail.com.</p>
<h2 id="photos">Photos</h2><p>Project photos belong to Spartakos Pools. You may share them with a link to this page. For any other use, ask for permission through the <a href="/en/contact/">contact page</a>. Photos marked “manufacturer photo” belong to Haogenplast and show its membrane ranges.</p>
</div></section>""")

NOT_FOUND = dict(title="Page not found | Pisina Prokat - Spartakos", desc="This address does not exist. Have a look at our prefab pools or ask for a written quote for your space.",
                 h1="Page not found", hero="lefki-membrani-tirkouaz-ilios",
                 body="""<section class="phero phero-plain"><div class="w phero-in"><h1>Page not found</h1><p class="lead">The address may have changed. Go to the {{k:home|home page}}, the {{k:projects|projects}} or ask for a quote below.</p></div></section>""")

from pages_en2 import PAGES as _P2  # noqa: E402
from pages_en3 import PAGES as _P3  # noqa: E402
PAGES.update(_P2)
PAGES.update(_P3)
