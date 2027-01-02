/* Consentement à la mesure d'audience (ADR-051). Aucune dépendance.
   Balisage attendu : le bandeau du partiel _partials/mesure-audience.html et le bouton [data-consentement-ouvrir]
   du pied de page, tous deux cachés au départ.
   Le script d'Umami n'est chargé qu'après un « oui », enregistré dans le stockage local pour six mois. */
(function () {
  "use strict";
  var CLE = "jerlash.mesure-audience";
  var MOIS = 6;
  var bandeau = document.getElementById("consentement");
  var ouvrir = document.querySelector("[data-consentement-ouvrir]");
  if (!bandeau) return;

  var stockage;
  try {
    stockage = window.localStorage;
    stockage.getItem(CLE);
  } catch (e) { return; } // Choix impossible à enregistrer : ni bandeau ni mesure.
  if (!stockage) return;

  // Refus déjà exprimé par un réglage du navigateur : on ne pose pas la question.
  var dnt = navigator.doNotTrack || window.doNotTrack || navigator.msDoNotTrack;
  if (String(dnt) === "1" || dnt === "yes" || stockage.getItem("umami.disabled")) return;

  // Valeur enregistrée : « oui 2027-01-02T10:00:00.000Z ». Toute autre valeur, ou un choix trop ancien, vaut absence de choix.
  function lire() {
    var parties = (stockage.getItem(CLE) || "").split(" ");
    var date = new Date(parties[1]);
    if ((parties[0] !== "oui" && parties[0] !== "non") || isNaN(date)) return null;
    var limite = new Date();
    limite.setMonth(limite.getMonth() - MOIS);
    return date > limite && date <= new Date() ? parties[0] : null;
  }

  // D'une adresse, seuls partent le chemin et les paramètres de campagne (utm_*) ; de la page d'origine, aucun paramètre.
  function propre(adresse, utm) {
    if (!adresse) return "";
    try {
      var u = new URL(adresse, location.origin);
      var q = utm ? u.search.slice(1).split("&").filter(function (x) { return /^utm_(source|medium|campaign|content|term)=/.test(x); }).join("&") : "";
      return (u.origin === location.origin ? "" : u.origin) + u.pathname + (q ? "?" + q : "");
    } catch (e) { return ""; }
  }

  // Appelée par le script d'Umami avant chaque envoi : un retrait vaut aussitôt, y compris dans les autres onglets.
  window.mesureFiltree = function (type, donnees) {
    if (lire() !== "oui") return null;
    var url = propre(donnees.url, true);
    return Object.assign({}, donnees, { url: url, referrer: propre(donnees.referrer, false) });
  };

  var charge = false;
  function charger() {
    if (charge) return;
    charge = true;
    var script = document.createElement("script");
    ["website-id", "host-url", "domains", "do-not-track"].forEach(function (nom) {
      script.setAttribute("data-" + nom, bandeau.getAttribute("data-" + nom));
    });
    script.setAttribute("data-exclude-hash", "true");
    script.setAttribute("data-before-send", "mesureFiltree");
    script.src = bandeau.getAttribute("data-script");
    document.body.appendChild(script);
  }

  function appliquer() {
    var choix = lire();
    bandeau.hidden = choix !== null;
    if (choix === "oui") charger();
    // Accord retiré alors que le script tourne : recharger la page est le seul moyen sûr de l'arrêter.
    else if (charge) window.location.reload();
  }

  Array.prototype.forEach.call(bandeau.querySelectorAll("button[data-consentement]"), function (bouton) {
    bouton.addEventListener("click", function () {
      var choix = bouton.getAttribute("data-consentement");
      try {
        stockage.setItem(CLE, choix + " " + new Date().toISOString());
      } catch (e) { // Stockage plein : rien n'est mesuré.
        bandeau.hidden = true;
        return;
      }
      appliquer();
      if (ouvrir) ouvrir.focus({ preventScroll: true });
    });
  });

  if (ouvrir) {
    ouvrir.hidden = false;
    ouvrir.addEventListener("click", function () {
      bandeau.hidden = false;
      bandeau.focus();
    });
  }

  // Page restaurée par « Précédent » : le choix a pu changer entre-temps.
  window.addEventListener("pageshow", function (e) { if (e.persisted) appliquer(); });
  appliquer();
})();
