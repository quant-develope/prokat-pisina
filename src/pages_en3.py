"""English pages, part 3: materials and equipment, planning, care after handover (guide articles)."""


def A(**kw):
    kw.setdefault("article", True)
    return kw


PAGES = {}

# ---------------- materials & equipment ----------------
PAGES["steel"] = A(
    slug="galvanised-steel-pool-walls", short="Galvanised steel walls", kicker="The structure of the pool",
    title="Galvanised steel pool walls: how a prefab pool is built",
    desc="How the steel walls of a prefab pool are made: hot-dip galvanising, buttresses, concrete ring beam, resistance to soil. What makes the structure permanent.",
    h1="Galvanised steel: why a prefab pool is a permanent structure",
    lead="The most common mix-up is confusing a prefab pool with the portable pools sold in supermarkets. Ours stands on walls of hot-dip galvanised sheet steel, buried in the ground and built to last for decades.",
    hero="chalyvdina-panels-sti-seira",
    answer="Each wall section is a sheet of steel, folded and stiffened in the factory, with openings for skimmers and inlets in exact positions. Sections are bolted together, braced from outside with triangular buttresses and tied in at the base with a concrete ring.",
    secs=[
        ("Why galvanising", """<p>Bare steel rusts in damp soil. Hot-dip galvanising dips it in molten zinc, which forms a layer that slowly sacrifices itself instead of the steel. On top of that, the walls never touch the pool water: the {{k:liner|membrane}} sits in between.</p>"""),
        ("Buttresses: the hidden heroes", """<p>When the pool is full, the water pushes the walls outwards. When it is empty, the soil pushes them inwards. Triangular buttresses at regular intervals, anchored in concrete, keep the walls vertical in both cases.</p>{{ph:trigones-antiridies-panels}}"""),
        ("Factory accuracy", """<p>Because the walls are made by machine, the corners are square and the top edge is level. You can see it at the end: the membrane lies without wrinkles, the coping sits straight, and the water on an {{k:infinity|infinity}} edge spills evenly.</p>{{ph:skimmer-se-chalyvdino-toichoma}}"""),
        ("What about earthquakes?", """<p>Steel walls have a little elasticity, and the membrane does not crack the way rendered concrete can. In a country with earthquakes this is a practical advantage: a small ground movement does not necessarily mean a leak.</p>"""),
    ],
    gal=["chalyvdina-panels-sti-seira", "panels-kai-solinoseis-ekskafi", "skalopatia-gonia-prin-membrani"],
    rel=["liner", "dig", "compare", "process"])

PAGES["liner"] = A(
    slug="haogenplast-pool-membrane", short="Haogenplast membrane", kicker="Waterproofing and colour",
    title="Haogenplast pool membrane: ranges, colours, warranty",
    desc="Haogenplast PVC membrane for prefab pools and renovation: plain, mosaic, textured and 3D ranges. How to choose a colour and what the 10-year warranty covers.",
    h1="Haogenplast membrane: what you see under the water",
    lead="A PVC membrane does two jobs at once: it keeps the water in the pool and gives it colour and texture. We use membranes by Haogenplast, a manufacturer with decades in the market, with a written ten-year warranty.",
    hero="membrani-mosaiko-gemisma",
    answer="The membrane comes in rolls, is cut to the pool's dimensions and heat-welded on site. There are no grout lines to blacken, nothing to paint, and when after many years it is tired, it is replaced without touching the structure.",
    secs=[
        ("Plain, mosaic, textured", """<p>Plain membranes, from white to black, give a clean, modern look. Mosaic prints recall the classic tiled pool. Textured ranges such as Stoneflex and Matrix feel like stone under your feet and are ideal for steps and shallow zones.</p>"""),
        ("How to choose a colour", """<p>The same water changes completely with the membrane colour and the sky. As a guide:</p>
<ul class="ticks"><li><b>White:</b> bright turquoise, the classic island picture</li><li><b>Sand:</b> green-blue, like a shallow beach</li><li><b>Grey:</b> crystal clear, neutral, works with concrete and timber</li><li><b>Navy and black:</b> deep water and reflections, ideal for infinity pools</li></ul>
{{tip|Do not choose a colour from your phone screen. Ask to see the sample outside, in the light of your own garden, ideally with a little water on it.}}"""),
        ("The ranges in photos", """<p>The photos below are Haogenplast's own and show how some of its ranges look in real pools.</p>{{ph:haogenplast-stonetile-sapphire-deigma}}"""),
        ("The warranty", """<p>Haogenplast membrane carries a written ten-year manufacturer's warranty for watertightness and material defects. Its life depends a lot on water chemistry: correct pH and moderate chlorine keep it looking new for years. See {{k:chemistry|pH and chlorine}} and {{k:warranty|warranty and service}}.</p>"""),
    ],
    gal=["haogenplast-white-deigma", "haogenplast-sand-deigma", "haogenplast-light-grey-deigma", "haogenplast-3d-sky-blue-deigma",
         "haogenplast-light-green-deigma", "haogenplast-navy-blue-deigma", "haogenplast-black-deigma", "haogenplast-pacific-deigma",
         "haogenplast-stoneflex-pearl-deigma", "haogenplast-matrix-dune-deigma", "haogenplast-larch-nature-deigma", "haogenplast-stonetile-sapphire-deigma"],
    rel=["renovation", "infinity", "chemistry", "warranty"])

