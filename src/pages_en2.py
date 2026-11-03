"""English pages, part 2: pool types. Each one is a service landing page (trust bar, reviews, form)."""


def S(**kw):
    kw.setdefault("article", True)
    kw.setdefault("service", True)
    return kw


PAGES = {}

PAGES["rect"] = S(
    slug="rectangular-prefab-pool", short="Rectangular pool", kicker="The garden pool",
    title="Rectangular prefab pool for families and gardens",
    desc="Rectangular family prefab pool with galvanised steel walls and a PVC membrane: sizes, steps, depth, edging. Free site visit and a written quote.",
    h1="Rectangular prefab pool: the pool that fits almost any garden",
    lead="Four straight sides, steps that let children and grandparents get in comfortably, and a depth that works for both play and swimming. It is the shape most families ask for, and for good reason.",
    ticks=["Makes the most of the space on your plot", "Easy to cover and easy to clean", "Steps across the full width or tucked into a corner"],
    hero="pisina-me-gkazon-kai-xylo",
    answer="A rectangle is the most efficient shape for steel-wall construction: every section is straight, the corners are exact, the membrane sits without wrinkles and a roller cover fits perfectly.",
    secs=[
        ("Which sizes work", """<p>There is no “right” size, only the size that suits how you live. A couple who mainly want to cool off will be happy with around six metres in length. A family with children who bring friends home will enjoy something longer and wider. If you are thinking about swimming lengths, think about length before width.</p>
<p>Keep an eye on the 50 m² water-surface threshold: up to that point the paperwork is the {{k:permit|small-scale works permit}}. Above it, the procedure changes.</p>"""),
        ("Steps: the big decision", """<p>The steps are where a family spends most of its time: parents sit there, toddlers play, someone has a coffee with their feet in the water. We build steps across the full width of one side, or corner steps that take less space from the swimming area.</p>{{ph:skalopatia-oloklira-plati}}
<p>Where space is tight, a stainless ladder on one side does the same job without eating into the water.</p>"""),
        ("One depth or two?", """<p>We usually suggest a constant depth of around 1.40 m, so adults can stand everywhere. For families with small children, a gentle floor slope works well, shallower near the steps and deeper at the far end. The choice also changes the water volume, and therefore the heating. More in {{k:size|size and depth}}.</p>"""),
        ("The edge sets the character", """<p>In a skimmer pool the water sits a little below the edge, so the coping is part of the picture. White marble for a clean island look, timber or composite for warmth, stone if the house already has stone. It is the difference between a pool that was dropped into the garden and one that belongs there.</p>{{ph:marmarino-cheilos-pisinas}}"""),
        ("What a complete pool includes", """<ul class="ticks"><li>Galvanised steel walls with buttresses</li><li>Haogenplast membrane in the colour you choose</li><li>Skimmer, return inlets, main drain</li><li>Filter, pump and control panel</li><li>LED spotlights and a ladder or steps</li></ul>
<p>Every item is listed separately in the quote, so you know what you are paying for.</p>"""),
    ],
    faq=[("Can I make the pool bigger later?", "In practice no, because walls, membrane and pipework all change. It is worth thinking about the size once, properly, before the dig."),
         ("Can it be L-shaped?", "Yes. An L-shape is a rectangle with an extra shallow or deep zone. It needs a little more work on the membrane, but it is built with the same walls."),
         ("Which cover suits it?", "Any type fits a rectangular pool: solar, winter or a motorised roller. See the page on pool covers.")],
    gal=["anthraki-membrani-skalopatia-deck", "galazio-nero-petrinos-toichos-limnos", "skalopatia-lefki-membrani"],
    rel=["kids", "size", "liner", "cover"])

