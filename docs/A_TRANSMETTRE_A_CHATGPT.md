# Rapport rimaFreshi v4, 27 décembre 2026

## Ajouté
- **Diagnostic par photo simulé** : une seule photo, aperçu, bouton « Analyser avec rimaFreshi », attente de 8 à 12 secondes, puis résultat d'exemple.
- **Plante animée** : c'est le nouveau logo (`logo.jpg`). Seule la couleur des feuilles change, dans l'ordre 1, 2, 3, en boucle de 4,2 secondes.
- **Mon sol** : dans le menu et sur l'accueil. Mode manuel, mode capteurs (« Capteur non connecté »), résultat avec explications, recommandations, précautions et sources.
- **outils/construire.py** : refait la version téléphone et le ZIP.

## Décisions prises
- **Nouveau logo** : la loupe avec la plante à trois feuilles, reprise de la photo de l'équipe sur fond noir. Il sert dans l'en-tête, l'accueil, l'animation et les icônes.
- **Résultat photo** : les trois fiches du maïs passent à tour de rôle, sans lien avec la photo. C'est écrit sur l'écran. Pour une autre culture : « Problème non identifié ».
- **Confiance simulée** : « moyen » sur une barre, sans pourcentage, avec la mention « Valeur fictive ».
- **Agronome et coopérative** : un exemple simulé y arrive comme « Problème non identifié », pour ne pas fausser les dossiers.
- **Sol** : règles fixes appliquées aux valeurs saisies. Pour N, P, K et la matière organique, on demande le niveau écrit par le laboratoire, car un chiffre seul dépend de la méthode.
- **Kirundi** : 174 textes ajoutés au dictionnaire, à traduire. Aucun kirundi inventé, comme en v3 : ces écrans s'affichent donc en français.

## Corrigé
- Les raccourcis de l'accueil (« Des trous », « Des traits clairs », « Du jaune au milieu ») ouvraient l'écran photo au lieu des questions. Ce défaut existait déjà en v3.

## Tests effectués (v4 d'origine, avant le nouveau logo)
Chrome 150 sur Mac, sans fenêtre, en tailles 390 x 844, 360 x 640 et 1280 x 860. Version téléphone et version ordinateur. Dernier passage : 83 contrôles, 0 échec.

| Test demandé | Résultat |
|---|---|
| 1. Choisir une photo et lancer un diagnostic | Réussi |
| 2. Écran de traitement immédiat | Réussi |
| 3. Trois feuilles en boucle, toujours visibles | Réussi : ordre 1, 2, 3, 1, 2, 3 relevé toutes les 50 ms |
| 4. Résultat seulement après le délai | Réussi : 10,7 et 11,4 s pour la photo, 11,3 et 11,8 s pour le sol |
| 5. Une seule photo acceptée | Réussi : deux photos refusées, une nouvelle photo remplace l'ancienne |
| 6. Saisir le sol et lancer l'analyse | Réussi : valeurs vides ou impossibles refusées |
| 7. Mode sans capteur | Réussi : quatre capteurs non connectés, aucune analyse lancée |
| 8. Retour et nouvelle analyse | Réussi : retour, annuler, modifier, nouvelle analyse |
| Fonctions de la v3 | Réussi : trois parcours guidés, feuille saine, toutes les pages, avis de l'agronome |

## Non testé
- Un vrai téléphone Android et son appareil photo.
- La lecture à voix haute des nouveaux écrans.
- L'installation comme application après mise en ligne.

## Prochaines étapes
1. Faire relire par un agronome les règles du sol : docs/SOURCES_SOL.md.
2. Faire traduire et vérifier textes_kirundi.js par un locuteur.
3. Tester sur Android avec 3 personnes.

## Règle à respecter
Ne pas dire que l'application utilise l'IA, ni que les conseils sont validés.

À transmettre à ChatGPT