PAGES["filtration"] = A(
    slug="pool-filtration", short="Pool filtration", kicker="Why the water stays clear",
    title="Pool filtration explained: filter, circulation and inlets",
    desc="How water is filtered in a prefab pool: skimmer, main drain, sand or glass filter, return inlets, running hours and backwashing. Explained simply.",
    h1="Filtration: the heart of a clean pool",
    lead="Clear water is not just a question of chlorine. It is a question of circulation: how often all the water passes through the filter, and whether it reaches every corner of the pool. We design this before the first bolt goes in.",
    hero="akrofysio-epistrofis-nerou-pisina",
    answer="The pump draws water from the surface (skimmer or overflow channel) and from the floor, sends it through the filter and returns it through the inlets. A well-designed circuit turns over the whole volume several times a day.",
    secs=[
        ("Parts of the circuit", """<ul class="ticks"><li><b>Skimmer:</b> collects leaves and dust from the surface</li><li><b>Main drain:</b> draws the heavier, colder water from the floor</li><li><b>Filter:</b> traps the particles</li><li><b>Return inlets:</b> send the clean water back and move the surface</li></ul>{{ph:skimmer-se-chalyvdino-toichoma}}"""),
        ("Sand or glass?", """<p>Most pool filters are tanks filled with quartz sand or recycled active glass. Glass filters slightly finer and rinses more easily when backwashed. Both do the job well if the filter is the right size for the pool.</p>"""),
        ("Where the inlets point", """<p>Return inlets are not placed at random. We aim them to create a gentle rotation that pushes floating debris towards the skimmers and leaves no dead corners where algae could take hold.</p>{{ph:akrofysio-epistrofis-nerou-pisina}}"""),
        ("Backwashing", """<p>When the filter fills with dirt, the pressure on the gauge rises. A valve sends the water through backwards, rinsing the sand or glass and sending it to the drain. We show you how at handover. More on flow in the {{k:pump|inverter pump}} guide.</p>"""),
    ],
    gal=["akrofysio-epistrofis-nerou-pisina", "skimmer-se-chalyvdino-toichoma", "panels-kai-solinoseis-ekskafi"],
    rel=["pump", "chemistry", "automation", "opening"])

PAGES["pump"] = A(
    slug="inverter-pool-pump", short="Inverter pump", kicker="Less power, less noise",
    title="Inverter pool pump: lower electricity use and quiet running",
    desc="Why we recommend a variable-speed (inverter) pump for prefab pools: lower consumption, less noise, better filtration and running programmes.",
    h1="Inverter pump: the machine that decides your bill",
    lead="Of all the pool equipment, the pump runs the most hours. An old single-speed pump always runs flat out. An inverter pump adapts its speed to what is needed at that moment.",
    hero="panels-kai-solinoseis-ekskafi",
    answer="An inverter pump runs most of the time at low speed, where consumption drops dramatically, and only speeds up for backwashing or vacuuming. The water is filtered more slowly but more effectively.",
    secs=[
        ("Why low speed pays", """<p>A pump's power draw does not fall in proportion to its speed, it falls much faster. So a pump turning at half speed uses far less than half the electricity. Running more hours at low speed turns over the same volume of water at a lower cost.</p>"""),
        ("Quiet next to the house", """<p>At low speed an inverter pump is barely audible. That matters for {{k:mini|small pools}} next to bedrooms, town houses with neighbours and rentals where guests sleep with the window open.</p>"""),
        ("Running programmes", """<p>From day one we set a programme: low speed for most hours, higher for a while in the morning for a good surface clean. With {{k:automation|Wi-Fi}} you change it from your phone, for example when guests arrive or you go away.</p>{{tip|In summer, with heat and lots of swimmers, increase the running hours. In winter, with a cover on, they can be reduced noticeably.}}"""),
        ("The plant room", """<p>Pump, filter, panel and heating go into a sealed pit or a covered space close to the pool. The closer it is, the lower the pressure losses in the pipes. See also {{k:filtration|filtration}}.</p>"""),
    ],
    gal=["panels-kai-solinoseis-ekskafi", "skeletos-ypsomenis-pisinas-solines", "akrofysio-epistrofis-nerou-pisina"],
    rel=["filtration", "heatpump", "automation", "budget"])