PAGES["infinity"] = S(
    slug="infinity-overflow-pool", short="Infinity pool", kicker="For plots with a view",
    title="Prefab infinity pool: overflow edge level with the paving",
    desc="Infinity and overflow pools with steel walls: grated channel, balance tank, dark membrane for a mirror effect. Ask for a free survey of your site.",
    h1="Infinity pool: the water carries on where the paving ends",
    lead="In an overflow pool the water surface sits at the same height as the paving around it. Every ripple spills into a grated channel, and the water stays still, like glass reflecting the sky.",
    ticks=["A surface free of leaves along its whole length", "Ideal for views over sea, mountains or plains", "Pairs with a dark membrane for a mirror look"],
    hero="infinity-pisina-thea-chorio",
    answer="“Infinity” usually means a pool that overflows on one side, towards the view. “Full overflow” means it spills on every side. In both, the water that leaves is collected in a tank and returns through the filter.",
    secs=[
        ("How overflow works", """<p>The pump draws water from an underground balance tank, sends it through the filter and pushes it into the pool through floor or wall inlets. The level rises, spills gently into the channel and flows back to the tank by gravity. When people get in, the water they displace goes to the tank instead of being lost.</p>{{ph:schara-kanaliou-infinity-leptomereia}}"""),
        ("The channel is steel too", """<p>In our pools the overflow channel is built into the same steel structure as the walls, so the levels come out accurate to the millimetre. That matters: if the edge is out of level, water will only spill at one end.</p>{{ph:metalliko-kanali-yperxeilisis-ergo}}"""),
        ("When it is worth it, and when not", """<ul class="ticks"><li>Worth it on a plot with a view, where the pool is the centre of the garden.</li><li>Worth it when you want the pool to read as part of the architecture.</li></ul>
<p>On very windy spots, or holiday homes that stay closed for long periods, a {{k:rect|classic skimmer pool}} is often the more sensible choice: less water in the circuit and less machinery.</p>"""),
        ("Membrane colour for infinity", """<p>The mirror effect comes from a dark membrane: charcoal, navy or black. White gives a cheerful turquoise but reflects less. We bring samples to the visit. See the {{k:liner|Haogenplast ranges}}.</p>{{ph:infinity-pisina-skouri-membrani}}"""),
    ],
    faq=[("Does it lose a lot of water to evaporation?", "A little more than a skimmer pool, because the water keeps moving over the channel. A cover during the hours you are not using it cuts the losses a lot."),
         ("Is it noisy?", "A soft trickle in the channel, which most people find pleasant. The tank and pump are in the plant room, away from where you sit."),
         ("Does it need a big tank?", "Its volume is worked out from the pool surface and the number of swimmers you expect. We put it in the design.")],
    gal=["infinity-pisina-skouri-membrani", "schara-kanaliou-infinity-leptomereia", "pisina-prokat-taratsa-thalassa-sourouro"],
    rel=["location", "liner", "filtration", "lighting"])

PAGES["mini"] = S(
    slug="small-courtyard-pool", short="Small pool", kicker="For courtyards and small gardens",
    title="Small prefab pool for a courtyard or compact garden",
    desc="Small prefab pool for courtyards of a few square metres: sizes, depth, bench steps, equipment in a tight space. Free site visit and a written quote.",
    h1="Small pool: cool water in the courtyard without giving up the garden",
    lead="You do not need a big plot to have a pool. A townhouse courtyard or a back garden can take a small pool with the right depth, a bench to sit on and lights for the evenings.",
    ticks=["Less water, warms up quickly", "A small plant room that is easy to hide", "Ideal for town houses and holiday homes"],
    hero="mikri-pisina-aulis-thea-kolpos",
    answer="By “small pool” we usually mean under 20 m² of water surface. At that size a prefab pool has a big advantage: the walls can go into places where a large digger or a concrete mixer cannot reach.",
    secs=[
        ("What fits in a small courtyard", """<p>Before we talk about dimensions, we look at what has to stay free: a path round the pool, room for two loungers, distance from the boundaries. Often a long, narrow pool along the fence leaves more garden than a squarer one.</p>{{tip|Mark the size you have in mind on the ground with string and pegs, and leave it there for two days. You will know straight away whether it crowds the space.}}"""),
        ("A bench in the water", """<p>In a small pool the steps can double as a bench. One wide step across the full width, about 40 cm under the surface, becomes the favourite spot for a chat with your feet in the water.</p>{{ph:skalopatia-lefki-membrani}}"""),
        ("Equipment in a tight space", """<p>Filter, pump and control panel fit into a small sealed pit or a cabinet at the edge of the courtyard. We choose an {{k:pump|inverter pump}} so it does not hum next to bedrooms and neighbours.</p>"""),
        ("Warm water most of the year", """<p>A small volume of water heats up quickly. With a small {{k:heatpump|heat pump}} and a cover, a small pool can be used from spring until late autumn. If you also want massage jets, see the {{k:spa|spa}}.</p>"""),
    ],
    faq=[("Does a small pool need a permit?", "Yes, a small pool also needs a small-scale works approval. The paperwork is the same as for a larger pool up to 50 m²."),
         ("How deep should it be?", "To stand and cool off comfortably, around 1.20–1.30 m. Shallower if it is mainly for children or relaxing."),
         ("Will it get through a narrow entrance?", "Usually yes. The walls travel section by section, and in tight access the dig is done with a mini excavator.")],
    gal=["mikri-pisina-aulis-thea-kolpos", "lefki-membrani-tirkouaz-ilios", "xylino-cheilos-pisinas-konta"],
    rel=["plunge", "spa", "heatpump", "location"])

