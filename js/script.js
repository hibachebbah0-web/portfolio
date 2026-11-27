function verif() {
    nom=document.getElementById("nom").value;
    prenom=document.getElementById("prenom").value;
    email=document.getElementById("email").value;
    objet=document.getElementById("objet").selectedIndex;
    message=document.getElementById("message").value;
    if (nom=="") {
        alert("Veuillez saisir votre nom");
        return false;
    }
    if (prenom=="") {
        alert("Veuillez saisir votre prenom");
        return false;
    }
    if (email=="" || email.indexOf("@") == -1) {
        alert("Veuillez saisir votre email");
        return false;
    }
    if (objet=="0") {
        alert("Veuillez choisir un objet");
        return false;
    }
    if (message=="") {
        alert("Veuillez saisir votre message");
        return false;
    }
}
