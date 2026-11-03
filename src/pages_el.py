"""Greek pages, part 1: navigation, form, home, projects, FAQ, contact, privacy, 404.
Part 2 (pool types: service landing pages) is pages_el2.py, part 3 (materials, planning, care) is pages_el3.py."""

AREA = "Αττική, νησιά και όλη η Ελλάδα"

NAV = [("rect", "Πισίνες"), ("liner", "Μεμβράνη"), ("process", "Διαδικασία"), ("projects", "Έργα"),
       ("faq", "Απορίες"), ("contact", "Επικοινωνία")]

MENU = [
    ("Τύποι πισίνας", [("rect", "Ορθογώνια οικογενειακή"), ("infinity", "Infinity / υπερχείλιση"), ("mini", "Μίνι πισίνα"),
                       ("plunge", "Plunge pool"), ("slope", "Σε επικλινές οικόπεδο"), ("roof", "Σε ταράτσα"),
                       ("hotel", "Για ξενοδοχεία & Airbnb"), ("kids", "Με ρηχή ζώνη για παιδιά"), ("swim", "Με αντίθετη κολύμβηση"),
                       ("spa", "Spa & υδρομασάζ"), ("renovation", "Ανακαίνιση παλιάς πισίνας"), ("islands", "Πισίνες στα νησιά")]),
    ("Υλικά & τεχνικά", [("steel", "Γαλβανισμένος χάλυβας"), ("liner", "Μεμβράνη Haogenplast"), ("filtration", "Φιλτράρισμα"),
                         ("pump", "Αντλία inverter"), ("heatpump", "Αντλία θερμότητας"), ("lighting", "Φωτισμός RGB"),
                         ("automation", "Αυτοματισμοί & Wi-Fi"), ("cover", "Καλύμματα")]),
    ("Σχεδιασμός", [("budget", "Από τι εξαρτάται το κόστος"), ("permit", "Έγκριση μικρής κλίμακας"), ("location", "Πού μπαίνει η πισίνα"),
                    ("size", "Μέγεθος & βάθος"), ("process", "Η διαδικασία βήμα βήμα"), ("dig", "Εκσκαφή & βάση"),
                    ("compare", "Προκάτ, πολυεστέρας ή μπετόν")]),
    ("Μετά την παράδοση", [("opening", "Άνοιγμα την άνοιξη"), ("chemistry", "pH & χλώριο"), ("warranty", "Εγγύηση & σέρβις")]),
    ("Pisina Prokat", [("projects", "Έργα"), ("faq", "Απορίες"), ("contact", "Επικοινωνία")]),
]

FORM = dict(eb="Δωρεάν μελέτη", h="Πείτε μας πού θέλετε την πισίνα. Τα υπόλοιπα τα μετράμε εμείς.",
            card="Ζητήστε γραπτή προσφορά",
            p="Αφήστε όνομα και τηλέφωνο. Σας καλεί ο ίδιος τεχνικός που θα έρθει στον χώρο, όχι τηλεφωνικό κέντρο.",
            perks=["Μας γράφετε ή μας τηλεφωνείτε", "Ερχόμαστε, μετράμε, φωτογραφίζουμε", "Παίρνετε γραπτή κοστολόγηση ανά εργασία"],
            name="Ονοματεπώνυμο", phone="Κινητό ή σταθερό", area="Περιοχή / νησί", type="Τι σας ενδιαφέρει",
            opts=["Καινούργια πισίνα", "Infinity / υπερχείλιση", "Μίνι ή plunge pool", "Spa με υδρομασάζ", "Ανακαίνιση παλιάς πισίνας", "Θέλω πρώτα συμβουλή"],
            msg="Λίγα λόγια για τον χώρο", ph="π.χ. κήπος 10 × 6 μ., ελαφριά κλίση, πρόσβαση από δρόμο",
            send="Στείλτε το αίτημα", alt="Ή στείλτε το ίδιο μήνυμα με",
            note="Τα στοιχεία σας τα βλέπει μόνο ο τεχνικός μας.", privt="Προσωπικά δεδομένα")


