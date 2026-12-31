const SOURCE = "donnees/tableau.json";
const RELECTURE = 60_000;
const RETARD_MINUTES = 15;

const trouver = (id) => document.getElementById(id);
const euros = new Intl.NumberFormat("fr-FR", { style: "currency", currency: "EUR" });
const pourcent = new Intl.NumberFormat("fr-FR", { signDisplay: "exceptZero", minimumFractionDigits: 1, maximumFractionDigits: 1 });
const nombre = new Intl.NumberFormat("fr-FR", { maximumFractionDigits: 2, minimumFractionDigits: 2 });
const jour = new Intl.DateTimeFormat("fr-FR", { day: "numeric", month: "long", year: "numeric" });

let tableau = null;
let joursAffiches = 252;

function creer(balise, classe, texte = "") {
  const element = document.createElement(balise);
  element.className = classe;
  element.textContent = texte;
  return element;
}

function tracerCourbe(points, reference = []) {
  const prix = points.map(([, valeur]) => valeur);
  const [bas, haut] = [Math.min(...prix, ...reference), Math.max(...prix, ...reference)];
  const x = (i) => (i / Math.max(points.length - 1, 1)) * 100;
  const y = (valeur) => 96 - ((valeur - bas) / (haut - bas || 1)) * 92;

  const svg = document.createElementNS("http://www.w3.org/2000/svg", "svg");
  svg.setAttribute("viewBox", "0 0 100 100");
  svg.setAttribute("preserveAspectRatio", "none");
  svg.setAttribute("role", "img");
  svg.setAttribute("aria-label", `De ${nombre.format(prix[0])} à ${nombre.format(prix.at(-1))}`);

  const tracer = (valeurs, classe) => {
    const ligne = document.createElementNS(svg.namespaceURI, "polyline");
    ligne.setAttribute("class", classe);
    ligne.setAttribute("points", valeurs.map((valeur, i) => `${x(i)},${y(valeur)}`).join(" "));
    svg.append(ligne);
  };

  const aire = document.createElementNS(svg.namespaceURI, "polygon");
  aire.setAttribute("class", "aire");
  aire.setAttribute("points", `0,100 ${prix.map((valeur, i) => `${x(i)},${y(valeur)}`).join(" ")} 100,100`);
  svg.append(aire);

  tracer(reference, "versements");
  tracer(prix, "ligne");
  return svg;
}

function lirePoint(points, i) {
  const [date, prix] = points[i];
  const evolution = (prix / points[0][1] - 1) * 100;
  trouver("lecture").textContent =
    `${euros.format(prix)} le ${jour.format(new Date(date))}, ${pourcent.format(evolution)} % sur la période`;
}

function suivreDoigt(svg, points) {
  const curseur = document.createElementNS(svg.namespaceURI, "line");
  curseur.setAttribute("class", "curseur");
  curseur.setAttribute("y1", 0);
  curseur.setAttribute("y2", 100);

  svg.addEventListener("pointermove", (evenement) => {
    const cadre = svg.getBoundingClientRect();
    const part = Math.min(Math.max((evenement.clientX - cadre.left) / cadre.width, 0), 1);
    const i = Math.round(part * (points.length - 1));
    const x = (i / Math.max(points.length - 1, 1)) * 100;
    curseur.setAttribute("x1", x);
    curseur.setAttribute("x2", x);
    svg.append(curseur);
    lirePoint(points, i);
  });

  svg.addEventListener("pointerleave", () => {
    curseur.remove();
    lirePoint(points, points.length - 1);
  });
}

function afficherMonde() {
  const points = tableau.reference.slice(-joursAffiches);
  const svg = tracerCourbe(points);
  suivreDoigt(svg, points);
  trouver("courbe-monde").replaceChildren(svg);
  lirePoint(points, points.length - 1);
}

function creerPlacement({ nom, parts, investi, valeur, gain, gain_pourcent }) {
  const ligne = creer("li", "placement");
  const signe = gain > 0 ? "+" : "";
  ligne.append(
    creer("strong", "", nom),
    creer("strong", "", euros.format(valeur)),
    creer("span", "aide", `${parts} part${parts > 1 ? "s" : ""}, ${euros.format(investi)} investis`),
    creer("span", gain < 0 ? "perte" : "gain", `${signe}${euros.format(gain)} (${pourcent.format(gain_pourcent)} %)`),
  );
  return ligne;
}

function animerValeur(element, arrivee) {
  const depart = Number(element.dataset.valeur ?? 0);
  const duree = matchMedia("(prefers-reduced-motion: reduce)").matches ? 1 : 1200;
  const debut = performance.now();
  element.dataset.valeur = arrivee;

  requestAnimationFrame(function avancer(instant) {
    const progres = Math.min(Math.max((instant - debut) / duree, 0), 1);
    const douceur = 1 - (1 - progres) ** 3;
    element.textContent = euros.format(depart + (arrivee - depart) * douceur);
    if (progres < 1) requestAnimationFrame(avancer);
  });
}

function afficherCompte({ valeur, verse, especes, placements = [] }) {
  const gain = valeur - verse;
  animerValeur(trouver("valeur"), valeur);
  trouver("gain").textContent =
    `${euros.format(Math.abs(gain))} de ${gain < 0 ? "moins" : "plus"} que l'argent versé`;

  const details = { "Versé": euros.format(verse), "En attente": euros.format(especes) };
  trouver("details").replaceChildren(
    ...Object.entries(details).map(([nom, contenu]) => {
      const bloc = creer("div", "");
      bloc.append(creer("dt", "", nom), creer("dd", "", contenu));
      return bloc;
    }),
  );
  trouver("placements").replaceChildren(...placements.map(creerPlacement));
}

