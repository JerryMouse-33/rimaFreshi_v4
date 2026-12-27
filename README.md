# rimaFreshi v4 (nouveau logo)

## Lancer
- **Ordinateur** : décompresser le ZIP, puis double-cliquer sur `index.html`. Garder tout le dossier.
- **Android** : s'envoyer `rimaFreshi_telephone.html` et l'ouvrir avec Chrome. Photos comprises, sans internet.
- **Installer comme une application** : possible seulement si le dossier est mis en ligne en https. Ouvrir l'adresse dans Chrome, puis menu, « Ajouter à l'écran d'accueil ».

## Montrer les nouveautés (3 minutes)
1. Commencer, « Je cultive », « Scanner ma plante ».
2. Choisir une photo, puis « Analyser avec rimaFreshi ». La plante du logo s'anime pendant 8 à 12 secondes.
3. Lire le résultat d'exemple, puis « Vérifier avec trois questions ».
4. « Mon sol » : entrer des mesures, ou « Remplir avec un exemple », puis « Analyser l'état du sol ».
5. « Mode capteurs » : les quatre capteurs sont non connectés.

Avant le jury : Profil, « Effacer mes essais ». Les exemples de diagnostic recommencent alors une nouvelle série.

## Ce qui est simulé
- **Diagnostic par photo** : aucune IA ne regarde la photo. Pour le maïs, l'application montre à tour de rôle ses trois fiches. Pour une autre culture, elle répond « Problème non identifié ».
- **Attente de 8 à 12 secondes** : volontaire.
- **Niveau de confiance** : fictif, et signalé à l'écran.
- **Sol** : les valeurs saisies sont vraiment comparées à des règles fixes, écrites dans la fonction `lireSol`.

## Modifier l'application
1. Changer `index.html` ou `textes_kirundi.js`.
2. Lancer `python3 outils/construire.py` : la version téléphone et le ZIP sont refaits.

**Validation d'un agronome** : dans `index.html`, chercher `const VALIDATION`. Écrire le rôle et la date seulement après une vraie relecture.

**Kirundi** : remplir `t` dans `textes_kirundi.js`. Mettre `ok:true` seulement après vérification par un locuteur. Les textes de la v4 sont à la fin du fichier.

## Limites
- Trois problèmes, maïs seulement. Aucun conseil n'est validé par un agronome.
- Pas de serveur : les espaces communiquent sur le même appareil.
- Dossiers « exemple », collines A, B, C et chiffres de la coopérative fictifs.