def _home(p, B):
    L = lambda k: B.path_of("el", k)  # noqa: E731
    pc = lambda n, s="(min-width: 1000px) 30vw, 100vw": B.pic(n, "el", s, zoom=False)  # noqa: E731
    tiles = [("rect", "pisina-me-gkazon-kai-xylo", "Ορθογώνια οικογενειακή", "Η κλασική πισίνα κήπου, με σκαλοπάτια σε όλο το πλάτος."),
             ("infinity", "infinity-pisina-thea-chorio", "Infinity / υπερχείλιση", "Το νερό στο ύψος του δαπέδου, για οικόπεδα με θέα."),
             ("mini", "mikri-pisina-aulis-thea-kolpos", "Μίνι πισίνα", "Για αυλές και πίσω κήπους από λίγα τετραγωνικά."),
             ("slope", "ypsomeni-pisina-pagkos-maxilaria", "Σε επικλινές οικόπεδο", "Μισή μέσα στο έδαφος, μισή έξω, με πάγκο για κάθισμα."),
             ("spa", "spa-pisina-kalamoti-pergola-limnos", "Spa & υδρομασάζ", "Ζεστό νερό και στόμια μασάζ, όλο τον χρόνο."),
             ("renovation", "membrani-gkri-meta-tin-kollisi", "Ανακαίνιση", "Παλιά πισίνα από μπετόν; Τη ντύνουμε με νέα μεμβράνη.")]
    cards = "".join('<a class="tile" href="%s">%s<span class="tile-t"><b>%s</b><small>%s</small><i>Περισσότερα →</i></span></a>' % (L(k), pc(n), t, s) for k, n, t, s in tiles)
    places = "".join("<span>%s</span>" % x for x in ["Λήμνος", "Μύκονος", "Ρόδος", "Κέρκυρα", "Σαλαμίνα", "Ωρωπός", "Τρίκαλα", "Καλλιθέα", "Βόρεια προάστια"] * 2)
    sw = B.gallery(["haogenplast-white-deigma", "haogenplast-sand-deigma", "haogenplast-navy-blue-deigma", "haogenplast-black-deigma"], "el", "gal sw")
    return """<section class="hero" id="prosfora">
 <div class="hero-bg">{hero}</div>
 <div class="w hero-in">
  <div>
   <p class="kick">Pisina Prokat - Spartakos · {area}</p>
   <h1>Μόνιμη πισίνα προκάτ, <em>με το νερό μέσα σε λίγες εβδομάδες</em></h1>
   <p class="lead">Χαλύβδινα γαλβανισμένα τοιχώματα από το εργοστάσιο, μεμβράνη Haogenplast με εγγύηση δέκα χρόνων και ένα συνεργείο που κάνει όλη τη δουλειά, από τη μέτρηση ως το πρώτο βουτηχτό.</p>
   <ul class="ticks"><li>Επίσκεψη και γραπτή κοστολόγηση χωρίς χρέωση</li><li>Πισίνες έως 50 m² με έγκριση εργασιών μικρής κλίμακας</li><li>Έργα σε Αττική, Κυκλάδες, Δωδεκάνησα, Ιόνιο, Βόρειο Αιγαίο</li></ul>
   <p class="hero-note">Προτιμάτε να μιλήσετε; <a href="tel:+302121048320">212 104 8320</a> ή WhatsApp <a href="https://wa.me/{wa}">693 650 5824</a></p>
  </div>
  {card}
 </div>
 <p class="hero-cap">{hero_cap}</p>
</section>
{trust}
<div class="places" aria-label="Περιοχές όπου έχουμε κατασκευάσει πισίνες"><div class="places-t">{places}</div></div>
<section class="band"><div class="w"><div class="bh"><div><p class="kick">Τι κατασκευάζουμε</p><h2>Μία τεχνολογία, πολλά σχήματα πισίνας</h2></div><a class="more" href="{hotel}">Πισίνες για ξενοδοχεία →</a></div>
<div class="tiles">{cards}</div></div></section>
<section class="band band-mint"><div class="w two">
 <div><p class="kick">Γιατί προκάτ</p><h2>Πισίνα που στήνεται σαν κατασκευή ακριβείας, όχι σαν οικοδομή</h2>
  <p>Η πισίνα από μπετόν χτίζεται επί τόπου: καλούπια, σίδερα, σκυρόδεμα, μέρες αναμονής και στεγάνωση στο τέλος. Η δική μας πισίνα έχει τοιχώματα που κόβονται και διπλώνονται στο εργοστάσιο. Στο οικόπεδο βιδώνονται, αλφαδιάζονται και δένουν με ένα στεφάνι από μπετόν στη βάση. Η στεγανότητα δεν εξαρτάται από τον σοβά αλλά από μια συγκολλημένη μεμβράνη PVC.</p>
  <ul class="ticks"><li>Λιγότερες μέρες με συνεργεία στο σπίτι σας</li><li>Ελάχιστα μπάζα και λιγότερα φορτηγά στον δρόμο</li><li>Όταν περάσουν τα χρόνια, αλλάζει μόνο η μεμβράνη</li></ul>
  <p><a class="more" href="{compare}">Σύγκριση με πολυεστέρα και μπετόν →</a></p></div>
 <div class="mosaic">{m1}{m2}{m3}</div>
</div></section>
<section class="band band-pine"><div class="w">
 <div class="bh"><div><p class="kick">Η διαδικασία</p><h2>Πέντε σταθμοί από το πρώτο τηλεφώνημα ως το νερό</h2></div><a class="more" href="{process}">Αναλυτικά βήμα βήμα →</a></div>
 <ol class="proc"><li><b>Συζήτηση</b>Μας στέλνετε φωτογραφίες, μας λέτε τι ονειρεύεστε.</li><li><b>Επίσκεψη</b>Μετράμε κλίσεις, πρόσβαση, παροχές.</li><li><b>Κοστολόγηση</b>Γραπτή, με σχέδιο και κάθε εργασία ξεχωριστά.</li><li><b>Κατασκευή</b>Εκσκαφή, τοιχώματα, σωληνώσεις, μεμβράνη.</li><li><b>Παράδοση</b>Γέμισμα, ρύθμιση και εκπαίδευση στη χρήση.</li></ol>
</div></section>
<section class="band"><div class="w two">
 <div>{liner_fig}</div>
 <div><p class="kick">Μεμβράνη Haogenplast</p><h2>Ο τόνος του νερού είναι επιλογή, όχι τύχη</h2>
  <p>Η μεμβράνη είναι το μόνο που βλέπει το μάτι κάτω από το νερό. Λευκή δίνει έντονο τιρκουάζ, χρώμα άμμου κάνει το νερό να μοιάζει με ακρογιαλιά, ανθρακί και μαύρη το βαθαίνουν σε σμαραγδί ή σχεδόν καθρέφτη. Στην επίσκεψη φέρνουμε δείγματα και τα κοιτάτε στο φως του δικού σας κήπου.</p>
  <p><a class="more" href="{liner}">Σειρές και χρώματα μεμβράνης →</a></p></div>
</div>
<div class="w" style="margin-top:36px">{sw}</div></section>
{reviews}
<section class="band"><div class="w two">
 <div class="card"><p class="kick">Πριν αποφασίσετε</p><h2>Οδηγοί που θα σας γλιτώσουν από λάθη</h2>
  <ul class="ticks"><li><a href="{permit}">Τι χαρτιά χρειάζεται μια πισίνα έως 50 m²</a></li><li><a href="{budget}">Τι ανεβάζει και τι κατεβάζει το κόστος</a></li><li><a href="{location}">Πού να μπει η πισίνα στο οικόπεδο</a></li><li><a href="{size}">Τι μέγεθος και βάθος να διαλέξω</a></li><li><a href="{heatpump}">Πώς κολυμπάτε από τον Απρίλιο</a></li><li><a href="{chemistry}">pH και χλώριο χωρίς άγχος</a></li></ul></div>
 <div><p class="kick">Έργα</p><h2>Λίγες από τις πισίνες που παραδώσαμε</h2>{gal}<p style="margin-top:18px"><a class="more" href="{erga}">Όλες οι φωτογραφίες έργων →</a></p></div>
</div></section>
""".format(area="Αττική & νησιά", wa=B.WA, card=B.form_card("el", "Δωρεάν επίσκεψη & προσφορά"),
           trust=B.trust("el"), reviews=B.reviews("el"), places=places, cards=cards, sw=sw,
           hero=B.pic("pisina-prokat-taratsa-thalassa-sourouro", "el", "100vw", eager=True, zoom=False),
           hero_cap=B.PHOTOS["pisina-prokat-taratsa-thalassa-sourouro"][0],
           m1=B.fig("chalyvdina-panels-sti-seira", "el", "(min-width: 1000px) 30vw, 100vw", "gfig"),
           m2=B.fig("lefki-membrani-prin-to-nero", "el", "(min-width: 1000px) 15vw, 50vw", "gfig"),
           m3=B.fig("lefki-membrani-tirkouaz-ilios", "el", "(min-width: 1000px) 15vw, 50vw", "gfig"),
           liner_fig=B.fig("membrani-mosaiko-gemisma", "el"),
           gal=B.gallery(["galazio-nero-petrinos-toichos-limnos", "infinity-pisina-skouri-membrani"], "el", "gal gal-2"),
           hotel=L("hotel"), compare=L("compare"), process=L("process"), liner=L("liner"), erga=L("projects"),
           permit=L("permit"), budget=L("budget"), location=L("location"), size=L("size"), heatpump=L("heatpump"), chemistry=L("chemistry"))


