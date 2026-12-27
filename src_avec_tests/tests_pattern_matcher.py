from pattern_matcher import *

# dictionnaire contenant les informations correctes pour chaque facture
factures_reelles = {
    "facture1_nettoye.txt": {"date": "29-01-2019", "montant": 174.0, "devise": "EUR",
                             "categorie": "Autre"},
    "facture2_nettoye.txt": {"date": "12-01-2020", "montant": 2012.5, "devise": "EUR",
                             "categorie": "Service"},
    "facture3_nettoye.txt": {"date": "12-07-2023", "montant": 361.88, "devise": "CAD", "categorie":
        "Livres"},
    "facture4_nettoye.txt": {"date": None, "montant": 6720.0, "devise": "EUR", "categorie":
        "Service"},
    "facture9_nettoye.txt": {"date": "06-01-2025", "montant": 492.0, "devise": "EUR",
                              "categorie": "Autre"},
    "facture10_nettoye.txt": {"date": "26-12-2021", "montant": 1040.0, "devise": "EUR",
                              "categorie": "Service"},
}


def compare_resultats(fichier_nettoye, releve, correct):
    """
    compare les valeurs extraites avec les valeurs réelles et affiche les résultats.
    :param fichier_nettoye: le nom du fichier de la facture (texte nettoyé)
    :param releve: dictionnaire contenant les valeurs extraites.
    :param real: dictionnaire contenant les valeurs réelles.
    """
    extracted_str = (f"Fichier: {fichier_nettoye}, Date extraite: {releve['date']},  Montant extrait:"
                     f" {releve['montant']}, Devise extraite: {releve['devise']},  "
                     f"Catégorie extraite: {releve['categorie']}, Mot correspondant:"
                     f" {releve['match_mot']}")

    # affichage des valeurs extraites
    print(extracted_str)

    # affichage des informations incorrectes
    print("Informations incorrectes:")
    if releve['date'] != correct['date']:
        print(f"Date extraite: {releve['date']}, date correcte: {correct['date']}")
    if releve['montant'] != correct['montant']:
        print(f"Montant extrait: {releve['montant']}, montant correct: {correct['montant']}")
    if releve['devise'] != correct['devise']:
        print(f"Devise extraite: {releve['devise']}, devise correcte: {correct['devise']}")
    if releve['categorie'] != correct['categorie'] and releve['categorie'] != "Autre":
        print(f"Catégorie extraite: {releve['categorie']}, catégorie correcte: {correct['categorie']}")
    print("\n")


def lance_tests(directory):
    """
    lance les tests sur les fichiers de factures dans le répertoire donné.
    :param directory: le chemin du répertoire contenant les fichiers extraits de factures.
    """

    # parcourt tous les fichiers dans le répertoire spécifié
    for filename in os.listdir(directory):
        # vérifie si le fichier se termine par "_nettoye.txt"
        if filename.endswith("_nettoye.txt"):
            # construit le chemin complet du fichier
            filepath = os.path.join(directory, filename)
            # ouvre et lit le contenu du fichier
            with open(filepath, 'r', encoding='utf-8') as file:
                content = file.read()

                # extrait les informations du contenu du fichier et les place dans le dico relevé
                releve = {
                    "date": extract_date(content),
                    "montant": extract_amount(content),
                    "devise": extract_currency(content),
                    "categorie": get_categorie(content)[0],
                    "match_mot": get_categorie(content)[1]
                }

                # récupère les informations associés à la clé (nom du fichier) sinon renvoie 
                # liste vide
                correct = factures_reelles.get(filename, {})
                if correct: # si correct n'est pas une liste vide 
                    # compare et affiche les résultats
                    compare_resultats(filename, releve, correct)


if __name__ == '__main__':
    # obtient le chemin du répertoire courant
    repertoire_courant = os.getcwd()
    # construit le chemin du répertoire de test
    repertoire_test = os.path.join(repertoire_courant, 'tests_pattern_matcher')
    # lance les tests
    lance_tests(repertoire_test)