PAGES["heatpump"] = A(
    slug="pool-heat-pump", short="Heat pump", kicker="Swimming from April",
    title="Pool heat pump: warm water for little electricity",
    desc="Heat pumps for prefab pools: how they work, when they are worth it, why a cover does half the job, where they go and how many months they add to the season.",
    h1="Heat pump: a swimming season that is months longer",
    lead="In Greece pool water is pleasant from June to September. With a heat pump the season starts in spring and lasts until October or later, without oil or gas.",
    hero="skoteini-pisina-kipos-fota",
    answer="A heat pump takes heat from the air and transfers it to the water, like an air conditioner in heating mode. For every unit of electricity it delivers several units of heat, which makes it the most economical way to heat a pool.",
    secs=[
        ("Choosing the size", """<p>We work out the water volume, how many degrees you want to gain, how early in spring you want to swim and whether the pool has a cover. A heat pump that is too small will run non-stop; one that is too big costs more than it needs to.</p>"""),
        ("The cover does half the work", """<p>The biggest heat loss from a pool is evaporation from the surface, mostly at night. A simple {{k:cover|solar cover}} keeps the heat in and greatly reduces how long the heat pump has to run.</p>{{tip|If you want a warm pool, put a cover on the list from the start. It is the cheapest “heating” you will ever buy.}}"""),
        ("Where it goes", """<p>It needs free air around it, like the outdoor unit of an air conditioner. We never put it inside a closed plant room. It connects to the circuit after the filter, so that only clean water passes through it.</p>"""),
        ("Dark membrane, warmer water", """<p>A dark membrane absorbs more sunlight and warms the water slightly on its own. It does not replace heating, but it helps. See the options for the {{k:liner|Haogenplast membrane}}.</p>{{ph:skouro-nero-pisinas-deck}}"""),
    ],
    gal=["skoteini-pisina-kipos-fota", "skouro-nero-pisinas-deck", "spa-pisina-kalamoti-pergola-limnos"],
    rel=["cover", "spa", "pump", "automation"])

PAGES["lighting"] = A(
    slug="rgb-pool-lighting", short="RGB lighting", kicker="The pool at night",
    title="LED and RGB pool lighting: spotlights, colours, safety",
    desc="Pool lighting with white or RGB LED spotlights: how many lights, at what height, low voltage for safety, control by remote or phone, and garden lighting.",
    h1="Pool lighting: half the beauty shows after sunset",
    lead="A pool lit from within changes the whole garden. The water glows, the shadows of the plants move, and the pool becomes the centre of the evening even if nobody swims.",
    hero="provoleis-led-nychta-pisina",
    answer="We use low-voltage LED spotlights recessed into the wall, either white or RGB with a choice of colour. They use little power, barely warm up and last for many years.",
    secs=[
        ("How many lights, and where", """<p>The number depends on the size and the membrane colour: dark membranes swallow light, so they need a little more. Lights usually go on the long side facing the house, so they shine away from you rather than into your eyes.</p>{{ph:provoleis-led-nychta-pisina}}"""),
        ("White or RGB?", """<p>Warm white gives an elegant, calm atmosphere. RGB lets you pick a colour or let the lights shift slowly, which children and rental guests love. Many clients choose RGB and keep it on white most days.</p>"""),
        ("Safety", """<p>The spotlights are fed from a low-voltage transformer outside the water, and the pool panel has residual-current protection. The electrical connection is made by a licensed electrician.</p>"""),
        ("Light around the pool", """<p>A few low lights among the plants, an LED strip under the bench or the edge, and the pool ties into the garden. See how it looks on an {{k:slope|above-ground pool}} with hidden lighting.</p>{{ph:mosaiko-kai-deck-to-vrady}}"""),
    ],
    gal=["provoleis-led-nychta-pisina", "pisina-limnos-nychterini-fotografia", "skoteini-pisina-kipos-fota"],
    rel=["automation", "infinity", "hotel", "renovation"])

PAGES["automation"] = A(
    slug="pool-automation-wifi", short="Automation & Wi-Fi", kicker="Your pool on your phone",
    title="Pool automation: Wi-Fi control, pH and chlorine dosing",
    desc="Automation for prefab pools: control pump, lights and heating from your phone, automatic pH and chlorine dosing and alerts. For holiday homes and rentals.",
    h1="Automation: a pool that looks after itself",
    lead="If the pool is at a holiday home or a rental, you cannot be there every day. Modern automation shows you on your phone what the water is doing and corrects the basics by itself.",
    hero="pisina-limnos-nychterini-fotografia",
    answer="A digital panel with Wi-Fi runs the pump, lights and heating on programmes. A dosing unit measures pH and chlorine continuously and adds what is needed, with an alert if something goes out of range.",
    secs=[
        ("What you can control", """<ul class="ticks"><li>Pump hours and speed</li><li>Temperature and heat pump operation</li><li>Lights, colours and timers</li><li>pH and chlorine readings, with history</li></ul>"""),
        ("Automatic dosing", """<p>Instead of adding chlorine by eye, the unit measures and doses little and often. The water stays stable, the membrane is protected and you use fewer chemicals. The basics of water chemistry are in {{k:chemistry|pH and chlorine}}.</p>"""),
        ("Salt electrolysis", """<p>A popular alternative: you add a little salt to the water and an electrolysis cell produces chlorine inside the circuit. No buying and storing chlorine, and the water feels softer on the skin.</p>"""),
        ("Who it is for", """<p>For owners who are often away, for {{k:hotel|rentals}} with many swimmers and for anyone who simply does not want to think about the pool. For a house lived in all year, a simple timer and a test kit are enough.</p>"""),
    ],
    gal=["pisina-limnos-nychterini-fotografia", "provoleis-led-nychta-pisina", "lefki-membrani-tirkouaz-ilios"],
    rel=["chemistry", "pump", "heatpump", "islands"])