HOME = dict(path="/", title="Πισίνες προκάτ με γραπτή προσφορά | Pisina Prokat - Spartakos",
            desc="Μόνιμες πισίνες προκάτ από γαλβανισμένο χάλυβα με μεμβράνη Haogenplast. Infinity, μίνι, spa, ανακαίνιση. Δωρεάν επίσκεψη και γραπτή προσφορά.",
            h1="Πισίνες προκάτ", short="Αρχική", hero="pisina-prokat-taratsa-thalassa-sourouro", body=_home, cls="home", form_id="prosfora-2",
            form_title="Ας δούμε μαζί τον χώρο σας",
            faq=[("Σε πόσο καιρό θα έχω πισίνα;", "Η δουλειά στο οικόπεδο κρατάει λίγες εβδομάδες, επειδή τα τοιχώματα έρχονται έτοιμα και δεν περιμένουμε να ωριμάσει σκυρόδεμα σε όλη την πισίνα. Πριν από αυτό μετράει ο χρόνος για τα χαρτιά. Το πρόγραμμα το γράφουμε στην προσφορά."),
                 ("Γιατί δεν βλέπω τιμές;", "Γιατί δύο πισίνες ίδιων διαστάσεων μπορεί να έχουν εντελώς άλλο κόστος, ανάλογα με το έδαφος, την πρόσβαση και τον εξοπλισμό. Προτιμάμε να σας δώσουμε έναν αριθμό που ισχύει, γραπτά, μετά την επίσκεψη."),
                 ("Έρχεστε και σε νησιά;", "Ναι. Έχουμε στήσει πισίνες σε Λήμνο, Μύκονο, Ρόδο, Κέρκυρα και Σαλαμίνα. Τα υλικά ταξιδεύουν εύκολα με το πλοίο."),
                 ("Τι καλύπτει η εγγύηση;", "Η μεμβράνη Haogenplast έχει γραπτή εγγύηση δέκα ετών από τον κατασκευαστή. Ο εξοπλισμός έχει την εγγύηση της κάθε μάρκας και την κατασκευή τη στηρίζουμε εμείς.")],
            faq_title="Τέσσερις απορίες που ακούμε πρώτες")


