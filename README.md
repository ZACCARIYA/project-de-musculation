# Gestion Salle de Musculation

Un système de gestion complet pour salle de musculation développé en Python avec Tkinter.

## Fonctionnalités

### Module Gestion des Clients
- ✅ Ajouter un client (saisie complète des infos personnelles)
- ✅ Modifier les informations d'un client existant
- ✅ Supprimer un client
- ✅ Rechercher un client par : Nom, CIN, N° Client, Profession, Filière, Ville
- ✅ Afficher la liste des clients (N° Client, Nom, Prénom, CIN, Ville, etc.)
- ✅ Consulter l'historique d'un client (abonnements, paiements)
- ✅ Importer une photo du client

### Module Gestion des Abonnements
- ✅ Créer un nouvel abonnement pour un client
- ✅ Modifier les détails d'un abonnement existant
- ✅ Supprimer un abonnement
- ✅ Définir :
  - Date début / Date fin
  - Type d'abonnement (Mensuel, Trimestriel, Annuel, Personnalisé)
  - Durée (en jours/mois)
  - Frais d'inscription
  - Assurance (optionnelle)
  - Montant abonnement total (calcul automatique)
- ✅ Suivi du statut d'un abonnement (Actif, Expiré, Suspendu)
- ✅ Consultation de l'historique des abonnements d'un client
- ✅ Liste des abonnements en cours / expirés / bientôt expirés
- ✅ Alertes automatiques pour les abonnements expirés
- ✅ **Gestion Avancée des Expirations** - Vue admin complète avec statuts colorés
- ✅ **Alertes Expiration Proche** - Détection automatique des abonnements expirant dans les 7 jours
- ✅ **Système de Rappels** - Notifications par email/SMS avec messages personnalisés
- ✅ **Export des Listes** - Export des abonnements expirés et expirant bientôt

### Module Trésorerie
- ✅ Suivi des recettes (abonnements encaissés)
- ✅ Suivi des dépenses (salaire, charges, matériel, électricité, etc.)
- ✅ Saisir une nouvelle entrée (recette)
- ✅ Saisir une nouvelle sortie (dépense)
- ✅ Modifier ou supprimer une transaction
- ✅ Afficher le solde de la trésorerie
- ✅ Statistiques mensuelles et annuelles (Recettes, Dépenses, Bénéfices)
- ✅ Statistiques par catégorie
- ✅ Calcul automatique du solde avec code couleur
- ✅ **Smart Insights** - Analyse intelligente des tendances et projections

### Module Gestion des Paiements
- ✅ **Dashboard Paiements** - Interface complète de gestion des paiements
- ✅ **Ajouter un paiement** - Nom Client, Pack, Montant, Mode de paiement, Statut
- ✅ **Modifier/Supprimer** - Gestion complète des paiements existants
- ✅ **Lister tous les paiements** - Nom, Montant, Date, Statut
- ✅ **Filtres avancés** - Par mois, année ou statut
- ✅ **Statistiques détaillées** - Mensuelles et par mode de paiement
- ✅ **Résumé en temps réel** - Total, payés, en attente
- ✅ **📊 Statistiques Rapides** - Total payé, Paiements partiels, Montant restant, Nombre total
- ✅ **🤖 Smart Insights** - Top 5 clients, Meilleurs mois, Taux de complétion, Prévisions revenus, Tendances
- ✅ **🔗 Liaison Abonnement** - Chaque paiement rattaché à un abonnement spécifique
- ✅ **📊 Suivi des Soldes** - Calcul automatique des montants payés/restants par abonnement
- ✅ **🎨 Code Couleur** - Mise en évidence des statuts de paiement (Payé, En attente, Partiel, Annulé)
- ✅ **📋 Détails Abonnement** - Vue détaillée de l'abonnement et de son historique de paiements
- ✅ **🔄 Mise à Jour Automatique** - Statuts d'abonnement mis à jour automatiquement selon les paiements
- ✅ **🔍 Recherche Rapide** - Recherche instantanée par nom de client et filtrage par statut
- ✅ **🎯 Mise en Évidence Automatique** - Abonnements expirés en rouge, expirant bientôt en orange
- ✅ **📈 Statistiques Intelligentes** - Calcul automatique des métriques avancées (clients uniques, moyennes, fourchettes)
- ✅ **⚡ Actualisation Automatique** - Bouton de rafraîchissement pour mettre à jour toutes les données