PAGES["cover"] = A(
    slug="pool-covers", short="Pool covers", kicker="Clean, warm, safe water",
    title="Pool covers: solar, winter, roller and safety covers",
    desc="Cover types for a prefab pool: solar for heat, winter for protection, motorised roller, safety cover for children. What each one does and when to choose it.",
    h1="Pool covers: an accessory that pays for itself quickly",
    lead="A cover does three things: it keeps the heat in, keeps leaves and dust out and, if it is the right kind, protects children. Which one suits you depends on what matters most to you.",
    hero="lefki-membrani-tirkouaz-ilios",
    answer="A bubble solar cover holds heat and cuts evaporation. A winter cover protects the pool when it is not in use. Motorised rollers and safety covers take weight and prevent falls.",
    secs=[
        ("Solar cover", """<p>Light, with air bubbles, laid on the water. It is the cheapest way to keep the day's heat for the next morning and to cut the hours of the {{k:heatpump|heat pump}}. It is not a safety cover.</p>"""),
        ("Winter cover", """<p>A strong fabric stretched over the pool and fixed to the edge. It keeps out leaves and light, and so algae. In spring, under a good winter cover, the water is much easier to clean. See {{k:opening|spring opening}}.</p>"""),
        ("Motorised roller", """<p>Slats or panels that wind onto a shaft, by button or by hand. It is the most convenient option for daily use, because it opens and closes in a few minutes. It is ideal for {{k:rect|rectangular pools}}.</p>"""),
        ("Safety for children", """<p>For families with small children we recommend a cover that takes the weight of a child and locks, or fencing with a self-closing gate. No cover replaces supervision. More in the {{k:kids|family pool}} guide.</p>"""),
    ],
    gal=["lefki-membrani-tirkouaz-ilios", "pisina-me-gkazon-kai-xylo", "mple-membrani-skimmer-gemisma"],
    rel=["kids", "heatpump", "opening", "rect"])

# ---------------- planning ----------------
PAGES["budget"] = A(
    slug="prefab-pool-cost", short="Pool cost", kicker="No price list, just honesty",
    title="Prefab pool cost: what pushes it up and what brings it down",
    desc="What the cost of a prefab pool depends on: size, ground, access, equipment, edging, heating. Why we only give a written quote after a site visit.",
    h1="Prefab pool cost: the factors that make the difference",
    lead="We know the first question is “how much?”. We do not publish prices, because every plot is different and a figure without a visit would be either inflated or misleading. We can tell you what plays a part.",
    hero="marmarino-cheilos-pisinas",
    answer="The cost of a pool is not only the pool itself. It is the dig and removing the soil, access for the machine, the equipment you choose, the edging and surround, heating and the paperwork. We list all of these separately in the quote.",
    secs=[
        ("What raises the cost", """<ul class="ticks"><li>Rocky ground or a high water table</li><li>Difficult access, where digging is done with a mini excavator or by hand</li><li>Overflow with a balance tank</li><li>Heating, automation, counter-current swimming</li><li>Expensive surround materials: natural stone, marble over large areas</li></ul>"""),
        ("Where you can save", """<p>A smaller pool with good equipment is usually a better investment than a large one with cheap equipment. A skimmer pool instead of overflow, a smaller surround, a simple shape. Do not save on the pump and the cover: that is where the running costs of the years ahead are hiding.</p>{{tip|Ask for every option (heating, lights, cover) to be shown separately in the quote. That way you decide what goes in now and what later.}}"""),
        ("Running costs", """<p>Beyond construction, a pool has yearly costs for electricity, water, chemicals and minor upkeep. With an {{k:pump|inverter pump}}, a cover and automatic dosing, these stay low. A prefab pool needs no painting and no re-grouting.</p>"""),
        ("How you get a figure", """<p>After the {{k:process|visit}} we send you a written quote with a drawing, every job and material listed separately, and the build time. Free of charge and with no obligation.</p>{{cta}}"""),
    ],
    gal=["marmarino-cheilos-pisinas", "pisina-deck-xaplostres-kipos", "xylino-cheilos-pisinas-konta"],
    rel=["compare", "permit", "size", "process"])

