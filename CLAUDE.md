# Instructions pour Claude

Lis README.md pour les fonctionnalités, leur ordre et les règles de statut.

## Avec qui tu travailles
Développeur junior, profil DevOps. Réponds en français simple. Explique tes choix en
quelques phrases, pour que je puisse les défendre en entretien.

## Façon de travailler
- Une seule fonctionnalité à la fois, dans l'ordre du README.
- Avant de coder : un plan court, puis attends mon accord.
- Après : montre le résultat, dis ce qui est testé et ce qui ne l'est pas, coche la case
  dans README.md, puis arrête-toi.
- Si ma demande complique trop le projet, dis-le et propose plus simple.
- Ne commite que si je le demande. Ne fais jamais de push.

## Code
- KISS : pas de couche, de classe, de dépendance ou de dossier sans besoin réel aujourd'hui.
- DRY : une règle existe à un seul endroit, sans abstraction pour deux lignes semblables.
- Fonctions courtes, noms clairs, types Python partout.
- Les règles (statuts, relances) sont séparées des routes et de la base de données.
- Chaque route et chaque règle a son test pytest, sans accès à Internet.
- Versions des dépendances fixées. Style vérifié avec Ruff.

## Sécurité
- Accessible seulement depuis 127.0.0.1 tant qu'il n'y a pas de mot de passe.
- Le conteneur ne tourne pas en root.
- Les données sont dans data/, hors du conteneur et ignorées par Git.
- Aucun secret, vrai CV, vraie entreprise ou adresse mail personnelle dans le dépôt.
  Exemples fictifs : Acme, Globex, Initech.
- Avant de télécharger un lien donné par l'utilisateur : refuser les adresses internes,
  même après une redirection, et limiter la taille et la durée.

## Commandes
Depuis la racine du projet :
- Installer les outils : `.venv/bin/pip install -r server/requirements-dev.txt`
- Lancer : `docker compose up --build -d`
- Tester : `.venv/bin/python -m pytest server`
- Vérifier le style : `.venv/bin/ruff check server` et `.venv/bin/ruff format --check server`
