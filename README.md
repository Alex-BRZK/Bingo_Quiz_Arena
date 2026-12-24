# 🎯 Bingo Quiz Arena
 
**Un quiz en équipes sur une grille de 3×3 à 10×10 cases.** Gratuit pour jouer, sans inscription, sans publicité, code source visible et collaboratif.
 
👉 **Jouer maintenant : https://alex-brzk.github.io/Bingo_Quiz_Arena/**
 
> ⚖️ **Usage commercial soumis à licence payante.** Jouer, étudier, modifier et partager le projet à des fins **non commerciales** est libre. Toute utilisation commerciale demande un accord préalable : voir [COMMERCIAL.md](COMMERCIAL.md).
 
---
 
## 🎮 Le jeu en bref
 
Chaque case de la grille cache une question, rangée dans un thème et classée de une à trois étoiles. À tour de rôle, chaque équipe choisit une case et répond. Réponse juste : la case prend la couleur de l'équipe. À la fin, l'équipe qui a le plus de points gagne.
 
|||
|---|---|
| 👥 Joueurs | de 2 à 24 |
| 🛡️ Équipes | de 2 à 6 |
| 🎂 Âge | dès 10 ans |
| 🧮 Grille | de 3×3 à 10×10 cases |
| ⏱️ Chrono | 30 secondes par question |
 
### Les règles
 
- **Les points** : ★ facile = 10 points, ★★ moyenne = 20 points, ★★★ difficile = 30 points.
- **Le tour** : les équipes jouent chacune leur tour, que la réponse soit juste ou fausse.
- **La capture** : une réponse juste donne la case et ses points. Une réponse fausse laisse la case libre pour les autres équipes.
- **Les essais** : chaque case accepte un nombre limité d'essais (inconnu des joueurs). Ensuite, elle est bloquée 🔒.
- **Le bonus d'alignement** : en tout, 3 cases de la même couleur alignées (ligne, colonne ou diagonale) rapportent +10 points, 4 cases +20, 5 cases +30, et ainsi de suite. Le bonus s'ajoute au fur et à mesure que la ligne s'allonge, et une même case peut compter dans plusieurs alignements : les bonus s'additionnent.
- **Les questions** : une question déjà posée ne revient pas avant 7 jours. Si un thème n'a plus de question disponible à la difficulté d'une case, cette case est verrouillée 🔒.
- **La fin** : la partie s'arrête quand toutes les cases sont gagnées ou bloquées. En cas d'égalité, la victoire est partagée.
- **Pendant la partie** : ℹ️ affiche la légende (thèmes et étoiles), ↩️ annule le dernier coup, 🏠 quitte la partie (ces deux boutons demandent une confirmation) et 🔊 coupe le son. L'écran de fin propose aussi un récapitulatif détaillé par équipe.
Les règles détaillées sont aussi accessibles depuis la page d'accueil du jeu.
 
---
 
## 🔒 Vie privée
 
- **Aucun compte, aucun cookie, aucun traceur, aucune statistique.**
- Les réglages, la partie en cours et l'historique des questions posées sont enregistrés dans le `localStorage` de **ton navigateur**, sur **ton appareil** uniquement. Rien n'est envoyé à un serveur.
- Le bouton « Effacer toutes mes données » sur la page d'accueil supprime tout.
---
 
## 🛠️ Pour les développeurs
 
### Architecture
 
Le projet est volontairement simple : un site **100 % statique**, sans back-end, sans framework et sans dépendance externe.
 
- Un seul fichier `index.html` (HTML, CSS et JavaScript).
- Les sons sont synthétisés par le navigateur (API Web Audio) : aucun fichier audio.
- Les icônes sont des emojis Unicode : aucune image.
- Les questions sont lues dans `questions.json`, généré automatiquement depuis `questions.csv`.

### Structure du dépôt
 
```
.
├── index.html                      # Le jeu (HTML + CSS + JS)
├── questions.csv                   # Source des questions (à modifier)
├── questions.json                  # Généré automatiquement, ne pas modifier à la main
├── csv_to_json.py                  # Convertit le CSV en JSON
├── .github/
│   ├── PULL_REQUEST_TEMPLATE.md    # Modèle de pull request (accord de contribution)
│   └── workflows/
│       ├── csv-to-json.yml         # Régénère questions.json quand le CSV change
│       ├── check-pr.yml            # Vérifie les pull requests
│       └── deploy.yml              # Déploie le site sur GitHub Pages
├── LICENSE                         # PolyForm Noncommercial 1.0.0 (code)
├── LICENSE-CONTENT                 # CC BY-NC-SA 4.0 (questions)
├── COMMERCIAL.md                   # Licence commerciale : comment l'obtenir
├── CONTRIBUTING.md                 # Guide de contribution et accord de contribution
└── README.md
```
 
 
---
 
## 🤝 Contribuer
 