PAGES["permit"] = A(
    slug="small-scale-works-permit", short="Small-scale works permit", kicker="The paperwork for a pool",
    title="Small-scale works permit for a pool up to 50 m² in Greece",
    desc="What you need to build a pool in Greece: the small-scale works approval for pools up to 50 m², the engineer's role, distances and timing. For information.",
    h1="Small-scale works permit: how the paperwork for a pool is done",
    lead="A pool is a structure and needs approval. The good news is that for most private pools in Greece the procedure is simple: a small-scale works approval (έγκριση εργασιών μικρής κλίμακας), prepared and filed by an engineer.",
    hero="deck-se-kataskevi-mprosta-spiti",
    answer="For a pool with a water surface up to 50 m², a small-scale works approval from the local building authority is usually enough. The file is prepared by an engineer. Larger pools or special areas follow other procedures. This page is for information; your engineer will tell you what applies to your plot.",
    secs=[
        ("What the file includes", """<ul class="ticks"><li>A survey plan and a drawing of the pool's position on the plot</li><li>A technical description of the construction</li><li>Ownership and legal status documents for the property</li><li>Anything extra the area requires, e.g. in traditional settlements</li></ul>
<p>We give your engineer all the technical data for the pool: dimensions, construction, equipment.</p>"""),
        ("Distances and position", """<p>The pool must keep certain distances from the plot boundaries and other buildings, according to the local rules. That is why the {{k:location|position of the pool}} is decided together with the engineer, not just by eye.</p>"""),
        ("How long to allow", """<p>Timing depends on the authority and on whether the file is complete first time. So we always say: start the paperwork early, ideally in autumn or winter. Building a prefab pool is quick, so the approval time is usually what really counts.</p>"""),
        ("Islands and special areas", """<p>In traditional settlements, areas of archaeological interest or close to the shoreline, extra opinions may be required. For {{k:islands|pools on the islands}}, ask your engineer from the start.</p>"""),
    ],
    gal=["deck-se-kataskevi-mprosta-spiti", "mikri-pisina-aulis-thea-kolpos", "chalyvdina-panels-sti-seira"],
    rel=["location", "process", "budget", "size"])

PAGES["location"] = A(
    slug="where-to-put-a-pool", short="Pool location", kicker="The most important decision",
    title="Where to put a pool on your plot: sun, wind and view",
    desc="How to choose where the pool goes: sun, wind, trees, view, privacy, access from the house, plant room and distances. A practical guide before the site visit.",
    h1="Where the pool goes: questions to ask before we dig",
    lead="A pool's position never changes. A pool in the shade will be cold, one under pine trees will fill with needles, one far from the house will be used less. It is worth thinking about calmly.",
    hero="infinity-pisina-skouri-membrani",
    answer="The best spot gets sun most of the day, is sheltered from the prevailing wind, has few trees overhead, can be seen from the house, is easy to reach for the excavator and has room for the plant room.",
    secs=[
        ("Sun and shade", """<p>Watch the garden for a whole day. A spot that gets sun from midday into the afternoon is ideal: it warms the water and warms you when you get out. Shade for loungers can come from a pergola, not from a tree over the water.</p>"""),
        ("Wind and trees", """<p>Wind cools the water and brings dust. A wall, a fence or a row of shrubs on the windward side makes a big difference. Deciduous trees and pines close to the pool mean more cleaning and clogged skimmers.</p>"""),
        ("View and privacy", """<p>If the plot has a view, the pool usually faces it, and that is where an {{k:infinity|infinity edge}} shines. If neighbours look down on you, think about planting, a pergola or a different orientation.</p>{{ph:infinity-pisina-thea-chorio}}"""),
        ("Practical matters", """<ul class="ticks"><li>Access for the excavator and the lorry</li><li>Where the excavated soil will go</li><li>A spot for the plant room, close to the pool</li><li>Electricity and water nearby</li><li>Distances from boundaries and buildings, as set by the {{k:permit|permit}}</li></ul>"""),
    ],
    gal=["infinity-pisina-thea-chorio", "pisina-prokat-taratsa-thalassa-sourouro", "pisina-deck-xaplostres-kipos"],
    rel=["size", "permit", "dig", "slope"])