def _projects(p, B):
    groups = [("Τελειωμένες πισίνες σε κήπους", ["galazio-nero-petrinos-toichos-limnos", "pisina-me-gkazon-kai-xylo", "pisina-deck-xaplostres-kipos",
                                                 "skouro-nero-pisinas-deck", "anthraki-membrani-skalopatia-deck", "pisina-prokat-taratsa-thalassa-sourouro"]),
              ("Infinity, spa και πισίνες πάνω από το έδαφος", ["infinity-pisina-skouri-membrani", "infinity-pisina-thea-chorio", "spa-pisina-kalamoti-pergola-limnos",
                                                                "ypsomeni-pisina-pagkos-maxilaria", "ypsomeni-pisina-xylo-nychta", "schara-kanaliou-infinity-leptomereia"]),
              ("Μετά τη δύση", ["pisina-limnos-nychterini-fotografia", "provoleis-led-nychta-pisina", "mosaiko-kai-deck-to-vrady"]),
              ("Η κατασκευή από μέσα", ["chalyvdina-panels-sti-seira", "panels-kai-solinoseis-ekskafi", "trigones-antiridies-panels",
                                        "pyzmenas-pisinas-etoimos", "skalopatia-gonia-prin-membrani", "skeletos-ypsomenis-pisinas-solines",
                                        "metalliko-kanali-yperxeilisis-ergo", "skimmer-se-chalyvdino-toichoma", "deck-se-kataskevi-mprosta-spiti"]),
              ("Μεμβράνη, σκαλοπάτια, χείλος", ["membrani-gkri-meta-tin-kollisi", "skalopatia-lefki-membrani", "skalopatia-oloklira-plati",
                                                "membrani-mosaiko-gemisma", "proto-nero-membrani-bez", "akrofysio-epistrofis-nerou-pisina",
                                                "inox-skala-tria-skalopatia", "marmarino-cheilos-pisinas", "xylino-cheilos-pisinas-konta"])]
    out = """<section class="phero phero-plain"><div class="w phero-in">{crumbs}<p class="kick">Έργα</p><h1>Φωτογραφίες από πισίνες προκάτ που κατασκευάσαμε</h1>
<p class="lead">Πραγματικές πισίνες, όχι renders: από τη Λήμνο ως την Κέρκυρα, τελειωμένες, φωτισμένες τη νύχτα και στη μέση της κατασκευής. Πατήστε σε όποια θέλετε για να τη δείτε μεγάλη.</p>
<div class="cta"><a class="pill" href="#prosfora">Θέλω κι εγώ προσφορά<i aria-hidden="true">→</i></a><a class="pill pill-glass" href="https://wa.me/{wa}">{wai}WhatsApp</a></div></div></section>""".format(
        crumbs=B.crumbs(p), wa=B.WA, wai=B.WA_ICON)
    for i, (h, names) in enumerate(groups):
        out += '<section class="band%s"><div class="w"><h2>%s</h2>%s</div></section>' % (" band-mint" if i % 2 else "", h, B.gallery(names, "el"))
    out += B.trust("el") + B.reviews("el")
    return out


