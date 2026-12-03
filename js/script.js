function afficherErreur(champ, texte) {
    document.getElementById("erreur-" + champ).textContent = texte;
}

function verif() {
    let nom = document.getElementById("nom").value.trim();
    let prenom = document.getElementById("prenom").value.trim();
    let email = document.getElementById("email").value.trim();
    let objet = document.getElementById("objet").value;
    let message = document.getElementById("message").value.trim();

    afficherErreur("nom", "");
    afficherErreur("prenom", "");
    afficherErreur("email", "");
    afficherErreur("objet", "");
    afficherErreur("message", "");
    document.getElementById("confirmation").textContent = "";

    let valide = true;
    let positionArobase = email.indexOf("@");
    let positionPoint = email.lastIndexOf(".");

    if (nom == "") {
        afficherErreur("nom", "Veuillez saisir votre nom.");
        valide = false;
    }

    if (prenom == "") {
        afficherErreur("prenom", "Veuillez saisir votre prénom.");
        valide = false;
    }

    if (email == "" ||
        positionArobase < 1 ||
        positionArobase != email.lastIndexOf("@") ||
        positionPoint < positionArobase + 2 ||
        positionPoint == email.length - 1) {
        afficherErreur("email", "Veuillez saisir un email valide (exemple : nom@gmail.com).");
        valide = false;
    }

    if (objet== "") {
        afficherErreur("objet", "Veuillez choisir un objet.");
        valide = false;
    }

    if (message.length < 20) {
        afficherErreur("message", "Le message doit contenir au moins 20 caractères.");
        valide = false;
    }

    if (valide) {
        document.getElementById("confirmation").textContent = "Merci ! Votre message a bien été envoyé.";
        document.getElementById("form-contact").reset();
    }

    return false;
}