Tout le monde peut enrichir le jeu, sans écrire une ligne de code : il suffit d'ajouter des questions. Le guide complet et l'accord de contribution sont dans [CONTRIBUTING.md](CONTRIBUTING.md).
 
### Ajouter des questions
 
1. Fais un **fork** du dépôt (ou modifie le fichier directement sur GitHub avec le bouton ✏️).
2. Ajoute tes lignes à la fin de `questions.csv`.
3. Ouvre une **pull request** et coche la case d'accord de contribution. Une fois fusionnée, `questions.json` est régénéré automatiquement.

### Format de `questions.csv`
 
Fichier **UTF-8**, séparateur **virgule**, une ligne d'en-tête :
 
| Colonne | Description |
|---|---|
| `id_question` | Entier **unique** (reprends le dernier numéro + 1) |
| `categorie` | Nom du thème, par exemple `Géographie` |
| `difficulte` | `1` (facile), `2` (moyenne) ou `3` (difficile) |
| `question` | La question, terminée par `?` |
| `reponse` | La réponse, **courte** et sans ambiguïté |
 
Exemple (remplace `999999` par le prochain numéro libre, sinon le script s'arrête sur un doublon) :
 
```csv
id_question,categorie,difficulte,question,reponse
999999,Géographie,1,Quelle est la capitale de l’Espagne ?,Madrid
```
 
Si ta question ou ta réponse contient une virgule, entoure-la de guillemets doubles : `"Paris, France"`.
 
### Bonnes pratiques pour rédiger une question
 
- **Une seule bonne réponse**, vérifiable dans une source fiable.
- **Intemporelle** : évite « le président actuel de… » ou « le record du monde ». Précise une date si nécessaire (« de 1952 à 1974 »).
- **Courte et claire** : lisible à voix haute par un animateur.
- **Difficulté adaptée** : 1 = connue de presque tous, 2 = culture générale, 3 = pour les passionnés.
- **En français soigné**, avec accents et apostrophes typographiques (’) comme dans les questions existantes.
- **Pas de doublon** : le script ignore les questions identiques dans un même thème et une même difficulté, et le jeu ignore (avec un avertissement sur la page d'accueil) toute question déjà présente dans un autre thème.
- **Ne révèle pas une autre réponse** : l'énoncé ne doit pas donner la réponse d'une autre question du jeu (relis les questions du même thème avant d'ajouter la tienne).
- **Pas de copie** : n'importe pas de questions issues d'un autre jeu, d'un livre ou d'un site protégé. Écris les tiennes.

### Créer un nouveau thème
 
Écris simplement un nouveau nom dans la colonne `categorie` : le thème apparaît automatiquement dans le jeu avec l'icône 🔹.
Pour lui donner une icône, ajoute une entrée dans la constante `ICONS` de `index.html` : la clé est le nom du thème sans accents, en minuscules, avec des tirets (par exemple `"Art & Culture"` devient `"art-culture"`).
 
### Signaler un problème ou proposer une idée
 
Ouvre une **issue** sur GitHub : erreur dans une question, bug d'affichage, idée de fonctionnalité…
 
---
 
## 📜 Licence
 
Ce projet est **« source-available »** : le code est visible et réutilisable à des fins non commerciales, mais il **n'est pas open source** au sens de l'OSI (l'usage commercial n'est pas libre).
 
| Élément | Licence |
|---|---|
| **Code** (`index.html`, `csv_to_json.py`, `.github/`) | [PolyForm Noncommercial 1.0.0](LICENSE) |
| **Questions** (`questions.csv`, `questions.json`) | [CC BY-NC-SA 4.0](LICENSE-CONTENT) |
| **Usage commercial** (code ou questions) | Licence payante sur demande : [COMMERCIAL.md](COMMERCIAL.md) |
 
**En clair :**
 
- ✅ **Jouer** sur le site est libre et gratuit. Aucune licence à accepter.
- ✅ Pour un usage **non commercial** (personnel, familial, classe, école, association, recherche), tu peux **copier, étudier, modifier et partager** le code et les questions.
- 🧾 Quand tu partages le code, tu dois conserver la ligne `Required Notice` et le texte de la licence. Pour les questions, tu dois **citer les auteurs**, indiquer les modifications et partager sous **CC BY-NC-SA 4.0**.
- 💼 Tout **usage commercial** demande une licence : vendre ou héberger le jeu ou un dérivé (avec paiement, abonnement ou publicité), l'intégrer dans un produit ou service payant, ou réutiliser les questions dans un produit commercial. Écris-moi : [COMMERCIAL.md](COMMERCIAL.md).
- 🏷️ Le **nom « Bingo Quiz Arena »** et son identité visuelle ne sont pas couverts par ces licences : merci de choisir un autre nom pour tout fork publié.
En contribuant, tu acceptes l'[accord de contribution](CONTRIBUTING.md#accord-de-contribution).
 
Required Notice: Copyright (c) 2026 Alex-BRZK (https://github.com/Alex-BRZK/Bingo_Quiz_Arena)
 
© 2026 Alex-BRZK
 