PAGES["plunge"] = S(
    slug="plunge-pool", short="Plunge pool", kicker="Small, deep and cool",
    title="Prefab plunge pool: a small pool for cooling off and unwinding",
    desc="Plunge pool with steel walls and a PVC membrane: a small footprint, good depth, a bench and heating. For terraces, courtyards and guest houses. Ask for a quote.",
    h1="Plunge pool: a small footprint, plenty of cool water",
    lead="A plunge pool is not made for laps. It is made for a dip after work, a glass of wine on the bench in the evening, a break from the midday heat. Small on the ground, generous in depth.",
    ticks=["Fits on a terrace, in a patio or a corner of the garden", "A bench along one side for sitting in the water", "Easy to heat, low running costs"],
    hero="skouro-nero-pisinas-deck",
    answer="A plunge pool is a small pool, usually around 2 to 3 m wide and 3 to 5 m long, deep enough to stand with the water at shoulder height. It often has a bench and heating, and comes close to the feel of a spa.",
    secs=[
        ("Where it fits", """<ul class="ticks"><li>Town houses with a small courtyard or patio</li><li>Guest houses that want a pool per room or suite</li><li>Holiday homes with a view, where a big pool would hide the landscape</li></ul>
<p>In every case we look, during the {{k:location|choice of location}}, at where the sun falls and where the wind blows.</p>"""),
        ("Dark water, calm mood", """<p>In a small pool the membrane colour matters a lot. Dark shades make the water look deeper and cooler, and go well with timber and planting around it. Light shades bring freshness to narrow patios with little sun.</p>{{ph:skouro-nero-pisinas-deck}}"""),
        ("Heating and massage jets", """<p>A small volume means a small heat pump warms the water quickly. Add two or three hydromassage jets in the bench and the plunge pool becomes a little {{k:spa|spa}} for the whole year.</p>"""),
        ("The construction is the same", """<p>The same galvanised walls, the same membrane, the same filter and circulation as a large pool, just on a smaller scale. That is why the water quality is the same. The process is described {{k:process|step by step}}.</p>"""),
    ],
    faq=[("How is it different from a small pool?", "A small pool is a compact family pool. A plunge pool puts depth, the bench and often heating first: it is closer to relaxing than to playing."),
         ("Can it go on a terrace?", "If there is a slab underneath, a structural check by an engineer is needed, because water is heavy. See the rooftop pool page."),
         ("Does it need a filter?", "Yes, like any permanent pool. The water circulates, is filtered and disinfected in the normal way.")],
    gal=["skoteini-pisina-kipos-fota", "mosaiko-kai-deck-to-vrady", "xylino-cheilos-pisinas-konta"],
    rel=["mini", "spa", "roof", "hotel"])