PAGES = {"home": HOME}

PAGES["projects"] = dict(
    slug="fotografies-ergon", short="Έργα", title="Φωτογραφίες έργων: πισίνες προκάτ | Pisina Prokat - Spartakos",
    desc="Φωτογραφίες από πισίνες προκάτ που κατασκευάσαμε: Λήμνος, infinity, spa, πισίνες πάνω από το έδαφος, νυχτερινός φωτισμός και στάδια κατασκευής.",
    h1="Έργα", hero="mosaiko-kai-deck-to-vrady", body=_projects,
    rel=["infinity", "spa", "slope", "islands"])


def _faq(p, B):
    return """<section class="phero phero-plain"><div class="w phero-in">{crumbs}<p class="kick">Απορίες</p><h1>Απορίες για πισίνες προκάτ, με ευθείες απαντήσεις</h1>
<p class="lead">Ό,τι μας ρωτάνε πιο συχνά στο τηλέφωνο και στην πρώτη επίσκεψη. Αν δεν βρείτε τη δική σας ερώτηση, στείλτε τη στο WhatsApp.</p></div></section>""".format(crumbs=B.crumbs(p))


PAGES["faq"] = dict(
    slug="syxnes-apories", short="Απορίες", title="Απορίες για πισίνα προκάτ: απαντήσεις | Pisina Prokat - Spartakos",
    desc="Απαντήσεις για πισίνες προκάτ: αντοχή, χαρτιά, διάρκεια εργασιών, μεμβράνη, ρεύμα, πρώτο γέμισμα, χειμώνας, εγγύηση και πώς κοστολογείται.",
    h1="Απορίες", hero="proto-nero-membrani-bez", body=_faq, faq_title="Οι ερωτήσεις",
    faq=[("Τι σημαίνει «πισίνα προκάτ»;", 'Μόνιμη, χωνευτή πισίνα με τοιχώματα από γαλβανισμένο χάλυβα, φτιαγμένα στο εργοστάσιο, και στεγάνωση με μεμβράνη PVC. Δεν είναι φουσκωτή ούτε φορητή. Δείτε <a href="/galvanismenos-chalyvas-pisinas/">τα τοιχώματα από κοντά</a>.'),
         ("Αντέχει όσο μια πισίνα από μπετόν;", "Τα τοιχώματα δεν έρχονται σε επαφή με το νερό, γιατί ανάμεσα υπάρχει η μεμβράνη, και ο γαλβανισμός τα προστατεύει από το χώμα. Η κατασκευή κρατάει δεκαετίες. Η μεμβράνη έχει εγγύηση δέκα ετών και συνήθως ζει περισσότερο."),
         ("Χρειάζεται οικοδομική άδεια;", 'Για επιφάνεια νερού έως 50 m² συνήθως αρκεί έγκριση εργασιών μικρής κλίμακας, που την καταθέτει μηχανικός. Περισσότερα στη σελίδα <a href="/egkrisi-mikris-klimakas-pisina/">έγκριση μικρής κλίμακας</a>.'),
         ("Πόσες μέρες είναι το συνεργείο στο σπίτι;", 'Λίγες εβδομάδες, ανάλογα με το μέγεθος, το έδαφος και τον εξοπλισμό. Δείτε <a href="/diadikasia-kataskevis-pisinas/">τη διαδικασία</a>.'),
         ("Γίνεται καμπύλη ή ελεύθερο σχήμα;", "Τα τοιχώματα δίνουν ευθείες γραμμές και ορθές γωνίες. Φτιάχνουμε ορθογώνιες πισίνες, σχήμα Γ και πισίνες με εσοχές για σκαλοπάτια ή πάγκους. Η μεμβράνη κόβεται στο ακριβές σχήμα."),
         ("Πόσο βαθιά να τη φτιάξω;", 'Για οικογένειες προτείνουμε 1,20 έως 1,50 μ. Πιο ρηχά για plunge pool και spa. Δείτε <a href="/megethos-kai-vathos-pisinas/">μέγεθος και βάθος</a>.'),
         ("Θα ανέβει πολύ ο λογαριασμός ρεύματος;", 'Ο βασικός καταναλωτής είναι η αντλία. Με αντλία inverter που δουλεύει σε χαμηλές στροφές τις περισσότερες ώρες, η κατανάλωση πέφτει πολύ. Δείτε <a href="/antlia-inverter-pisinas/">αντλία inverter</a>.'),
         ("Από πού θα έρθει το νερό του πρώτου γεμίσματος;", "Από το δίκτυο, από γεώτρηση ή με βυτίο. Ο όγκος βγαίνει από μήκος × πλάτος × μέσο βάθος: μια πισίνα 7 × 3,5 μ. με μέσο βάθος 1,35 μ. θέλει περίπου 33 κυβικά."),
         ("Αδειάζει τον χειμώνα;", 'Όχι. Μένει γεμάτη, με χαμηλωμένη στάθμη, προστατευμένες σωληνώσεις και κάλυμμα. Την άνοιξη ακολουθεί το <a href="/anoigma-pisinas-tin-anoixi/">άνοιγμα</a>.'),
         ("Κάνετε πισίνες σε νησιά;", 'Ναι, συχνά. Δείτε <a href="/pisines-prokat-sta-nisia/">πισίνες στα νησιά</a>.'),
         ("Πώς μαθαίνω το κόστος;", 'Με γραπτή προσφορά μετά την επίσκεψη. Δεν δίνουμε τιμές «από». Δείτε <a href="/kostos-pisinas-prokat/">από τι εξαρτάται το κόστος</a>.'),
         ("Αναλαμβάνετε πισίνα που έφτιαξε άλλος;", 'Ναι, για ανακαίνιση με νέα μεμβράνη, αφού δούμε σε τι κατάσταση είναι τα τοιχώματα. Δείτε <a href="/anakainisi-palias-pisinas/">ανακαίνιση</a>.')],
    rel=["budget", "permit", "process", "warranty"])


