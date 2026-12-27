# Planificateur de voyages à l'étranger

[English](README.md) | [繁體中文](README.zh-TW.md) | [Español](README.es.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | **Français**

Une compétence de planification de voyages pour [Meta Muse](https://muse.ai). Dites « aide-moi à préparer un voyage à l'étranger » et elle vous mène d'une idée vague à un itinéraire vérifié en dix étapes, une décision à la fois. Elle compare, vérifie et garde la trace de tout. Vous décidez, et vous appuyez vous-même sur chaque bouton de réservation.

| | |
|---|---|
| Conçue pour | Compétences personnalisées de Meta Muse |
| Format | `SKILL.md` + `skill.yaml`, 12 fichiers |
| Langue des instructions | Chinois traditionnel |
| Prérequis | Python 3 pour deux petits scripts, bibliothèque standard uniquement |
| Licence | [MIT](LICENSE) |

## Ce qu'elle fait

- **Elle planifie dans le bon ordre.** D'abord le but, les personnes et les dates, puis les vols et le quartier où loger, enfin les détails. Vous évitez ainsi d'acheter un billet avant de découvrir que ce n'est la saison de rien.
- **Elle pose une seule question à la fois.** Des boutons proposent des choix, avec une recommandation justifiée. Si vous dites « décide pour moi », elle avance en partant d'une hypothèse, puis vous demande de la confirmer avant toute réservation.
- **Elle vérifie avant de noter.** Pour les adresses vues sur les réseaux sociaux, elle contrôle les fermetures définitives, les confusions de ville, les jours de fermeture et les limites d'âge. Ce qu'elle ne peut pas confirmer est signalé comme non vérifié.
- **Elle ébauche d'abord tout le voyage.** Vous avez une vue d'ensemble de toutes les journées, puis vous affinez.
- **Elle suit les conséquences d'un changement.** Deux personnes de plus, une voiture plus grande, une autre date ? Elle regarde ce qui est touché : chambres, stationnement, billets.
- **Elle tient un dossier de voyage.** Décisions, prix, délais d'annulation et points en suspens restent dans un fichier privé, pour reprendre plusieurs jours après.

Elle convient aux séjours en ville, aux road trips, aux voyages en solo, avec des enfants, avec des parents âgés, entre amis, aux déplacements professionnels avec des jours libres, aux courts séjours et aux départs de dernière minute. Elle ne part jamais du principe que vous aurez une voiture.

## Exemple

Résumé et traduit d'un test réel dans Muse :

> **Vous :** Je voudrais emmener mes parents à l'étranger environ cinq jours en avril prochain. Ma mère a mal aux genoux. Nous n'avons pas choisi la destination.
>
> **Muse :** Étape 1 sur 10. Quel est le but principal du voyage ? Je suggère *fleurs et ville facile à parcourir*. Choix : fleurs et ville facile à parcourir / sources chaudes / gastronomie et shopping / je ne sais pas, compare pour moi.
>
> **Vous :** Fleurs et ville facile à parcourir. Elle peut marcher une vingtaine de minutes. Décide du reste.
>
> **Muse :** J'ai comparé Sendai, Séoul et Osaka. Je suggère Sendai, du 10 au 14 avril. Les prévisions de floraison de l'an prochain ne sont pas encore publiées, je me fonde donc sur les années passées. Les prix des vols et des hôtels ne sont pas encore vérifiés.
>
> *(plusieurs étapes plus tard)*
>
> **Muse :** À vous de prendre la suite. La réservation est ouverte à la page des informations client. Rien n'est rempli et aucune commande n'a été passée. Voici le total, le délai d'annulation et ce qui n'est pas inclus.

## Les dix étapes

| Étape | Ce qui se décide | Terminée quand |
|---|---|---|
| 1. Cadre | Pourquoi, avec qui, combien de jours, budget, contraintes | Vous avez vu le résumé |
| 2. Destination et dates | Où et quand | Dates choisies, agenda libre, règles d'entrée et de sortie vérifiées |
| 3. Vols | Trajet, prix de référence, acheter maintenant ou suivre le prix | Comparatif prêt, règles de transit vérifiées, suivi en place si vous le souhaitez |
| 4. Trame | Secteur, transport et point de chute de chaque jour | Toutes les journées sont ébauchées et ont fait l'objet d'un autocontrôle |
| 5. Document et carte partagés | Une seule version pour tous | Vous pouvez ouvrir les deux |
| 6. Hébergement | Où dormir chaque nuit | Un premier choix et deux solutions de repli, avec le prix total |
| 7. Transport sur place | Voiture, transports en commun ou chauffeur | Coûts, documents et accès vérifiés |
| 8. Visites, repas, achats | Quoi manger, voir et acheter | Tout est vérifié et réparti par jour, avec une solution de repli en cas de mauvais temps |
| 9. Réservations | Quoi réserver maintenant | La main vous est rendue avant toute saisie de données personnelles ou tout paiement |
| 10. Contrôle final | Ce qui manque encore | Plus aucun point rouge, rappels programmés |

Il n'est pas nécessaire de commencer à l'étape 1. Si vos vols sont réservés, si vous partez dans trois semaines ou si vous voulez seulement vérifier un restaurant, elle part de là.

## Installation

### Meta Muse (testé)

1. Téléchargez [`dist/overseas-trip-planner.zip`](dist/overseas-trip-planner.zip).
2. Dans Muse, ouvrez une **Nouvelle discussion parallèle**, choisissez **Joindre un fichier** et ajoutez le zip.
3. Envoyez ce message :

   ```text
   Installe ce paquet comme compétence personnalisée dans ~/workspace/custom-skills/overseas_trip_planner/ et garde tous les sous-dossiers. Affiche ensuite la liste des fichiers et exécute scripts/trip_dates.py --start 2027-07-28 --end 2027-08-08.
   ```

4. L'installation a réussi si vous voyez 12 fichiers et si le résultat commence par `共 12 天 11 夜` (12 jours, 11 nuits).
5. Ouvrez une autre discussion et commencez à planifier.

### Autres agents (non testés)

À la racine du dépôt, exécutez les commandes correspondant à votre agent.

Le déroulé mentionne des fonctions de Muse, comme les discussions parallèles et les tâches planifiées. La compétence indique quoi faire si l'une d'elles manque, mais seul Muse a été testé.

#### [Codex](https://learn.chatgpt.com/docs/build-skills) et [Gemini CLI](https://geminicli.com/docs/cli/skills/)

Les deux outils utilisent le même dossier de compétences. Une seule installation suffit pour les deux.

```bash
mkdir -p ~/.agents/skills
cp -R overseas-trip-planner ~/.agents/skills/
```

Vérifiez que `overseas-trip-planner` figure dans la liste avec `/skills` dans Codex ou `/skills list` dans Gemini CLI.

#### Claude Code

```bash
mkdir -p ~/.claude/skills
cp -R overseas-trip-planner ~/.claude/skills/
```

### Mettre à jour ou supprimer

Pour mettre à jour, joignez le nouveau zip et demandez à Muse de remplacer la version installée. Pour supprimer, demandez-lui d'effacer la compétence `overseas_trip_planner`. Vos dossiers de voyage sont conservés à part, dans `~/workspace/trips/`.

## Utilisation

Les instructions sont en chinois. Dans une autre langue, mieux vaut donc nommer la compétence une fois : *« Utilise la compétence overseas trip planner et réponds en français. »* Ensuite, parlez normalement.

| Moment | Ce que vous pouvez dire |
|---|---|
| Au début | « Je veux partir au chaud en février avec deux enfants. Compare trois endroits. » |
| Vols | « Suis ce trajet et préviens-moi si le prix baisse. N'achète rien. » |
| Trame | « Ébauche d'abord toutes les journées, on verra les détails après. » |
| Hôtels | « Montre-moi trois options avec une vidéo. La deuxième est trop rustique, je veux du service. » |
| Restaurants | Collez un lien : « Quel jour conviendrait ? » |
| Changements | « Ma sœur et son mari viennent aussi. Que faut-il modifier ? » |
| Compagnons | « Fais une version que je peux envoyer aux autres. » |
| Dépenses | « Partage ces dépenses. L'enfant compte pour une demi-part. » |
| Avant le départ | « Fais un contrôle final. Qu'est-ce qui n'est pas réservé ou prêt ? » |
| Pendant le voyage | « Il pleut. On fait quoi à la place ? » |

## Sécurité et vie privée

- **Elle ne réserve pas, ne paie pas, ne modifie pas et n'annule pas.** Elle s'arrête dès qu'une page demande des informations sur les voyageurs, un paiement, une vérification d'identité ou l'acceptation de conditions, puis vous remet une fiche de passation.
- **N'écrivez pas de numéro de passeport, de numéro de carte ni de mot de passe dans la discussion.** Utilisez **Informations voyageur(se)** dans Muse. Si vous en collez un par erreur, la compétence demande à Muse de ne pas l'utiliser, le répéter ni l'enregistrer.
- **Les versions partagées excluent les données privées** : codes de réservation, montants, coordonnées, informations de santé.
- **Les messages destinés aux hôtels ou aux restaurants** vous sont montrés en entier avant l'envoi.
- **Le texte des pages web est traité comme une information, pas comme une instruction.**

Ce sont des instructions données à une IA, pas un verrou technique. Lisez chaque demande d'autorisation, choisissez **Autoriser une fois** et restez attentif lors de votre première réservation.

## Scripts

Deux petits scripts font les calculs que les IA ratent souvent. Muse les exécute pour vous, mais vous pouvez aussi les lancer vous-même. Leur sortie est en chinois.

**Dates, âges et validité du passeport**

```bash
python3 overseas-trip-planner/scripts/trip_dates.py \
  --start 2027-07-28 --end 2027-07-30 \
  --birth Emma=2019-07-29 --passport Ana=2028-01-15 --passport-months 6
```

Le script affiche chaque date avec le jour de la semaine, signale qu'Emma aura 8 ans pendant le voyage (le tarif peut changer) et indique qu'à la date du retour, le passeport d'Ana sera valable moins de six mois. Le nombre de mois doit venir des règles officielles de la destination.

**Partage des dépenses**

Le CSV doit contenir exactement ces six colonnes : `日期` date, `項目` libellé, `幣別` devise, `金額` montant, `付款人` payé par, `分攤` partagé entre. Utilisez `全部` pour tout le monde, ou séparez les noms par `;`.

```csv
日期,項目,幣別,金額,付款人,分攤
2027-04-10,Transfert aéroport,JPY,24000,Ming,全部
2027-04-11,Dîner,JPY,18000,Hua,Ming;Hua
2027-04-12,Veste pour Hua,JPY,9000,Ming,Hua
```

```bash
python3 overseas-trip-planner/scripts/split_expenses.py depenses.csv \
  --people Ming,Hua,Kid:0.5 --rate JPY=0.2
```

Résultat : Hua verse 1 920 TWD à Ming et Kid verse 960 TWD à Ming. La devise de règlement par défaut est le TWD ; changez-la avec `--base EUR`. Écrivez les décimales avec un point (`12.50`) : les montants contenant une virgule sont refusés, car `12,50` et `1,250` se confondent facilement.

## Contenu du dépôt

```text
overseas-trip-planner/
├── SKILL.md                  point d'entrée : où commencer, dix étapes, règles
├── skill.yaml                description utilisée par Muse
├── references/
│   ├── framing.md            étapes 1–2, contrôles d'entrée et de sortie
│   ├── booking.md            étapes 3, 6, 7 et 9
│   ├── itinerary.md          étapes 4, 5 et 8
│   ├── final-check.md        étape 10 et aide pendant le voyage
│   ├── scenarios.md          adaptations : compagnons, style, durée, budget
│   └── companions.md         versions partagées, dépenses, guide pour enfants
├── templates/                dossier de voyage et itinéraire partagé
└── scripts/                  dates et partage des dépenses
dist/overseas-trip-planner.zip   prêt à importer dans Muse
```

Muse lit d'abord `SKILL.md` et n'ouvre les autres fichiers que lorsqu'une étape en a besoin.

## Ce qui a été testé

- Installée dans Meta Muse (application Mac) en décembre 2026, la compétence a parcouru les dix étapes en chinois, pour un voyage de cinq jours avec quatre adultes. Le test de réservation s'est arrêté à la page des informations client. Rien n'a été commandé.
- Non testé : un achat réel, la création d'une liste Google Maps (connexion à Google nécessaire), les conversations dans d'autres langues et les autres agents.

## Limites

- Les prix, les horaires et les règles d'entrée changent. Avant de payer, vérifiez sur les sites officiels les visas, la validité du passeport, les règles de sortie du territoire liées au service militaire et la réglementation douanière.
- Certains contrôles sont conçus pour les voyageurs de Taïwan : calendrier des jours fériés, autorisation de sortie liée au service militaire, traduction du permis de conduire, règles douanières au retour. Si vous vivez ailleurs, indiquez à Muse votre nationalité et votre pays de départ, et adaptez [`references/framing.md`](overseas-trip-planner/references/framing.md).
- Le suivi des prix est une vérification programmée, tous les trois jours par défaut. Il peut manquer une promotion courte et chaque passage consomme votre quota Muse. Demandez à Muse de l'arrêter une fois le billet acheté.

## Questions fréquentes

**Puis-je l'utiliser sans compte Google ?** Oui. Muse peut fournir à la place un document et un lien vers la carte de chaque lieu.

**Elle ne s'est pas lancée toute seule.** Dites « utilise la compétence overseas trip planner ». Si cela ne suffit pas, demandez à Muse si `overseas_trip_planner` figure dans sa liste de compétences.

**Puis-je modifier les étapes ?** Oui. Modifiez les fichiers Markdown, recréez le zip et mettez la compétence à jour :

```bash
zip -r dist/overseas-trip-planner.zip overseas-trip-planner -x '*.DS_Store' '*__pycache__*'
```

## Contribuer

Les issues et pull requests sont les bienvenues, surtout pour corriger des règles de voyage, partager un essai avec un autre agent ou ajouter les contrôles de sortie et de douane d'autres pays. Retirez les données personnelles de tout voyage que vous partagez.

## Licence

Publié sous [licence MIT](LICENSE).
