# Rolimon's RAP Tracker — item 19027209

Mini-site qui affiche l'évolution quotidienne du RAP d'un objet Rolimon's. Le navigateur lit `data/history.json`; GitHub Actions interroge l'API côté serveur et conserve les points dans Git.

## Installation gratuite avec GitHub Pages

1. Crée un dépôt GitHub **public** nommé `rap-tracker`.
2. Décompresse ce dossier et envoie tous les fichiers à la racine du dépôt (y compris `.github/workflows/daily-rap.yml`).
3. Dans **Settings → Pages**, choisis **Deploy from a branch**, branche `main`, dossier `/ (root)`, puis Save.
4. Dans **Settings → Actions → General → Workflow permissions**, autorise **Read and write permissions**.
5. Va dans **Actions → Daily RAP collection → Run workflow** pour lancer le premier relevé manuel. Le workflow planifié fera ensuite les relevés chaque jour.
6. Le site sera publié à `https://TON-PSEUDO.github.io/rap-tracker/` (remplace TON-PSEUDO par ton identifiant GitHub).

## Horaire

GitHub Actions utilise UTC et peut décaler un lancement planifié. Le workflow lance le script à 18 h et 19 h UTC ; le script ne collecte que lorsque l'heure locale `Europe/Paris` est 20 h. Cela suit automatiquement le passage heure d'été / heure d'hiver. La planification GitHub n'est pas une garantie à la minute : GitHub peut démarrer un cron avec du retard.

## Données et limites

- API consultée : `https://api.rolimons.com/items/v2/itemdetails` ; le RAP est le troisième élément du tableau de l'objet (`items["19027209"][2]`).
- L'API est non officielle et peut changer, limiter ou bloquer les requêtes. En cas d'échec, le workflow échoue et n'ajoute pas de valeur inventée.
- L'historique commence au premier lancement ; aucun point passé n'est fabriqué.
- Le workflow conserve au maximum un point par jour. Une relance manuelle remplace le point de la journée.

## Installation sur iPhone

Une fois le site publié en HTTPS sur GitHub Pages :
1. Ouvre l'adresse du site dans Safari sur l'iPhone.
2. Appuie sur **Partager** (carré avec flèche vers le haut).
3. Choisis **Sur l'écran d'accueil**.
4. Active **Ouvrir comme app web** si l'option apparaît, puis appuie sur **Ajouter**.

Une icône RAP Tracker sera ajoutée à l'écran d'accueil. Le site s'ouvrira dans une fenêtre dédiée. Les données RAP nécessitent une connexion Internet pour être actualisées.