def _contact(p, B):
    return """<section class="phero phero-plain"><div class="w phero-in">{crumbs}<p class="kick">Επικοινωνία</p><h1>Επικοινωνία με την Pisina Prokat - Spartakos</h1>
<p class="lead">Ο γρηγορότερος τρόπος: δύο τρεις φωτογραφίες από το σημείο στο WhatsApp ή στο Viber, με την περιοχή και περίπου τις διαστάσεις. Συνήθως απαντάμε την ίδια μέρα.</p>
<div class="cta"><a class="pill" href="tel:{tel}">Κλήση {phone}<i aria-hidden="true">→</i></a><a class="pill pill-glass" href="https://wa.me/{wa}">{wai}WhatsApp {mobile}</a></div></div></section>
<section class="band"><div class="w contact-g">
 <div class="card"><h2>Πώς θα μας βρείτε</h2><p><b>Σταθερό:</b> <a href="tel:{tel}">{phone}</a><br><b>Κινητό, WhatsApp, Viber:</b> <a href="https://wa.me/{wa}">{mobile}</a><br><b>Email:</b> <a href="mailto:{email}">{email}</a><br><b>Ωράριο:</b> Δευτέρα έως Σάββατο, 8:00–20:00</p>
 <p><b>Γραφείο:</b> {addr}</p><p>Οι πισίνες κατασκευάζονται στον δικό σας χώρο, σε όλη τη χώρα.</p>
 <ul class="chips"><li>Αθήνα & Αττική</li><li>Σαλαμίνα</li><li>Κυκλάδες</li><li>Δωδεκάνησα</li><li>Επτάνησα</li><li>Βόρειο Αιγαίο</li><li>Θεσσαλία</li></ul></div>
 <div><iframe class="map" title="Χάρτης γραφείου" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q=SPARTAKOS%20PISINA%20%CE%9E%CE%B5%CE%BD%CE%BF%CF%86%CF%8E%CE%BD%CF%84%CE%BF%CF%82%20112%20%CE%9A%CE%B1%CE%BB%CE%BB%CE%B9%CE%B8%CE%AD%CE%B1&output=embed"></iframe>
 <p class="small"><a href="{maps}" rel="noopener">Άνοιγμα στο Google Maps</a></p></div>
</div></section>""".format(crumbs=B.crumbs(p), tel=B.PHONE_TEL, phone=B.PHONE, wa=B.WA, wai=B.WA_ICON, mobile=B.MOBILE, email=B.EMAIL,
                           addr=B.ADDR["el"], maps=B.MAPS)