### Module Exploitation/Rapports
- ✅ **👥 Liste des Clients Actifs** - Clients avec abonnements actifs ou payés
- ✅ **❌ Liste des Clients Inactifs** - Clients avec abonnements expirés ou sans abonnement
- ✅ **🔴 Liste des Abonnements Expirés** - Abonnements dont la date de fin est dépassée
- ✅ **🟠 Liste des Abonnements Arrivant à Échéance** - Abonnements expirant dans les 7 jours
- ✅ **📋 Historique Complet d'un Client** - Tous les abonnements et paiements d'un client
- ✅ **💰 Rapport des Paiements** - Par jour, mois ou année avec taux de recouvrement
- ✅ **💼 Rapport des Recettes et Dépenses** - Analyse financière mensuelle avec marges
- ✅ **📈 Statistiques Générales** - Nombre de clients, taux de renouvellement, revenus totaux
- ✅ **📄 Export des Rapports** - Export PDF et Excel professionnel avec mise en forme

### Exploitation et Rapports - Fonctionnalités Avancées
- **🎨 Mise en Évidence Automatique** : Abonnements expirés en rouge, expirant bientôt en orange
- **📊 Analyses Multicritères** : Rapports par jour, mois, année avec calculs automatiques
- **👥 Segmentation Clients** : Classification automatique actifs/inactifs
- **💼 Rapports Financiers** : Recettes, dépenses, bénéfices avec calcul de marges
- **📈 Statistiques Avancées** : Taux de renouvellement, revenus moyens, métriques clés
- **📋 Historique Complet** : Vue chronologique de toutes les activités client
- **🔄 Actualisation Temps Réel** : Données toujours à jour avec un clic
- **📄 Export Professionnel** : PDF avec mise en forme et Excel multi-feuilles

## Installation

1. Assurez-vous d'avoir Python 3.7+ installé
2. Clonez ou téléchargez ce projet
3. Installez les dépendances :
```bash
pip install -r requirements.txt
```

## Utilisation

1. Lancez l'application :
```bash
python main.py
```

2. L'interface principale s'ouvre avec les onglets suivants :
   - **🏠 Dashboard Principal** : Vue d'ensemble intelligente avec filtres automatiques
   - **Clients** : Gestion des clients
   - **Abonnements** : Gestion des abonnements
   - **Trésorerie** : Gestion financière complète
   - **Paiements** : Gestion des paiements
   - **📊 Exploitation/Rapports** : Rapports complets et analyses
   - **Dépenses** : Module en développement

## Fonctionnalités détaillées

### 🏠 Dashboard Principal - Vue d'Ensemble Intelligente
- **Statistiques en temps réel** : Total clients, répartition par genre, abonnements actifs
- **Filtrage automatique par genre** : Garçons/Filles avec compteurs séparés
- **Gestion des abonnements** : Vue d'ensemble avec statuts colorés et jours restants
- **Système d'alertes automatiques** : Expirations proches, abonnements expirés, paiements en attente
- **Auto-refresh intelligent** : Mise à jour automatique toutes les 30 secondes
- **Actions rapides** : Création/modification directe depuis le dashboard
- **Interface responsive** : Design moderne avec code couleur intuitif

### Gestion des Clients
- **Recherche avancée** : Recherchez des clients par nom, CIN, numéro client, profession, filière ou ville
- **Formulaire complet** : Saisie de toutes les informations personnelles incluant photo
- **Historique** : Consultez l'historique complet des abonnements d'un client

### Gestion des Abonnements
- **Calcul automatique** : Le montant total est calculé automatiquement (frais + assurance)
- **Dates automatiques** : La date de fin est calculée automatiquement selon la durée
- **Statuts** : Suivi en temps réel du statut des abonnements
- **Alertes** : Notifications automatiques pour les abonnements expirés
- **Gestion des Expirations** : Vue admin complète avec statuts colorés (rouge=expiré, orange=expire bientôt, vert=actif)
- **Système de Rappels** : Notifications personnalisées pour les abonnements expirant dans les 7 jours
- **Export des Données** : Export des listes d'expiration pour suivi externe

### Gestion Avancée des Expirations - Fonctionnalités Détaillées
- **Vue Admin Complète** : Tableau de bord avec tous les abonnements et leurs statuts
- **Code Couleur Intuitif** : 
  - 🔴 **Rouge** : Abonnements expirés (action immédiate requise)
  - 🟠 **Orange** : Abonnements expirant dans les 7 jours (attention)
  - 🟢 **Vert** : Abonnements actifs (normal)