PAGES["slope"] = S(
    slug="pool-on-sloping-plot", short="Pool on a slope", kicker="When the plot is not flat",
    title="Prefab pool on a sloping plot or above the ground",
    desc="Prefab pool on a sloping plot: half sunk or above the ground, clad and with a bench. Less digging, fewer retaining walls. Ask for a survey of your site.",
    h1="A pool on a slope: turning the gradient into an advantage",
    lead="A sloping plot usually comes with a view. Instead of digging deep and building big retaining walls, the pool can sit half in the ground and half out. The exposed side is clad in timber or stone and becomes a bench.",
    ticks=["Fewer cubic metres to dig and remove", "The raised side doubles as seating", "Water closer to eye level"],
    hero="ypsomeni-pisina-pagkos-maxilaria",
    answer="Steel walls with their buttresses hold up even when the pool is not fully buried. So a pool can be fully in-ground, partly sunk or completely above the ground, with the same technology.",
    secs=[
        ("Three ways to sit in the ground", """<ul class="ticks"><li><b>In-ground:</b> we dig and add retaining where needed.</li><li><b>Partly sunk:</b> the low side stands 40–70 cm above the soil.</li><li><b>Above ground:</b> on a level slab, clad all round.</li></ul>
<p>The right answer depends on the ground, the view and how you want to get into the water. We decide at the visit, with level readings.</p>"""),
        ("The frame up close", """<p>In an above-ground pool the buttresses stay visible until they are clad. Pipework runs along the side to the plant room, which can be hidden under the bench or in a pit next to it.</p>{{ph:skeletos-ypsomenis-pisinas-solines}}"""),
        ("Cladding: timber, stone or render", """<p>The visible side is finished to suit the house: timber or composite for a warm look, stone for stone houses, render and paint for modern architecture. With a hidden LED strip at the base, at night the pool seems to float.</p>{{ph:ypsomeni-pisina-xylo-nychta}}"""),
        ("Safety and children", """<p>A pool that stands above the ground makes it harder for small children to fall in by accident. It does not replace supervision or a {{k:cover|safety cover}}.</p>"""),
    ],
    faq=[("Can it be fully above ground?", "Yes, on a level and stable base. It needs careful design of the buttresses and cladding all the way round."),
         ("Do I save on excavation?", "Less digging usually means less spoil and fewer days with a machine. Cladding adds work though. The full picture is in the written quote."),
         ("Can it be an infinity pool?", "On sloping plots, an infinity edge facing downhill is often the most natural solution.")],
    gal=["ypsomeni-pisina-pagkos-maxilaria", "skeletos-ypsomenis-pisinas-solines", "ypsomeni-pisina-xylo-nychta"],
    rel=["infinity", "dig", "steel", "location"])

PAGES["roof"] = S(
    slug="rooftop-pool", short="Rooftop pool", kicker="A pool above the city",
    title="Rooftop or terrace pool: what it takes to build one",
    desc="Rooftop pool with steel walls: structural check, water load, waterproofing, getting materials up and the equipment. What we check before proposing a design.",
    h1="Rooftop pool: structure first, view second",
    lead="A pool on the roof or a large terrace is a wonderful idea, especially in the city. It is also the project where preparation matters more than anything else. We always start with the engineer.",
    ticks=["Structural check of the slab by an engineer", "Light construction, materials carried up in sections", "Shallower depth for a smaller load"],
    hero="ypsomeni-pisina-xylo-nychta",
    answer="Water weighs one tonne per cubic metre. A pool 1.2 m deep loads the slab with more than 1.2 tonnes per square metre, plus the structure and the people. That is why no rooftop pool starts without a structural study.",
    secs=[
        ("What the engineer checks", """<ul class="ticks"><li>Whether the slab and beams can carry the load, and exactly where.</li><li>Whether strengthening is needed, or a steel base that spreads the weight onto the columns.</li><li>The existing roof waterproofing and drainage.</li></ul>
<p>Only once there is a positive assessment do we design the pool. If needed, we help with the communication with your engineer.</p>"""),
        ("Why prefab helps here", """<p>Steel wall sections go up by hoist or by the stairs, one at a time. No concrete mixer in the street, no tonnes of concrete on the roof. The pool is built on top of the floor and the cladding round it hides the buttresses, just like an {{k:slope|above-ground pool}}.</p>"""),
        ("Depth, water and equipment", """<p>On a roof we suggest shallower depths, often around 1.10 m, to keep the load down. The equipment goes into a sealed cabinet with a drain for the backwash water. A heated {{k:plunge|plunge pool}} is often the ideal answer.</p>"""),
        ("Before you call", """<p>If you have the building drawings or the structural study, take photos of them. Together with a few photos of the roof and the stairwell, they tell us a lot from the start.</p>{{cta}}"""),
    ],
    faq=[("Can it be done on any roof?", "No. It depends on the structural capacity of the building. Some roofs cannot take a pool without strengthening, and only the engineer can say so."),
         ("What if there is a leak?", "The membrane is watertight on its own. The roof waterproofing stays in place underneath, as a second line of protection."),
         ("Does it need a permit?", "Yes, and usually a more careful file than a pool in the ground, because of the structural study.")],
    gal=["pisina-prokat-taratsa-thalassa-sourouro", "ypsomeni-pisina-pagkos-maxilaria", "provoleis-led-nychta-pisina"],
    rel=["plunge", "permit", "spa", "slope"])