PAGES["size"] = A(
    slug="pool-size-and-depth", short="Size & depth", kicker="Dimensions that suit your life",
    title="Pool size and depth: how to choose them well",
    desc="How to choose pool dimensions and depth for how you will use it: cooling off, play, swimming, children. The 50 m² threshold, the steps and the water volume.",
    h1="Size and depth: not bigger, better suited",
    lead="Many clients arrive thinking “as big as will fit”. After a few summers, most say they would have liked more garden around it. The right size starts with how you will use the pool.",
    hero="inox-skala-tria-skalopatia",
    answer="Think about who will get in, how many at once and for what: cooling off, play or swimming. For most families, a depth of around 1.20–1.50 m and a surface up to 50 m² is the sweet spot, and keeps the paperwork to the simple approval.",
    secs=[
        ("By use", """<ul class="ticks"><li><b>Cooling off and relaxing:</b> a small pool or {{k:plunge|plunge pool}} with a bench</li><li><b>Playing with children:</b> wide, with a shallow zone and big steps</li><li><b>Swimming:</b> long and narrow, or smaller with {{k:swim|counter-current swimming}}</li><li><b>Rentals:</b> enough surface for many bathers, with a surround for loungers</li></ul>"""),
        ("Depth", """<p>For standing adults, around 1.40 m. For small children, a shallow zone at the start. Deeper pools do not add fun, they add water volume that has to be filtered and heated. We do not recommend head-first dives in private pools of this depth.</p>"""),
        ("How much water is that?", """<p>Volume is length × width × average depth. An 8 × 4 m pool with an average depth of 1.40 m holds about 45 cubic metres. That figure sets the size of the filter, the pump and the heating.</p>"""),
        ("The space around the pool", """<p>Allow at least a comfortable path all round and a larger area on one side for loungers and a table. The surround is where you spend most of your hours, not in the water. See also {{k:location|choosing the location}}.</p>{{ph:pisina-deck-xaplostres-kipos}}"""),
    ],
    gal=["inox-skala-tria-skalopatia", "skalopatia-oloklira-plati", "anthraki-membrani-skalopatia-deck"],
    rel=["location", "rect", "kids", "budget"])

PAGES["process"] = A(
    slug="how-a-prefab-pool-is-built", short="Step by step", kicker="From the first chat to the water",
    title="How a prefab pool is built, step by step",
    desc="How a prefab pool is built: visit, design, permit, excavation, base, walls, pipework, backfill, membrane, filling and handover. Every step explained.",
    h1="Step by step: ten stages of a prefab pool",
    lead="A prefab pool is built in sequence and to a schedule, not by improvisation. Every step has its reason and every crew knows when it comes in. This is the order we follow on every project.",
    hero="trigones-antiridies-panels",
    answer="Visit and measurement, written quote, permit, setting out and excavation, base, wall erection, pipework, concrete ring and backfill, membrane, filling and handover. Work on site takes a few weeks.",
    secs=[
        ("1–3. Visit, quote, paperwork", """<p>We come, measure, look at the ground, access, electricity and water. We send you a written quote with a drawing. Once we agree, the engineer prepares the {{k:permit|approval}}. Meanwhile walls and membrane are ordered.</p>"""),
        ("4–5. Excavation and base", """<p>We set the pool out on the ground and dig slightly larger than its dimensions, to make room for buttresses and pipes. The floor is shaped and smoothed. Details in {{k:dig|excavation and base}}.</p>{{ph:pyzmenas-pisinas-etoimos}}"""),
        ("6–7. Walls and pipework", """<p>The steel walls are erected, bolted and levelled. Skimmers, inlets and lights go in, and the pipes run to the plant room, where they are pressure-tested before being covered.</p>{{ph:panels-kai-solinoseis-ekskafi}}"""),
        ("8. Concrete ring and backfill", """<p>A concrete ring ties in the base of the buttresses. Then the space round the walls is backfilled slowly and in layers, so the soil settles properly.</p>"""),
        ("9. Membrane", """<p>The floor is cleaned, a geotextile is laid and the {{k:liner|membrane}}, cut to size, goes in. Seams are heat-welded and the membrane is drawn tight by suction before any water goes in.</p>{{ph:proto-nero-membrani-bez}}"""),
        ("10. Filling and handover", """<p>We fill, start the equipment, set the chemistry and the programmes. At handover we show you everything: filter, backwashing, testing, winter closing.</p>"""),
    ],
    gal=["chalyvdina-panels-sti-seira", "trigones-antiridies-panels", "skalopatia-gonia-prin-membrani", "lefki-membrani-prin-to-nero",
         "proto-nero-membrani-bez", "mple-membrani-skimmer-gemisma"],
    rel=["dig", "steel", "permit", "warranty"])

PAGES["dig"] = A(
    slug="pool-excavation-and-base", short="Excavation & base", kicker="What you do not see afterwards",
    title="Pool excavation and base: soil, groundwater, drainage",
    desc="What happens in the excavation for a prefab pool: how much we dig, rock, groundwater, drainage, the floor, where the soil goes. Why it matters so much.",
    h1="Excavation and base: the foundations of a pool that lasts",
    lead="Once the pool is full, nobody sees how the dig was done. But that is where it is decided whether the walls stay straight, whether the floor is smooth and whether rainwater drains away from the pool.",
    hero="pyzmenas-pisinas-etoimos",
    answer="We dig a little larger than the pool, to leave space for buttresses, pipework and backfill. The floor is shaped to its final depth and slopes and smoothed, so nothing shows through under the membrane.",
    secs=[
        ("What ground we have", """<p>At the visit we check whether the ground is soil, clay, stony or rock. Rock needs a breaker and more time. Clay swells with water and needs good drainage. All of this affects the {{k:budget|cost}} and the schedule.</p>"""),
        ("Groundwater", """<p>Near the sea or in low spots there may be water close to the surface. We then add drainage under and around the pool, so groundwater cannot lift the membrane when the pool is drained.</p>"""),
        ("The floor", """<p>The floor is shaped with a fine, stable material and smoothed. In pools with a shallow zone or a slope, this is where the geometry is made. Every stone or bump would show under the membrane, so smoothing is patient work.</p>{{ph:pyzmenas-pisinas-etoimos}}"""),
        ("Where the soil goes", """<p>A pool produces many cubic metres of soil. Part of it is reused for backfill or landscaping, the rest leaves by lorry for a licensed site. We discuss it beforehand, so you know what will happen to your garden.</p>"""),
    ],
    gal=["pyzmenas-pisinas-etoimos", "panels-kai-solinoseis-ekskafi", "trigones-antiridies-panels"],
    rel=["process", "steel", "slope", "location"])