function creerPart({ nom, part, objectif }) {
  const ligne = creer("li", "part");
  const barre = creer("span", "remplissage");
  const repere = creer("span", "objectif");
  const jauge = creer("span", "jauge");
  barre.style.width = `${Math.min(part, 100)}%`;
  repere.style.left = `${objectif}%`;
  jauge.append(barre, repere);
  ligne.append(creer("span", "nom", nom), jauge, creer("span", "aide", `${part} %, objectif ${objectif} %`));
  return ligne;
}

function remplirTasse(repartition) {
  const verre = trouver("verre");
  if (!verre.children.length) {
    verre.append(...repartition.map((_, i) => creer("span", `couche couche-${i}`)));
    verre.getBoundingClientRect();
  }
  repartition.forEach(({ part }, i) => { verre.children[i].style.height = `${part}%`; });
}

function afficherConseil({ conseil = "", repartition = [] }) {
  const [decision, ...suite] = conseil.split("\n");
  trouver("decision").textContent = decision;
  trouver("conseil").textContent = suite.join("\n");
  remplirTasse(repartition);
  trouver("repartition").replaceChildren(...repartition.map(creerPart));
}

function afficherHistorique(historique) {
  const jours = Object.keys(historique).sort();
  if (jours.length < 2) {
    trouver("courbe-compte").textContent = "La courbe apparaîtra dès le deuxième jour.";
    return;
  }

  const valeurs = jours.map((date) => [date, historique[date].valeur]);
  const versements = jours.map((date) => historique[date].verse);
  const legende = creer("p", "aide", "Trait plein : valeur. Pointillés : argent versé.");
  trouver("courbe-compte").replaceChildren(tracerCourbe(valeurs, versements), legende);
}

function creerTitre(titre, maximum) {
  const sens = titre.variation < 0 ? "baisse" : "hausse";
  const barre = creer("span", `barre ${sens}`);
  barre.style.width = `${(Math.abs(titre.variation) / maximum) * 49}%`;
  const balance = creer("span", "balance");
  balance.append(barre);

  const resume = creer("summary", "");
  resume.append(
    creer("span", "nom", titre.nom),
    balance,
    creer("span", "pourcentage", `${pourcent.format(titre.variation)} %`),
  );

  const ampleur = titre.ampleur.toLocaleString("fr-FR", { maximumFractionDigits: 1 });
  const detail = creer("div", "detail");
  detail.append(
    creer("p", "", `${nombre.format(titre.prix)} ${titre.devise} le ${titre.heure}, ${ampleur} fois son mouvement habituel.`),
    tracerCourbe(titre.courbe),
  );

  const bloc = creer("details", "");
  bloc.dataset.nom = titre.nom;
  bloc.append(resume, detail);
  return bloc;
}

function afficherTitres(titres) {
  const ouverts = new Set([...document.querySelectorAll("details[open]")].map((bloc) => bloc.dataset.nom));
  const classement = titres.toSorted((a, b) => b.variation - a.variation);
  const maximum = Math.max(...titres.map(({ variation }) => Math.abs(variation)), 1);

  const blocs = classement.map((titre) => creerTitre(titre, maximum));
  blocs.forEach((bloc) => { bloc.open = ouverts.has(bloc.dataset.nom); });
  trouver("liste").replaceChildren(...blocs);
}

function afficherFraicheur() {
  const minutes = Math.floor((Date.now() - new Date(tableau.mis_a_jour)) / 60_000);
  const enRetard = minutes > RETARD_MINUTES;
  trouver("fraicheur").textContent = enRetard
    ? `Aucune nouvelle depuis ${minutes} min : vérifie veilleur`
    : `Mis à jour ${minutes < 1 ? "à l'instant" : `il y a ${minutes} min`}`;
  trouver("fraicheur").classList.toggle("retard", enRetard);
  trouver("tasse").classList.toggle("chaude", !enRetard);
}

async function actualiser() {
  try {
    const reponse = await fetch(SOURCE, { cache: "no-store" });
    if (!reponse.ok) throw new Error(`Réponse ${reponse.status}`);
    const recu = await reponse.json();

    if (recu.mis_a_jour !== tableau?.mis_a_jour) {
      tableau = recu;
      afficherConseil(tableau);
      afficherCompte(tableau.compte);
      afficherHistorique(tableau.historique);
      afficherMonde();
      afficherTitres(tableau.titres);
    }
    afficherFraicheur();
  } catch (erreur) {
    console.error(erreur);
    trouver("fraicheur").textContent = "Données injoignables : vérifie le VPN";
    trouver("fraicheur").classList.add("retard");
    trouver("tasse").classList.remove("chaude");
  }
}

document.querySelectorAll("[data-jours]").forEach((bouton) => {
  bouton.addEventListener("click", () => {
    joursAffiches = Number(bouton.dataset.jours);
    document.querySelectorAll("[data-jours]").forEach((autre) => autre.setAttribute("aria-pressed", autre === bouton));
    if (tableau) afficherMonde();
  });
});

actualiser();
setInterval(actualiser, RELECTURE);