PAGES["hotel"] = S(
    slug="pool-for-hotels-and-rentals", short="Pools for rentals", kicker="For hotels, villas and holiday rentals",
    title="Pool for a hotel, villa or holiday rental, built fast",
    desc="Prefab pools for hotels, villas and holiday rentals: built off-season, safety rules, hard-wearing materials, easy upkeep. Ask for a survey of your property.",
    h1="A pool for your rental: ready before the season starts",
    lead="For a tourism business a pool is not a luxury: it is the photo that makes a guest book. And every week of delay is lost bookings. That is why build speed matters.",
    ticks=["Built in winter, ready for Easter", "Materials that stand up to heavy use", "Equipment you control from your phone"],
    hero="pisina-deck-xaplostres-kipos",
    answer="Our pools at rental properties are usually built between autumn and spring. The walls arrive ready-made, so winter weather affects the schedule less than it would with a concrete pool.",
    secs=[
        ("What makes a pool “professional”", """<ul class="ticks"><li>Filter and pump sized for many bathers</li><li>Automatic pH and chlorine dosing for stable water</li><li>Lighting that makes the pool sell in evening photos</li><li>Non-slip steps and a shallow area for families</li></ul>
<p>More about the {{k:automation|automation}} that saves you daily checks.</p>"""),
        ("Rules and certification", """<p>Pools at tourist accommodation have extra obligations compared with private ones, depending on the type and size of the property: information signs, marked depths, hygiene rules. Your engineer will tell you what applies in your case. We design the pool so that it meets them.</p>"""),
        ("One pool or several small ones?", """<p>Many villas prefer a small private pool per suite rather than one shared pool. With {{k:plunge|plunge pools}} this is possible in little space, and building repeats quickly when the walls are identical.</p>{{ph:mosaiko-kai-deck-to-vrady}}"""),
        ("Upkeep during the season", """<p>The membrane needs no grout scrubbing and no painting. Daily water care and vacuuming the floor are enough. If it gets torn by accident, it is repaired locally with a patch of the same material, without emptying the pool.</p>"""),
    ],
    faq=[("Can you finish before May?", "If the paperwork is ready in time, usually yes. That is why it is best to start talking in the autumn."),
         ("Does the membrane cope with many bathers?", "Haogenplast membrane with its protective coating resists abrasion and pool chemicals. With correct water chemistry it stays in good condition for many years."),
         ("Do you also renovate an existing pool at a property?", "Yes, with a new membrane over the old concrete pool. See the renovation page.")],
    gal=["pisina-deck-xaplostres-kipos", "galazio-nero-petrinos-toichos-limnos", "pisina-limnos-nychterini-fotografia"],
    rel=["islands", "automation", "renovation", "kids"])