- **Détection Automatique** : Calcul automatique des jours restants/expirés
- **Système de Rappels** : 
  - Messages personnalisés par client
  - Support email et téléphone
  - Simulation d'envoi pour tests
  - Copie des messages dans le presse-papiers
- **Actions Rapides** : Renouvellement direct depuis l'interface
- **Export Complet** : Génération de rapports détaillés en format texte

### Gestion de la Trésorerie
- **Suivi complet** : Enregistrement de toutes les recettes et dépenses
- **Catégorisation** : Classification automatique des transactions par type
- **Solde en temps réel** : Calcul automatique du solde avec code couleur (vert/rouge)
- **Statistiques avancées** : Rapports mensuels, annuels et par catégorie
- **Modes de paiement** : Support de multiples moyens de paiement
- **Smart Insights** : Analyse intelligente avec tendances, projections et recommandations

### Gestion des Paiements
- **Dashboard complet** : Interface dédiée à la gestion des paiements
- **Filtres avancés** : Recherche par mois, année et statut
- **Statuts multiples** : Payé, En attente, Annulé
- **Modes de paiement** : Espèces, Chèque, Carte bancaire, Virement
- **Statistiques détaillées** : Taux de recouvrement et analyse par mode de paiement
- **Résumé en temps réel** : Suivi des paiements totaux, payés et en attente
- **📊 Statistiques Rapides** : Total payé, Paiements partiels, Montant restant, Nombre total de paiements
- **🤖 Smart Insights** : 
  - ⭐ Top 5 clients avec le plus de paiements
  - 📅 Meilleurs mois en termes de revenus
  - ⚖️ Taux de paiements complétés vs en retard
  - 📊 Prévisions de revenus (mois/année)
  - 📉 Tendance des paiements (courbe d'évolution)
  - 🔔 Alertes automatiques et recommandations
- **🔗 Liaison Abonnement** : Chaque paiement est rattaché à un abonnement spécifique du client
- **📊 Suivi des Soldes** : Calcul automatique des montants payés/restants par abonnement
- **🎨 Code Couleur** : Mise en évidence visuelle des statuts de paiement
- **📋 Détails Abonnement** : Vue complète de l'abonnement et de son historique de paiements
- **🔄 Mise à Jour Automatique** : Statuts d'abonnement mis à jour automatiquement selon les paiements
- **🔍 Recherche Rapide** : Recherche instantanée par nom de client dans les tableaux
- **🎯 Mise en Évidence Automatique** : Abonnements expirés en rouge, expirant bientôt en orange
- **📈 Statistiques Intelligentes** : Calcul automatique des métriques avancées (clients uniques, moyennes, fourchettes)
- **⚡ Actualisation Automatique** : Bouton de rafraîchissement pour mettre à jour toutes les données

### Smart Insights - Fonctionnalités Avancées
- **Tendances de Performance** : Identification des mois les plus performants avec marges bénéficiaires
- **Analyse des Coûts** : Classification des dépenses par importance avec indicateurs de tendance
- **Projection de Trésorerie** : Prévisions financières avec ajustements saisonniers
- **Métriques Clés** : Croissance des recettes, efficacité des dépenses, marge bénéficiaire
- **Recommandations Intelligentes** : Conseils personnalisés basés sur l'analyse des données

## Base de données

L'application utilise SQLite pour stocker les données :
- `clients` : Informations des clients
- `subscriptions` : Détails des abonnements
- `transactions` : Recettes et dépenses de la trésorerie
- `payments` : Gestion des paiements clients

La base de données est créée automatiquement au premier lancement.

## Structure du projet

```
chpro/
├── main.py              # Application principale
├── requirements.txt     # Dépendances Python
├── README.md           # Documentation
└── gym_management.db   # Base de données SQLite (créée automatiquement)
```

## Captures d'écran

L'interface reproduit fidèlement les captures d'écran fournies avec :
- Onglets pour les différents modules
- Critères de sélection pour la recherche
- Tableaux de données avec colonnes appropriées
- Boutons d'action (Nouveau, Modifier, Supprimer, etc.)
- Formulaires détaillés pour la saisie des données

## Développement

Pour étendre l'application :
1. Les modules Exploitation, Trésorerie et Dépenses sont prêts à être développés
2. La structure de base de données peut être étendue
3. L'interface utilise Tkinter pour une compatibilité maximale

## Support

Pour toute question ou problème, consultez le code source ou contactez le développeur.