PAGES["compare"] = A(
    slug="prefab-vs-fibreglass-vs-concrete", short="Prefab, fibreglass or concrete", kicker="Three ways to build a pool",
    title="Prefab, fibreglass or concrete pool: an honest comparison",
    desc="Comparing a steel-wall prefab pool, a one-piece fibreglass pool and a concrete pool: build time, shapes, transport, waterproofing and renovation. No hype.",
    h1="Prefab, fibreglass or concrete: which pool suits you",
    lead="Each technology has its place. We build pools with steel walls and a membrane because we believe that, for most private pools, it is the most balanced solution. Here is a fair comparison.",
    hero="skalopatia-gonia-prin-membrani",
    answer="A concrete pool gives complete freedom of shape but takes a long time and needs waterproofing. A fibreglass pool arrives ready in one piece, but in limited sizes and with difficult transport. A steel-wall prefab pool combines a fast build, free dimensions and easy transport.",
    secs=[
        ("At a glance", """<div class="tbl-wrap"><table class="cmp"><thead><tr><th></th><th class="us">Prefab (steel + membrane)</th><th>Fibreglass</th><th>Concrete</th></tr></thead><tbody>
<tr><td>Time on site</td><td class="us">A few weeks</td><td>A few days to install</td><td>Months</td></tr>
<tr><td>Dimensions</td><td class="us">Free, straight lines</td><td>From a catalogue of moulds</td><td>Any shape</td></tr>
<tr><td>Transport</td><td class="us">In sections, anywhere</td><td>One piece, special vehicle</td><td>Concrete and steel to site</td></tr>
<tr><td>Waterproofing</td><td class="us">Welded PVC membrane</td><td>The shell itself</td><td>Sealants and tiles</td></tr>
<tr><td>Refresh after years</td><td class="us">Only the membrane changes</td><td>Gelcoat repair</td><td>Grout, tiles, render</td></tr>
</tbody></table></div>"""),
        ("When concrete is better", """<p>When you want a free, curved shape, when the pool is very large or very deep, or when it is part of a bigger concrete project. In those cases we will tell you so.</p>"""),
        ("When fibreglass", """<p>When you find a ready-made mould you like, and the lorry with its crane can reach the spot. On narrow lanes and islands that is often impossible.</p>"""),
        ("Why we choose prefab", """<p>Because it gives you a pool in the dimensions you want, quickly, with no heavy machinery in the street and watertightness that does not depend on render. And because in 15 or 20 years the refresh is a new {{k:liner|membrane}}, not a rebuild. See {{k:steel|the walls}} and {{k:process|the process}}.</p>"""),
    ],
    gal=["skalopatia-gonia-prin-membrani", "chalyvdina-panels-sti-seira", "lefki-membrani-prin-to-nero"],
    rel=["steel", "budget", "process", "renovation"])

# ---------------- after handover ----------------
PAGES["opening"] = A(
    slug="opening-the-pool-in-spring", short="Spring opening", kicker="The first day of the season",
    title="Opening your pool in spring: the steps after winter",
    desc="How to open a pool in spring: removing the cover, water level, equipment check, cleaning, shock chlorination, pH adjustment. And how to close it properly for winter.",
    h1="Opening the pool in spring: six steps",
    lead="If the pool was closed properly in autumn, opening it in spring is a weekend job. This is the order we suggest to our clients.",
    hero="mple-membrani-skimmer-gemisma",
    answer="Clean and remove the cover, raise the level, refit the fittings, start the filter, vacuum the floor, adjust pH and shock-chlorinate. In a few days the water is ready.",
    secs=[
        ("The steps", """<ol><li>Clear leaves and water off the cover before removing it, so they do not fall in.</li><li>Raise the level to the middle of the skimmer.</li><li>Refit plugs, lights and anything you removed for winter.</li><li>Start the pump and backwash the filter.</li><li>Vacuum the floor and brush the walls gently.</li><li>Test and adjust pH first, then shock-chlorinate.</li></ol>"""),
        ("If the water is green", """<p>Do not panic and do not drain it. With good filtration round the clock, correct pH and a shock dose, the water usually clears in a few days. If you cannot manage, send us a photo. See {{k:chemistry|pH and chlorine}}.</p>{{tip|Never drain a membrane pool without asking. Without the weight of the water, the membrane can shrink or be lifted by groundwater.}}"""),
        ("Winter closing, for next time", """<p>In autumn: clean thoroughly, balance the chemistry, lower the level below the skimmers, drain the pipes that are at risk of frost and fit a {{k:cover|winter cover}}. The pool stays full all winter.</p>"""),
    ],
    gal=["mple-membrani-skimmer-gemisma", "lefki-membrani-tirkouaz-ilios", "skimmer-se-chalyvdino-toichoma"],
    rel=["chemistry", "cover", "filtration", "warranty"])