PAGES["kids"] = S(
    slug="family-pool-shallow-area", short="Family pool", kicker="For families with young children",
    title="Family pool with a shallow area: safe, fun, relaxed",
    desc="Prefab pool with a shallow zone or gentle floor slope for families with young children: wide steps, non-slip membrane, safety cover, fencing. Ask for a survey.",
    h1="A pool with a shallow area: children play, parents relax",
    lead="A three-year-old and a twelve-year-old want different pools. The answer is not two pools, but one pool with the right geometry: a shallow, wide zone at the start and swimming depth further on.",
    ticks=["A shallow zone where children can stand and play", "Wide steps that double as seating", "A cover that locks when you are not there"],
    hero="skalopatia-oloklira-plati",
    answer="A family pool is designed in zones. Full-width steps, then a shallow area of roughly 60–90 cm, and a gentle slope down to the deepest point. Changes in depth are marked with colour in the membrane or along the edge.",
    secs=[
        ("Steps that are a playground", """<p>Small children spend hours on the steps: sitting, climbing down, climbing back up. So we make them wide and low, covered with non-slip membrane. A parent can sit on the top step with water to the waist and stay right next to them.</p>{{ph:skalopatia-lefki-membrani}}"""),
        ("A gentle slope, not a sudden drop", """<p>Where the floor changes depth, it does so gradually, with no “cliff”. A prefab pool allows this without extra work: the slope is shaped in the {{k:dig|base}}, before the membrane goes in.</p>"""),
        ("Safety above all", """<ul class="ticks"><li>A safety cover or a roller that takes weight</li><li>Fencing with a self-closing gate</li><li>A pool alarm, if you want one</li><li>And above all, an adult watching</li></ul>
<p>See the {{k:cover|covers}} we recommend for families.</p>"""),
        ("Warm water for small bodies", """<p>Children get cold faster than adults. A {{k:heatpump|heat pump}} keeps the water at a pleasant temperature so they do not come out shivering after ten minutes.</p>"""),
    ],
    faq=[("What depth is safe for children?", "It depends on their height. In the shallow zone we aim for children to stand comfortably. No depth is safe without supervision."),
         ("Is the membrane slippery?", "The floor membrane is no more slippery than tiles. On the steps we use a special non-slip, textured membrane."),
         ("Can they dive?", "We do not recommend head-first dives in private pools of this depth. We add depth markings and explain this at handover.")],
    gal=["skalopatia-oloklira-plati", "lefki-membrani-tirkouaz-ilios", "inox-skala-tria-skalopatia"],
    rel=["rect", "cover", "size", "chemistry"])

PAGES["swim"] = S(
    slug="counter-current-swimming-pool", short="Counter-current swimming", kicker="For people who swim seriously",
    title="Pool with counter-current swimming: train in a small space",
    desc="Prefab pool with a counter-current swim system: continuous swimming without turns, the right dimensions, depth and pump. For training and rehabilitation.",
    h1="Counter-current swimming: swim for kilometres without ever turning",
    lead="A long lap pool does not fit on every plot. A counter-current system creates a current in the water so you can swim continuously in one place, like a treadmill at the gym.",
    ticks=["Adjustable current strength", "Works in a pool of normal length", "Ideal for training, physiotherapy and fitness"],
    hero="anthraki-membrani-skalopatia-deck",
    answer="A counter-current system is a powerful pump with a nozzle in one short wall. It draws water from the pool and pushes it back hard, creating a current you can set from gentle to demanding.",
    secs=[
        ("The dimensions you need", """<p>For counter-current swimming you do not need much length, but you do need free space in front of and behind your body. Usually a length of around 5–6 m and a depth of about 1.30 m are enough to swim comfortably without touching the floor or the wall.</p>{{tip|The nozzle goes in the middle of the short wall opposite the steps. Plan its position from the start, because it is not easy to move later.}}"""),
        ("How it goes into the wall", """<p>We cut the openings for the nozzle and the suction precisely in the steel walls, before the membrane. The membrane is sealed round the fittings with flanges, as with every inlet.</p>{{ph:skimmer-se-chalyvdino-toichoma}}"""),
        ("Power and noise", """<p>The system's pump only runs while you swim and is switched on by an air button at the edge. Consumption depends on how many hours you use it, not on the size of the pool. The main {{k:pump|filter pump}} stays separate.</p>"""),
        ("Not only for athletes", """<p>Many clients use it for gentle exercise, for rehabilitation after an injury, or simply so the children can play “against the wave”. Combined with {{k:heatpump|warm water}}, the pool becomes a gym for the whole year.</p>"""),
    ],
    faq=[("Can I add it to an existing pool?", "In a membrane pool it can be done, but it means draining, opening the wall and local work on the membrane. It is much simpler to fit it from the start."),
         ("Is the strength adjustable?", "Yes. Most systems have flow or speed control, so they suit beginners and strong swimmers alike."),
         ("Does it need its own plant room?", "Its pump usually goes in the same plant room as the filter, on its own line.")],
    gal=["anthraki-membrani-skalopatia-deck", "skouro-nero-pisinas-deck", "akrofysio-epistrofis-nerou-pisina"],
    rel=["size", "pump", "heatpump", "rect"])

