# 🤝 Contribuer à Bingo Quiz Arena
 
Merci de vouloir enrichir le jeu ! Tu peux contribuer de plusieurs façons : ajouter des questions, corriger une erreur, améliorer le code ou signaler un problème.
 
## Avant de commencer
 
- Le code est sous licence [PolyForm Noncommercial 1.0.0](LICENSE), et les questions sous [CC BY-NC-SA 4.0](LICENSE-CONTENT).
- L'usage commercial du projet est soumis à une licence payante ([COMMERCIAL.md](COMMERCIAL.md)).
- Pour contribuer, tu dois accepter l'[accord de contribution](#accord-de-contribution) ci-dessous. Il permet au mainteneur de proposer ce projet sous licence commerciale, y compris avec ta contribution.
Si tu n'es pas d'accord avec ces conditions, merci de ne pas envoyer de contribution. Tu peux toujours ouvrir une *issue* pour signaler un problème ou proposer une idée.
 
## Ajouter des questions
 
1. Fais un **fork** du dépôt (ou modifie `questions.csv` directement sur GitHub avec le bouton ✏️).
2. Ajoute tes lignes à la fin de `questions.csv`.
3. Ouvre une **pull request** et coche la case d'accord de contribution.
Une fois la pull request fusionnée, `questions.json` est régénéré automatiquement. Ne modifie jamais `questions.json` à la main.
 
### Format de `questions.csv`
 
Fichier **UTF-8**, séparateur **virgule**, une ligne d'en-tête :
 
| Colonne | Description |
|---|---|
| `id_question` | Entier **unique** (reprends le dernier numéro + 1) |
| `categorie` | Nom du thème, par exemple `Géographie` |
| `difficulte` | `1` (facile), `2` (moyenne) ou `3` (difficile) |
| `question` | La question, terminée par `?` |
| `reponse` | La réponse, **courte** et sans ambiguïté |
 
Si une question ou une réponse contient une virgule, entoure-la de guillemets doubles : `"Paris, France"`.
 
### Bonnes pratiques
 
- **Une seule bonne réponse**, vérifiable dans une source fiable.
- **Intemporelle** : évite « le président actuel de… » ou « le record du monde ». Précise une date si nécessaire.
- **Courte et claire** : lisible à voix haute par un animateur.
- **Difficulté adaptée** : 1 = connue de presque tous, 2 = culture générale, 3 = pour les passionnés.
- **En français soigné**, avec accents et apostrophes typographiques (’).
- **Pas de doublon** : le script ignore les questions identiques dans un même thème et une même difficulté, et le jeu ignore toute question déjà présente dans un autre thème.
- **Ne révèle pas une autre réponse** : l'énoncé ne doit pas donner la réponse d'une autre question du jeu.
- **Pas de copie** : n'importe pas de questions issues d'un autre jeu, d'un livre ou d'un site protégé. Écris les tiennes.

## Contribuer au code
 
- Le projet reste un site **100 % statique**, sans framework ni dépendance externe. Merci de ne pas en ajouter sans en discuter d'abord dans une *issue*.
- Garde le code lisible : noms explicites, pas de duplication, commentaires en français aux endroits utiles.
- Respecte l'accessibilité (navigation au clavier, contrastes, libellés) et l'approche mobile-first.
- Teste ton changement en local (`python3 -m http.server 8000`) sur un petit et un grand écran.
- Ne collecte aucune donnée sur les joueurs : pas de cookie, de traceur ni de statistique.
- N'importe aucun code, aucune image, aucun son ni aucune police dont la licence est incompatible avec les licences du projet.

## Accord de contribution
 
*Cet accord est un modèle simple. Il est rédigé de bonne foi et peut être validé ou adapté avec un professionnel du droit.*
 
En envoyant une contribution (code, questions, textes, etc.) à ce projet, tu déclares et acceptes ce qui suit.
 
1. **Tu es l'auteur.** Ta contribution est ton œuvre, ou tu as le droit de la partager. Elle ne reprend ni questions, ni code, ni contenu protégé provenant de tiers sans autorisation.
2. **Tu gardes tes droits.** Tu restes titulaire du droit d'auteur sur ta contribution. Ton nom reste associé à ta contribution dans l'historique Git du dépôt.
3. **Tu accordes une licence large au mainteneur.** Tu accordes à Alex-BRZK (le « mainteneur ») une licence **non exclusive, mondiale, gratuite, perpétuelle et irrévocable**, avec **droit de sous-licencier**, pour reproduire, adapter, modifier, représenter, distribuer et exploiter ta contribution, **y compris à des fins commerciales** et **sous d'autres licences** (par exemple des licences commerciales payantes).
4. **Licence publique.** Pour le public, ta contribution est diffusée avec le reste du projet : [PolyForm Noncommercial 1.0.0](LICENSE) pour le code, [CC BY-NC-SA 4.0](LICENSE-CONTENT) pour les questions.
5. **Pas de rémunération.** Ta contribution est bénévole. Tu ne reçois aucune rémunération pour son exploitation, y compris commerciale.
6. **Données personnelles.** Ton nom ou pseudo et ton adresse e-mail de commit apparaissent publiquement dans l'historique Git. N'utilise pas d'adresse que tu ne souhaites pas rendre publique (GitHub propose une adresse e-mail anonyme).
7. **Droit applicable.** Cet accord est soumis au droit français.

## Signaler un problème ou proposer une idée
 
Ouvre une **issue** sur GitHub : erreur dans une question, bug d'affichage, idée de fonctionnalité…
 