PAGES["chemistry"] = A(
    slug="pool-ph-and-chlorine", short="pH & chlorine", kicker="Water chemistry without the stress",
    title="pH and chlorine in your pool: a simple guide for owners",
    desc="A simple guide to pool water chemistry: correct pH, free chlorine, alkalinity, shock chlorination, testing and protecting the membrane. For every pool owner.",
    h1="pH and chlorine: two numbers that keep the water clear",
    lead="Pool chemistry scares many people, but in practice you mainly need to watch two numbers: pH and free chlorine. If those are right, the water is clear, the skin does not sting and the membrane lasts for years.",
    hero="xylino-cheilos-pisinas-konta",
    answer="pH is best kept at roughly 7.2–7.6 and free chlorine at low but steady levels, as recommended by the chemical and membrane manufacturers. Test once or twice a week in summer, less often in winter.",
    secs=[
        ("pH first", """<p>pH shows whether the water is acidic or alkaline. When it is high, chlorine works much worse and the water goes cloudy. When it is low, it stings the eyes and wears the materials. That is why we always adjust pH first and chlorine second.</p>"""),
        ("Free chlorine", """<p>Chlorine disinfects the water. A little and steady is better than a lot now and then. Big doses “by eye” fade the membrane and irritate the skin. Shock chlorination is only for when it is needed, for example after a storm or a busy day, and ideally in the evening.</p>{{tip|Never drop chlorine tablets straight onto the floor or the steps. On a membrane they leave a stain. Put them in the skimmer basket or a floating dispenser.}}"""),
        ("Testing", """<p>A simple kit with tablets or strips is enough for the basics. If you would rather forget about testing, automatic dosing does it for you. See {{k:automation|automation}}.</p>"""),
        ("Cloudy water: what to check", """<ul class="ticks"><li>Is the pump running enough hours?</li><li>Does the filter need backwashing?</li><li>Is the pH within range?</li><li>Is there enough free chlorine?</li></ul>
<p>In most cases the answer is somewhere on this list. If not, send a photo on WhatsApp and we will tell you. See also {{k:filtration|filtration}}.</p>"""),
    ],
    gal=["xylino-cheilos-pisinas-konta", "lefki-membrani-tirkouaz-ilios", "galazio-nero-petrinos-toichos-limnos"],
    rel=["automation", "filtration", "opening", "liner"])

PAGES["warranty"] = A(
    slug="warranty-and-service", short="Warranty & service", kicker="And after handover",
    title="Prefab pool warranty and service: what applies afterwards",
    desc="What warranty a prefab pool has: 10-year Haogenplast membrane warranty, equipment warranty per manufacturer, construction support, service, repairs and spare parts.",
    h1="Warranty and service: we do not disappear after the first swim",
    lead="A pool stays with you for decades. That is why our relationship does not end at handover. You know who to call if something is not right, and what the warranty covers.",
    hero="lefki-membrani-prin-to-nero",
    answer="Haogenplast membrane has a written ten-year warranty from the manufacturer. Pump, filter, heating and lights carry each brand's warranty. We stand behind the construction, with phone and WhatsApp for anything you need.",
    secs=[
        ("What the membrane warranty covers", """<p>Watertightness and material defects, on the manufacturer's terms. It does not cover damage from sharp objects or from wrong water chemistry, for example very low pH or large chlorine doses over a long period. That is why we give you simple {{k:chemistry|chemistry}} guidance at handover.</p>"""),
        ("Equipment", """<p>Each machine carries its brand's warranty. We keep the details of every installation, so if a spare part or repair is needed we know exactly what you have.</p>"""),
        ("Service and repairs", """<ul class="ticks"><li>Small holes in the membrane are patched, often without draining</li><li>Equipment check and set-up at the start of the season</li><li>Membrane replacement when its time comes, after many years</li></ul>
<p>See also {{k:opening|spring opening}}.</p>"""),
        ("The handover", """<p>At the end of the build we go through every machine together: how it starts, how it stops, what each valve does, how to backwash, what to test and how often. We leave when you feel you have it.</p>{{ph:lefki-membrani-tirkouaz-ilios}}"""),
    ],
    gal=["lefki-membrani-prin-to-nero", "membrani-gkri-meta-tin-kollisi", "akrofysio-epistrofis-nerou-pisina"],
    rel=["liner", "opening", "renovation", "process"])
