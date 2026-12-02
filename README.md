# Live Score v2 : classement en direct de la Coupe des Filieres (PHP)

Suite de l'evaluation de l'ECUE 1 (page HTML/CSS/JavaScript). La version 2 ajoute un **serveur PHP** :
les matchs sont stockes dans `data/matchs.json`, le classement est calcule par `src/Classement.php`
et servi en JSON par `public/api/classement.php`. La page `public/index.html` l'affiche et se met a jour toute seule.

## Contenu
- `public/` : ce que le navigateur voit (page, style, `app.js`, `admin.php`, `health.php`, dossier `api/`).
- `src/` : le code PHP metier (`Classement.php`, `Stockage.php`, `config.php`). `data/` : les matchs.
- `tests/` : `run.php` (tests), `lint.php` (syntaxe), `smoke.php` (test d'une application en marche).
- `Dockerfile`, `compose.yaml`, `.dockerignore` : conteneurisation.
- `site-statique/` : la version 1 (sans PHP), utilisee au TP3A1 avec nginx.
- `tp1/`, `tp2b/`, `mission/`, Les solutions sont réservées à l'enseignant. `registry/` : plan B hors-ligne.
- `outils/` : outils Python qui fonctionnent sous PowerShell comme sous Ubuntu.

## Variables d'environnement
`ADMIN_TOKEN` (obligatoire pour ajouter un match), `APP_TITRE`, `DATA_DIR`, `APP_VERSION`.

## Commandes (PowerShell)
    docker compose up -d --build        # puis http://localhost:8000
    python outils/ci.py                 # lint + tests (dans un conteneur PHP si PHP n'est pas installe)
