# FactureFacile

> **À propos de cette version** : ce dépôt est une version publique du projet, pas le dépôt d'origine. D'anciens commits de l'original contenaient des clés d'API. Même si ces clés ne sont plus valides, j'ai préféré, par sécurité, passer le dépôt d'origine en privé et publier cette version mise à jour, réunie en un seul commit. L'historique complet, avec les contributions de chacun, est conservé dans le dépôt d'origine.

Application de bureau en Python qui lit des factures (image ou PDF), en extrait les informations clés, les enregistre dans une base de données et permet de suivre ses dépenses. Elle peut aussi traduire une facture du français vers l'anglais, l'espagnol ou l'allemand.

**Projet tuteuré de groupe**, réalisé à trois en 2024 dans le cadre du cours « Réalisation de programme » de la licence 2 d'informatique (IED, Université Paris 8).

## Fonctionnalités

- **Import et lecture** : chargement d'une facture en `jpg`, `jpeg`, `png` ou `pdf`, redressement automatique d'une image penchée, puis lecture du texte par OCR (Tesseract).
- **Sélection de zones** : l'utilisateur peut tracer des rectangles sur la facture pour lire séparément les zones de texte, ce qui améliore nettement le résultat sur les mises en page à plusieurs colonnes.
- **Détection des éléments clés** : date, montant, devise et catégorie de dépense sont proposés automatiquement, puis vérifiés ou corrigés par l'utilisateur.
- **Conversion en euros** : les montants en devise étrangère sont convertis automatiquement.
- **Enregistrement** : les données sont stockées dans une base MySQL et les fichiers sont classés par année, mois et type de dépense.
- **Traduction** : du français vers l'anglais, l'espagnol ou l'allemand.
- **Comptabilité et statistiques** : totaux par poste de dépense et par période, détail d'une facture, suppression, statistiques d'utilisation.

L'interface est organisée en cinq onglets : Affichage image, Vérification, Traduction, Comptabilité, Statistiques.

## Technologies

| Rôle | Outil |
|---|---|
| Langage | Python 3 |
| Interface graphique | Tkinter, tkcalendar, Pillow |
| OCR et traitement d'image | Tesseract (pytesseract), OpenCV |
| Lecture des PDF | PyMuPDF |
| Nettoyage du texte extrait | API OpenAI |
| Traduction | API DeepL |
| Conversion de devises | API de taux de change (RapidAPI) |
| Base de données | MySQL (hébergée sur Azure pendant le projet) |

## Organisation du dépôt

```
├── src/                  Code source de l'application
│   ├── UI.py             Interface utilisateur (point d'entrée)
│   ├── tesseract.py      Redressement et préparation des images
│   ├── pattern_matcher.py Détection de la date, du montant, de la devise, de la catégorie
│   ├── openai_deepl.py   Nettoyage du texte et traduction
│   ├── rapidAPI.py       Conversion de devises
│   ├── bdd_SQL.py        Accès à la base de données
│   └── config.py         Clés d'API et identifiants de la base
├── src_avec_tests/       Même code, avec les tests du pattern matcher et de la base
├── documentation/        Documentation utilisateur, documentation technique, rapport de réalisation
├── requirements.txt      Dépendances Python
└── install.sh            Script d'installation (Debian/Ubuntu)
```

Les textes de test du pattern matcher sont fictifs. Les factures utilisées pendant le projet ne sont pas publiées.

## Installation et lancement

Le script d'installation vise Debian/Ubuntu. Il installe Tesseract (avec le français), Tkinter et les dépendances Python listées dans `requirements.txt`.

```bash
chmod +x install.sh
```

```bash
./install.sh
```

```bash
cd src && python3 UI.py
```

Sur un autre système, il suffit d'installer Tesseract et Tkinter par ses propres moyens, puis les dépendances Python :

```bash
pip install -r requirements.txt
```

Pour lancer le test du pattern matcher sur les textes de test :

```bash
cd src_avec_tests && python3 tests_pattern_matcher.py
```

L'application dépend de services externes (OpenAI, DeepL, API de conversion, base MySQL). Les accès utilisés pendant le projet ne sont plus actifs : pour la faire tourner, il faut renseigner ses propres clés et sa propre base dans `src/config.py`.

## Un projet mené à distance, sur plusieurs fuseaux horaires

Le projet a été réalisé par une équipe de trois étudiants qui ne se connaissaient pas avant de commencer et qui ne se sont jamais retrouvés dans la même pièce : pendant le projet, des membres de l'équipe se trouvaient en Colombie et en Allemagne. Tout s'est donc fait à distance, avec plusieurs heures de décalage horaire.

Pour que cela fonctionne, nous nous sommes appuyés sur :

- une **visioconférence hebdomadaire** d'1h30 à 2h pour faire le point et répartir le travail ;
- un **chat de groupe** pour le suivi quotidien : avancées, bugs repérés, et annonce de qui reprend quelle partie du code ;
- un **tableau Trello** pour l'inventaire des tâches et leur attribution ;
- **Git et GitHub** pour le partage et l'historique du code ;
- une règle simple : chacun teste sa version avant de la mettre en ligne.

L'équipe a fonctionné sans chef de projet. Les tâches étaient réparties par module, avec du travail en binôme sur les parties les plus délicates (pattern matcher, OCR, fusion des deux moitiés de l'interface, tests).

## Équipe

- Avrile Floro
- Aude Hennino
- Maxime Bronny

## Documentation

Le dossier `documentation/` contient la documentation utilisateur, la documentation technique et le rapport de réalisation avec ses annexes. Le rapport détaille les choix de conception, les tests et les pistes d'amélioration.