PAGES["contact"] = dict(
    slug="epikoinonia", short="Επικοινωνία", title="Επικοινωνία για πισίνα προκάτ | Pisina Prokat - Spartakos",
    desc="Τηλέφωνο, WhatsApp, Viber και email για πισίνα προκάτ. Στείλτε φωτογραφίες του χώρου και κλείστε δωρεάν επίσκεψη με γραπτή προσφορά.",
    h1="Επικοινωνία", hero="schara-kanaliou-infinity-leptomereia", body=_contact)


PAGES["privacy"] = dict(
    slug="prosopika-dedomena", short="Προσωπικά δεδομένα", title="Προσωπικά δεδομένα και φωτογραφίες | Pisina Prokat - Spartakos",
    desc="Τι κάνουμε με τα στοιχεία που στέλνετε από τη φόρμα προσφοράς και με ποιους όρους μπορούν να χρησιμοποιηθούν οι φωτογραφίες του ιστότοπου.",
    h1="Προσωπικά δεδομένα", hero="skeletos-ypsomenis-pisinas-solines", no_form=True,
    body="""<section class="phero phero-plain"><div class="w phero-in"><h1>Προσωπικά δεδομένα και φωτογραφίες</h1></div></section>
<section class="band"><div class="w prose">
<h2>Υπεύθυνος</h2><p>Ο ιστότοπος «Pisina Prokat - Spartakos» ανήκει στην επιχείρηση Πισίνες Σπάρτακος, Ξενοφώντος 112, 176 74 Καλλιθέα, email pisina.gr@gmail.com.</p>
<h2>Ποια στοιχεία κρατάμε</h2><p>Μόνο όσα γράφετε εσείς στη φόρμα: όνομα, τηλέφωνο, περιοχή, το είδος της πισίνας και το μήνυμά σας. Φτάνουν με email στον τεχνικό μας για να σας απαντήσει. Δεν τα πουλάμε και δεν τα δίνουμε σε άλλους.</p>
<p>Δεν χρησιμοποιούμε cookies παρακολούθησης ή διαφημιστικά εργαλεία. Οι γραμματοσειρές έρχονται από το Google Fonts και ο χάρτης από το Google Maps, με τους δικούς τους όρους.</p>
<p>Για να σβηστούν τα στοιχεία σας, αρκεί ένα email στο pisina.gr@gmail.com.</p>
<h2 id="photos">Φωτογραφίες</h2><p>Οι φωτογραφίες έργων ανήκουν στην επιχείρηση Πισίνες Σπάρτακος. Μπορείτε να τις μοιραστείτε με σύνδεσμο προς αυτή τη σελίδα. Για οποιαδήποτε άλλη χρήση ζητήστε άδεια από τη σελίδα <a href="/epikoinonia/">επικοινωνίας</a>. Οι φωτογραφίες με την ένδειξη «φωτογραφία κατασκευαστή» είναι της Haogenplast και δείχνουν τις σειρές μεμβράνης της.</p>
</div></section>""")

NOT_FOUND = dict(title="Η σελίδα δεν υπάρχει | Pisina Prokat - Spartakos", desc="Αυτή η διεύθυνση δεν υπάρχει. Δείτε τις πισίνες προκάτ μας ή ζητήστε γραπτή προσφορά για τον χώρο σας.",
                 h1="Η σελίδα δεν υπάρχει", hero="lefki-membrani-tirkouaz-ilios",
                 body="""<section class="phero phero-plain"><div class="w phero-in"><h1>Η σελίδα δεν υπάρχει</h1><p class="lead">Ίσως άλλαξε η διεύθυνση. Πηγαίνετε στην {{k:home|αρχική}}, στα {{k:projects|έργα}} ή ζητήστε προσφορά παρακάτω.</p></div></section>""")

from pages_el2 import PAGES as _P2  # noqa: E402
from pages_el3 import PAGES as _P3  # noqa: E402
PAGES.update(_P2)
PAGES.update(_P3)
