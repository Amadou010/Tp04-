Question 1:J'ai utilisé la boucle while parce que le nombre d'articles n'est pas connu à l'avance et que la saisie doit continuer jusqu'à ce que l'utilisateur entre un nom vide.
Question 2 :Si l'utilisateur valide un nom vide dès le premier article, la boucle s'arrête immédiatement grâce à l'instruction break.

Sans correction, le programme pourrait afficher un récapitulatif d'une vente inexistante.
Pour éviter cela, j'ai utilisé une condition :
if nombre_articles == 0:
    print("Aucune vente enregistrée.")
    net_a_payer = 0

Question 3:
J'ai testé la fonction calculer_remise dans l'interpréteur
interactif Python avec trois montants :

- calculer_remise(15000) retourne 0 FCFA.
- calculer_remise(30000) retourne 1500 FCFA.
- calculer_remise(60000) retourne 6000 FCFA.

Les résultats sont corrects car ils respectent les seuils
de remise définis dans le programme :

- Moins de 20 000 FCFA : aucune remise.
- À partir de 20 000 FCFA : remise de 5 %.
- À partir de 50 000 FCFA : remise de 10 %.

Cet essai aurait été difficile avec le programme précédent,
car les instructions de saisie et d'affichage étaient exécutées
directement lors de l'importation du fichier.

Dans cette nouvelle version, les instructions principales
sont regroupées dans la fonction main().

La condition :

if __name__ == "__main__":
    main()

permet de lancer le programme uniquement lorsqu'il est exécuté
directement. Lorsqu'on importe le fichier, les fonctions sont
disponibles sans démarrer automatiquement l'application.