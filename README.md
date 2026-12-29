# Suivi de candidatures

Une application pour enregistrer et suivre ses candidatures : quelle offre, quel CV,
quand relancer ?

C'est la suite de [job-search-tracker](https://github.com/eduardevs/job-search-tracker),
qui fonctionne avec Google Sheets et Google Drive. Cette version ne dépend plus de
Google : elle tourne dans un conteneur.

**État : début du projet.** Les cases cochées sont les fonctionnalités terminées.

## Technologies

- **Serveur** : Python, FastAPI
- **Données** : SQLite
- **Lancement** : Docker Compose
- **Tests** : pytest
- **Plus tard** : AWS, Terraform, GitHub Actions

## Fonctionnalités

### 1. Version simple

- [x] Vérifier que l'application répond (`GET /health`)
- [ ] Ajouter une candidature : entreprise, poste, lien
- [ ] Voir la liste des candidatures
- [ ] Changer le statut
- [ ] Calculer la date de relance : 7 jours après l'envoi
- [ ] Garder les données après un redémarrage

### 2. Ensuite

**Candidatures**
- [ ] Afficher la page web, sur téléphone et ordinateur
- [ ] Importer un CV et une lettre de motivation
- [ ] Modifier une candidature et ajouter des notes
- [ ] Signaler une offre déjà enregistrée

**Suivi**
- [ ] Rechercher, filtrer et trier par urgence
- [ ] Noter la date et l'heure d'un entretien
- [ ] Garder un brouillon avec seulement le lien
- [ ] Accepter une candidature spontanée, sans lien

**Import automatique**
- [ ] Remplir la fiche à partir du lien de l'offre

### 3. Plus tard

**Analyse et motivation**
- [ ] Reconnaître le secteur, les technos et la plateforme
- [ ] Classer les technos les plus demandées
- [ ] Objectif du jour, série de jours réussis et jours de repos
- [ ] Candidatures par semaine, taux de réponse, CV le plus efficace

**Confort**
- [ ] Mode sombre et export en Excel
- [ ] Rappel par mail des relances et des entretiens
- [ ] Préparer un prompt pour écrire une lettre ou un mail avec une IA

**Mise en ligne**
- [ ] Connexion avec mot de passe
- [ ] Déploiement sur AWS avec Terraform
- [ ] Démo publique avec des données fictives

## Règles à respecter

| Statut | Date d'envoi | Relance |
|---|---|---|
| Brouillon, À faire | Effacée | Effacée |
| Envoyée | Aujourd'hui, si elle est vide | Dans 7 jours, si elle est vide |
| Relancée | Inchangée | Dans 7 jours |
| En cours, Entretien, Offre reçue, Refusée | Inchangée | Effacée |

- Une candidature est **à relancer** si elle est « Envoyée » ou « Relancée » et que sa
  date de relance est arrivée.
- L'entreprise, le poste et le lien sont obligatoires, sauf pour un brouillon (le lien
  suffit) et une candidature spontanée (le lien est facultatif).

## Principes

- **KISS** : la solution la plus simple qui marche.
- **DRY** : chaque règle existe à un seul endroit.
- Une fonctionnalité à la fois, avec son test.
- Une installation = une personne.
- Aucune donnée personnelle ni aucun secret dans le dépôt.