// Worker "prokat-pisina": since 2026-12-26 this site is merged into the main site spartakos-pisina.com.
// The owner chose one strong site instead of several similar ones (Google treats a group of near-identical
// sites with the same phone and address as a doorway network). Every request gets a permanent 301
// to the closest page of the main site, so links and Google signals move there.
// The old pages stay in site/ and in git history; to undo, restore worker.js from git.

const MAIN = "https://spartakos-pisina.com";

// old path on this site -> page of spartakos-pisina.com
const TARGET = {
  "/": "/mikri-pisina-avli/",
  "/aftomatismoi-pisinas-wifi/": "/aftomatos-elegchos-ph-chloriou/",
  "/anakainisi-palias-pisinas/": "/anakainisi-pisinas-prokat/",
  "/anoigma-pisinas-tin-anoixi/": "/anoigma-pisinas-anoixi/",
  "/antlia-inverter-pisinas/": "/antlia-metavlitis-taxititas/",
  "/antlia-thermotitas-pisinas/": "/antlia-thermotitas-pisinas/",
  "/cocktail-pool-pisina/": "/mikri-pisina-avli/",
  "/diadikasia-kataskevis-pisinas/": "/kataskevi-pisinas-prokat-vimata/",
  "/diastaseis-mikris-pisinas/": "/megethi-pisinas-prokat/",
  "/eggyisi-kai-service-pisinas/": "/service/",
  "/egkrisi-mikris-klimakas-pisina/": "/egkrisi-mikris-klimakas-pisina/",
  "/ekskafi-kai-vasi-pisinas/": "/ekskafi-pisinas/",
  "/en/": "/en/mikri-pisina-avli/",
  "/en/cocktail-pool/": "/en/mikri-pisina-avli/",
  "/en/contact/": "/en/contacts/",
  "/en/counter-current-swimming-pool/": "/en/antitheti-kolymvisi/",
  "/en/family-pool-shallow-area/": "/en/oikogeneiaki-pisina/",
  "/en/galvanised-steel-pool-walls/": "/en/metallika-panels-pisinas/",
  "/en/haogenplast-pool-membrane/": "/en/liner-haogenplast/",
  "/en/how-a-prefab-pool-is-built/": "/en/kataskevi-pisinas-prokat-vimata/",
  "/en/inverter-pool-pump/": "/en/antlia-metavlitis-taxititas/",
  "/en/opening-the-pool-in-spring/": "/en/anoigma-pisinas-anoixi/",
  "/en/plunge-pool/": "/en/mini-pisina/",
  "/en/pool-automation-wifi/": "/en/aftomatos-elegchos-ph-chloriou/",
  "/en/pool-covers/": "/en/kalymma-pisinas/",
  "/en/pool-excavation-and-base/": "/en/ekskafi-pisinas/",
  "/en/pool-filtration/": "/en/filtro-pisinas/",
  "/en/pool-heat-pump/": "/en/antlia-thermotitas-pisinas/",
  "/en/pool-on-sloping-plot/": "/en/pisina-se-epiklines-oikopedo/",
  "/en/pool-ph-and-chlorine/": "/en/ph-pisinas/",
  "/en/pool-size-and-depth/": "/en/vathos-pisinas/",
  "/en/prefab-pool-cost/": "/en/kostos-pisinas/",
  "/en/prefab-vs-fibreglass-vs-concrete/": "/en/typoi-pisinas-kataskevi/",
  "/en/privacy/": "/en/privacy-policy/",
  "/en/project-photos/": "/en/ta-erga-mas/",
  "/en/questions/": "/en/syxnes-erotiseis/",
  "/en/rectangular-prefab-pool/": "/en/pisines-prokat/",
  "/en/rgb-pool-lighting/": "/en/fotismos-pisinas/",
  "/en/rooftop-pool/": "/en/pisina-se-polykatoikia/",
  "/en/small-courtyard-pool/": "/en/mini-pisina/",
  "/en/small-pool-care/": "/en/syntirisi-pisinas/",
  "/en/small-pool-sizes/": "/en/megethi-pisinas-prokat/",
  "/en/small-scale-works-permit/": "/en/egkrisi-mikris-klimakas-pisina/",
  "/en/spa-pool-hydromassage/": "/en/mini-pisina/",
  "/en/warranty-and-service/": "/en/service/",
  "/en/where-to-put-a-pool/": "/en/thesi-pisinas-ston-kipo/",
  "/epikoinonia/": "/contacts/",
  "/filtrarisma-nerou-pisinas/": "/filtro-pisinas/",
  "/fotismos-pisinas-rgb/": "/fotismos-pisinas/",
  "/fotografies-ergon/": "/ta-erga-mas/",
  "/galvanismenos-chalyvas-pisinas/": "/metallika-panels-pisinas/",
  "/kalymmata-pisinas/": "/kalymma-pisinas/",
  "/kostos-pisinas-prokat/": "/kostos-pisinas/",
  "/megethos-kai-vathos-pisinas/": "/vathos-pisinas/",
  "/membrani-haogenplast-pisinas/": "/liner-haogenplast/",
  "/mini-pisina-prokat/": "/mini-pisina/",
  "/orthogonia-pisina-prokat/": "/pisines-prokat/",
  "/ph-kai-chlorio-pisinas/": "/ph-pisinas/",
  "/pisina-antitheti-kolymvisi/": "/antitheti-kolymvisi/",
  "/pisina-gia-xenodocheio-airbnb/": "/pisina-xenodocheiou/",
  "/pisina-infinity-yperxeilisis/": "/pisines-me-kanali-ypercheilisis/",
  "/pisina-me-richi-zoni-paidia/": "/oikogeneiaki-pisina/",
  "/pisina-se-epiklines-oikopedo/": "/pisina-se-epiklines-oikopedo/",
  "/pisina-se-taratsa/": "/pisina-se-polykatoikia/",
  "/pisines-prokat-sta-nisia/": "/pisines-prokat-nisia/",
  "/plunge-pool-pisina/": "/mini-pisina/",
  "/prokat-polyesteras-i-beton/": "/typoi-pisinas-kataskevi/",
  "/prosopika-dedomena/": "/privacy-policy/",
  "/spa-pisina-ydromasaz/": "/mini-pisina/",
  "/syntirisi-mikris-pisinas/": "/syntirisi-pisinas/",
  "/syxnes-apories/": "/syxnes-erotiseis/",
  "/thesi-pisinas-sto-oikopedo/": "/thesi-pisinas-ston-kipo/"
};

export default {
  async fetch(request) {
    const url = new URL(request.url);
    let path = url.pathname;
    if (!path.endsWith("/") && !/\.[a-z0-9]+$/i.test(path)) path += "/";
    const target = TARGET[path] || (path === "/robots.txt" ? path : /^\/sitemap.*\.xml$/.test(path) ? "/sitemap.xml"
      : path === "/en" || path.startsWith("/en/") ? "/en/" : "/");
    return new Response(null, { status: 301, headers: { Location: MAIN + target, "Cache-Control": "public, max-age=86400" } });
  },
};