PAGES["spa"] = S(
    slug="spa-pool-hydromassage", short="Spa & hydromassage", kicker="Warm water all year",
    title="Spa pool with hydromassage: a small pool with warm water",
    desc="Prefab spa pool with hydromassage jets, bench and heating: design, depth, equipment and winter use. Free site visit and a written quote.",
    h1="Spa with hydromassage: warm water under the stars",
    lead="A spa is not a plastic hot tub bought off the shelf. It is a small pool, built into the ground with the same materials, with benches, massage jets and warm water, that matches the architecture of the house.",
    ticks=["Benches with water and air jets", "Heating for use in winter too", "Can be linked to the main pool"],
    hero="spa-pisina-kalamoti-pergola-limnos",
    answer="A prefab spa is a pool of a few square metres with a bench or seats 50–70 cm deep, hydromassage jets with their own pump, and heating. It can stand alone or sit next to the main pool, sharing the edge.",
    secs=[
        ("How it is designed", """<p>We start with how many people will sit together. Benches go round the sides or along two of them, and the jets are placed at back and leg height. The membrane covers benches and floor as in any pool.</p>{{ph:spa-pisina-kalamoti-pergola-limnos}}"""),
        ("Massage with water and air", """<p>Two kinds of jet: water jets give a strong, focused flow, while air jets in the floor make bubbles that relax the whole body. The pumps are switched on by an air button at the edge, safe to use from the water.</p>"""),
        ("Heating and cover", """<p>For a spa, heating is essential. A {{k:heatpump|heat pump}} is the most economical option. The real secret to low running costs is the cover: without one, the heat is gone within hours, especially at night.</p>"""),
        ("Spa and pool together", """<p>Many clients choose a small spa in the corner of the main pool that overflows into it. Guests can then move from warm to cool water. The circuit can be shared or separate, depending on use.</p>{{ph:pisina-limnos-nychterini-fotografia}}"""),
    ],
    faq=[("How quickly does it heat up?", "It depends on the volume, the air temperature and the heat pump. Because the volume is small, it heats much faster than a large pool."),
         ("Does it need different water chemistry?", "The same measures as the pool, but checked more often, because warm water and few litres per person shift the values faster."),
         ("Can it go on a terrace?", "With a structural check of the slab, yes. See the rooftop pool page.")],
    gal=["spa-pisina-kalamoti-pergola-limnos", "pisina-limnos-nychterini-fotografia", "galazio-nero-petrinos-toichos-limnos"],
    rel=["plunge", "heatpump", "cover", "automation"])

