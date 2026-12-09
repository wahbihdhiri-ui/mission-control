# Compte rendu - Mission Control

## Question ingenieur

Une categorie inconnue doit etre soumise a une revue humaine parce qu'une reponse automatique
incorrecte peut orienter un ticket vers la mauvaise equipe ou sous-estimer sa gravite. La revue
humaine permet de verifier le contexte et d'enrichir les donnees avant une nouvelle classification.

## Defi TDD

Le test `login outage` est plus utile qu'un test isolé de `login`, car il vérifie simultanément deux
règles. La règle infrastructure est placée avant la règle authentification : le ticket est donc classé
`infra/high`, même si le mot `login` est présent.

## Analyse critique

- `no outage` renvoie `unknown/review`, alors que c'est une négation qui ne décrit pas une panne :
  le test montre qu'une simple recherche de mot-clé peut mal interpréter le contexte.
- `wireless unavailable` renvoie `unknown/review` : il échappe au motif `wifi` et montrerait
  qu'une catégorie réseau devrait reconnaître des synonymes comme `wireless`.
- `login outage` renvoie `infra/high` : la règle infrastructure l'emporte volontairement sur
  la règle authentification.

Des données annotées permettraient de mesurer les ambiguïtés, d'ajouter des synonymes, de gérer
les négations et d'entraîner un modèle à partir du contexte au lieu de dépendre uniquement de
comparaisons textuelles. Elles permettraient aussi de partager les tickets en ensembles
d'entraînement, de validation et de test afin d'éviter le surapprentissage.
