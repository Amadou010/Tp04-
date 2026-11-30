# Application de caisse — TP04
# Organisation du programme avec des fonctions.


# CONSTANTES

SEUIL_REMISE_1 = 20000
SEUIL_REMISE_2 = 50000

TAUX_REMISE_1 = 0.05
TAUX_REMISE_2 = 0.10

TAUX_FRAIS_MOBILE = 0.01

LARGEUR = 60


# PARTIE A — FONCTIONS DE CALCUL


def calculer_taux_remise(montant: int) -> float:
    """Renvoie le taux de remise applicable selon le montant."""
    if montant >= SEUIL_REMISE_2:
        return TAUX_REMISE_2
    elif montant >= SEUIL_REMISE_1:
        return TAUX_REMISE_1
    else:
        return 0.0


def calculer_remise(montant: int) -> int:
    """Calcule le montant de la remise en FCFA."""
    taux = calculer_taux_remise(montant)
    return int(montant * taux)


def calculer_frais(net: int, mode: str) -> int:
    """Calcule les frais supplémentaires selon le mode de paiement."""
    if mode == "M":
        return int(net * TAUX_FRAIS_MOBILE)
    else:
        return 0


def formater_montant(montant: int) -> str:
    """Formate un montant avec des espaces entre les milliers."""
    return f"{montant:,}".replace(",", " ") + " FCFA"


# PARTIE B — FONCTIONS DE SAISIE


def saisir_entier_positif(message: str) -> int:
    """Demande un entier strictement positif et recommence si nécessaire."""
    while True:
        try:
            valeur = int(input(message))

            if valeur > 0:
                return valeur

            print("Erreur : la valeur doit être strictement positive.")

        except ValueError:
            print("Erreur : veuillez saisir un nombre entier.")


def saisir_mode_paiement() -> str:
    """Demande un mode de paiement valide : E, M ou C."""
    while True:
        mode = input(
            "Mode de paiement (E=Espèces, M=Mobile, C=Crédit) : "
        ).strip().upper()

        if mode in ("E", "M", "C"):
            return mode

        print("Mode invalide. Choisissez E, M ou C.")


# PARTIE B — FONCTIONS D'AFFICHAGE


def afficher_ligne(
    article: str,
    quantite: int,
    prix_unitaire: int
) -> None:
    """Affiche une ligne d'article alignée sur le ticket."""
    montant = quantite * prix_unitaire

    print(
        f"{article:<20}"
        f"{quantite:>8}"
        f"{formater_montant(prix_unitaire):>16}"
        f"{formater_montant(montant):>16}"
    )


def afficher_recapitulatif(
    nombre_articles: int,
    montant_total: int,
    remise: int,
    frais: int,
    net_a_payer: int,
    mode: str
) -> None:
    """Affiche le récapitulatif final du ticket de caisse."""

    print()
    print("=" * LARGEUR)
    print("RÉCAPITULATIF DE LA VENTE")
    print("-" * LARGEUR)

    print(f"{'Nombre d’articles :':<35}{nombre_articles:>25}")

    print(
        f"{'Montant brut :':<35}"
        f"{formater_montant(montant_total):>25}"
    )

    print(
        f"{'Remise :':<35}"
        f"{formater_montant(remise):>25}"
    )

    print(
        f"{'Frais éventuels :':<35}"
        f"{formater_montant(frais):>25}"
    )

    print("-" * LARGEUR)

    print(
        f"{'NET À PAYER :':<35}"
        f"{formater_montant(net_a_payer):>25}"
    )

    if mode == "E":
        print("Mode de paiement : Espèces")

    elif mode == "M":
        print("Mode de paiement : Mobile")

    elif mode == "C":
        print("Mode de paiement : Crédit")
        print("Montant enregistré dans le compte client.")

    print("=" * LARGEUR)


# PARTIE C — PROGRAMME PRINCIPAL


def main() -> None:
    """Exécute le programme principal de gestion de caisse."""

    nombre_articles = 0
    montant_total = 0

    print("=" * LARGEUR)
    print("APPLICATION DE GESTION DE CAISSE")
    print("=" * LARGEUR)

    print()
    print("Saisissez les articles.")
    print("Appuyez sur Entrée sans saisir de nom pour terminer.")

    print()
    print(
        f"{'Article':<20}"
        f"{'Quantité':>8}"
        f"{'Prix unitaire':>16}"
        f"{'Montant':>16}"
    )

    print("-" * LARGEUR)

    while True:

        article = input("Nom de l'article : ").strip()

        if article == "":
            break

        prix_unitaire = saisir_entier_positif(
            "Prix unitaire : "
        )

        quantite = saisir_entier_positif(
            "Quantité : "
        )

        afficher_ligne(article, quantite, prix_unitaire)

        montant_article = prix_unitaire * quantite

        montant_total += montant_article
        nombre_articles += 1

    if nombre_articles == 0:
        print()
        print("Aucune vente enregistrée.")
        return

    remise = calculer_remise(montant_total)

    net_apres_remise = montant_total - remise

    print()
    mode = saisir_mode_paiement()

    frais = calculer_frais(net_apres_remise, mode)

    net_a_payer = net_apres_remise + frais

    afficher_recapitulatif(
        nombre_articles,
        montant_total,
        remise,
        frais,
        net_a_payer,
        mode
    )


# LANCEMENT DU PROGRAMME

if __name__ == "__main__":
    main()