PAGES["renovation"] = S(
    slug="old-pool-renovation", short="Pool renovation", kicker="Bringing an old pool back to life",
    title="Renovating an old pool with a new PVC membrane",
    desc="Renovation of a concrete pool or one with a worn membrane: a new Haogenplast membrane, usually without breaking tiles, with new steps and fittings. Ask for a visit.",
    h1="Pool renovation: a new look without the jackhammer",
    lead="Tiles coming loose, cracks in the render, water disappearing every day: an old pool does not necessarily need demolishing. A new PVC membrane lines the existing structure and makes it watertight again from scratch.",
    ticks=["In most cases no need to break out the old tiles", "New watertightness over the whole surface", "A chance for new inlets, lights and colour"],
    hero="membrani-gkri-meta-tin-kollisi",
    answer="In a membrane renovation, the old concrete pool becomes a shell. We clean it, repair major irregularities, lay a protective geotextile and weld a PVC membrane on top to the exact shape of the pool.",
    secs=[
        ("Diagnosis first", """<p>At the visit we check the structural condition of the pool, whether there are big cracks or settlement, where it is losing water and what state the pipework is in. If the shell is sound, the membrane solves the leak. If it is not, we will tell you straight.</p>"""),
        ("The renovation steps", """<ul class="ticks"><li>Draining and cleaning, removing loose tiles</li><li>Local repairs and smoothing out irregularities</li><li>New fittings: skimmer, inlets, lights where needed</li><li>Protective geotextile and welding of the membrane</li><li>Filling and restarting the equipment</li></ul>{{ph:membrani-gkri-meta-tin-kollisi}}"""),
        ("And the equipment?", """<p>It is the best moment to swap an old, noisy pump for an {{k:pump|inverter pump}}, fit {{k:lighting|LED lights}} in place of old bulbs, or add {{k:automation|automatic dosing}}. All of it is done with the pool empty, before the membrane.</p>"""),
        ("Pools with an old membrane", """<p>If your pool already has a membrane that is tired or faded, replacing it is even simpler: we remove the old one, check walls and floor, and fit a new one. We also work on pools we did not build.</p>"""),
    ],
    faq=[("How long does a renovation take?", "Usually a few working days on site, once the membrane is ready. We make the membrane to order after an exact measurement."),
         ("Can it be done on a free-form pool?", "Yes, with careful measurement and more welding work on site."),
         ("Does the depth change?", "No, the membrane follows the existing shape. Changing the depth is a different conversation, about local structural work.")],
    gal=["membrani-gkri-meta-tin-kollisi", "proto-nero-membrani-bez", "membrani-mosaiko-gemisma"],
    rel=["liner", "pump", "lighting", "warranty"])

PAGES["islands"] = S(
    slug="prefab-pools-greek-islands", short="Pools on the islands", kicker="Cyclades, Dodecanese, Ionian, North Aegean",
    title="Prefab pools on the Greek islands: how we run the project",
    desc="Prefab pools on Greek islands: shipping materials by ferry, the crew on the island, tanker water, wind and salt. Projects on Limnos, Mykonos, Rhodes, Corfu.",
    h1="A pool on the island: everything travels on one lorry",
    lead="An island project has two challenges: transport, and the time a crew spends away from base. A prefab pool solves both, because all the materials are loaded together and the work on site is short.",
    ticks=["One load with walls, membrane and equipment", "Well-organised work, few days on the island", "Materials that cope with salt and wind"],
    hero="galazio-nero-petrinos-toichos-limnos",
    answer="We have built pools on Limnos, Mykonos, Rhodes, Corfu, Salamina and elsewhere. Experience has taught us to organise the trip, local partners for the dig and the water for the first fill well in advance.",
    secs=[
        ("Transport and organisation", """<p>The steel walls, buttresses, membrane and equipment fit on one lorry. No concrete is needed for the whole pool, only for the ring at the base, which a local contractor usually supplies. That keeps our own crew's days on the island to a minimum.</p>"""),
        ("Water for the first fill", """<p>On many islands the mains cannot fill a pool. We arrange tankers with you from local suppliers, with water suitable for a pool. The volume is worked out in advance so that no extra or missing trips are needed.</p>"""),
        ("Wind, sun and salt", """<p>The meltemi winds push leaves and dust into the pool, so skimmers go on the downwind side. Strong sun fades materials, so we prefer membranes with UV protection. The equipment goes in a covered spot, away from the salt spray.</p>{{ph:pisina-limnos-nychterini-fotografia}}"""),
        ("Where we have worked", """<ul class="chips"><li>Limnos</li><li>Mykonos</li><li>Rhodes</li><li>Corfu</li><li>Salamina</li><li>Oropos</li><li>Trikala</li></ul>
<p>See the photos in our {{k:projects|projects}}. For rental properties on the islands, see also {{k:hotel|pools for hotels}}.</p>"""),
    ],
    faq=[("When should I start to swim this summer?", "In autumn or winter, so the paperwork can go through and the build does not clash with peak ferry season."),
         ("Who looks after the pool when I am away?", "With automation and Wi-Fi you check the filter and chemistry remotely. It is still good to have someone local for the basics."),
         ("Are there extra costs for the islands?", "Yes, the transport and the crew's accommodation. They are listed separately in the quote.")],
    gal=["galazio-nero-petrinos-toichos-limnos", "spa-pisina-kalamoti-pergola-limnos", "pisina-prokat-taratsa-thalassa-sourouro"],
    rel=["hotel", "automation", "liner", "process"])
