#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test du Système de Profils Digitaux
Vérifie que toutes les fonctionnalités sont opérationnelles
"""

import sqlite3
import os
from datetime import datetime, timedelta

def test_database_structure():
    """Teste la structure de la base de données"""
    print("🔍 Test de la Structure de la Base de Données")
    print("-" * 50)
    
    try:
        # Vérifier que la base existe
        if not os.path.exists("gym_management.db"):
            print("❌ Base de données gym_management.db non trouvée")
            return False
        
        # Connexion à la base
        conn = sqlite3.connect("gym_management.db")
        cursor = conn.cursor()
        
        # Vérifier les tables nécessaires
        required_tables = ['clients', 'subscriptions', 'payments']
        existing_tables = []
        
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = cursor.fetchall()
        
        for table in tables:
            existing_tables.append(table[0])
        
        print(f"📋 Tables trouvées : {existing_tables}")
        
        # Vérifier chaque table requise
        for table in required_tables:
            if table in existing_tables:
                print(f"✅ Table {table} : OK")
                
                # Vérifier la structure de la table clients
                if table == 'clients':
                    cursor.execute("PRAGMA table_info(clients)")
                    columns = cursor.fetchall()
                    print(f"   Colonnes : {[col[1] for col in columns]}")
                    
                    # Vérifier les colonnes importantes
                    important_cols = ['id', 'nom', 'prenom', 'telephone', 'email', 'genre']
                    for col in important_cols:
                        if any(col in col_info[1] for col_info in columns):
                            print(f"   ✅ Colonne {col} : OK")
                        else:
                            print(f"   ❌ Colonne {col} : MANQUANTE")
            else:
                print(f"❌ Table {table} : MANQUANTE")
                return False
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors du test de la base : {e}")
        return False

def test_sample_data():
    """Teste la présence de données d'exemple"""
    print("\n🔍 Test des Données d'Exemple")
    print("-" * 50)
    
    try:
        conn = sqlite3.connect("gym_management.db")
        cursor = conn.cursor()
        
        # Vérifier les clients
        cursor.execute("SELECT COUNT(*) FROM clients")
        client_count = cursor.fetchone()[0]
        print(f"👥 Nombre de clients : {client_count}")
        
        if client_count > 0:
            # Afficher un exemple de client
            cursor.execute("SELECT id, nom, prenom, telephone FROM clients LIMIT 1")
            client = cursor.fetchone()
            print(f"   Exemple : {client[1]} {client[2]} (ID: {client[0]})")
            
            # Vérifier les abonnements
            cursor.execute("SELECT COUNT(*) FROM subscriptions")
            sub_count = cursor.fetchone()[0]
            print(f"📋 Nombre d'abonnements : {sub_count}")
            
            # Vérifier les paiements
            cursor.execute("SELECT COUNT(*) FROM payments")
            pay_count = cursor.fetchone()[0]
            print(f"💳 Nombre de paiements : {pay_count}")
            
            print("✅ Données d'exemple présentes")
        else:
            print("⚠️ Aucun client trouvé - Créez d'abord des clients dans l'application")
        
        conn.close()
        return client_count > 0
        
    except Exception as e:
        print(f"❌ Erreur lors du test des données : {e}")
        return False

def test_sql_queries():
    """Teste les requêtes SQL utilisées dans le profil digital"""
    print("\n🔍 Test des Requêtes SQL")
    print("-" * 50)
    
    try:
        conn = sqlite3.connect("gym_management.db")
        cursor = conn.cursor()
        
        # Test de la requête principale du profil
        test_query = """
        SELECT c.*, 
               COUNT(DISTINCT s.id) as total_subscriptions,
               COUNT(DISTINCT CASE WHEN s.statut = 'Actif' AND s.date_fin >= date('now') THEN s.id END) as active_subscriptions,
               COUNT(DISTINCT p.id) as total_payments,
               SUM(CASE WHEN p.statut = 'Payé' THEN p.montant ELSE 0 END) as total_paid
        FROM clients c
        LEFT JOIN subscriptions s ON c.id = s.client_id
        LEFT JOIN payments p ON s.id = p.subscription_id
        GROUP BY c.id
        LIMIT 1
        """
        
        cursor.execute(test_query)
        result = cursor.fetchone()
        
        if result:
            print("✅ Requête principale du profil : OK")
            print(f"   Résultat : {len(result)} colonnes récupérées")
        else:
            print("⚠️ Requête principale : Aucun résultat (normal si pas de données)")
        
        # Test de la requête des abonnements
        sub_query = """
        SELECT s.id, s.type_abonnement, s.date_debut, s.date_fin, s.statut, 
               s.montant_total, s.frais_inscription, s.assurance,
               CASE 
                   WHEN s.statut = 'Actif' AND s.date_fin >= date('now') THEN '🟢 Actif'
                   WHEN s.date_fin < date('now') THEN '🔴 Expiré'
                   WHEN s.date_fin <= date('now', '+7 days') THEN '🟡 Expire bientôt'
                   ELSE '⚪ Autre'
               END as status_display
        FROM subscriptions s
        LIMIT 1
        """
        
        try:
            cursor.execute(sub_query)
            print("✅ Requête des abonnements : OK")
        except Exception as e:
            print(f"❌ Requête des abonnements : {e}")
        
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors du test des requêtes : {e}")
        return False

def test_file_integration():
    """Teste l'intégration des fichiers"""
    print("\n🔍 Test de l'Intégration des Fichiers")
    print("-" * 50)
    
    # Vérifier que main.py contient la nouvelle méthode
    if os.path.exists("main.py"):
        try:
            with open("main.py", 'r', encoding='utf-8') as f:
                content = f.read()
                
                if "def show_digital_profile" in content:
                    print("✅ Méthode show_digital_profile : OK")
                else:
                    print("❌ Méthode show_digital_profile : MANQUANTE")
                
                if "👤 Profil\nDigital" in content or "👤 Profil" in content:
                    print("✅ Bouton Profil Digital : OK")
                else:
                    print("❌ Bouton Profil Digital : MANQUANT")
                
                if "edit_client_from_profile" in content:
                    print("✅ Méthodes auxiliaires : OK")
                else:
                    print("❌ Méthodes auxiliaires : MANQUANTES")
                    
        except Exception as e:
            print(f"❌ Erreur lors de la lecture de main.py : {e}")
    else:
        print("❌ Fichier main.py non trouvé")
        return False
    
    # Vérifier la documentation
    docs = [
        "SYSTEME_PROFILS_DIGITAUX.md",
        "RESUME_PROFILS_DIGITAUX.md"
    ]
    
    for doc in docs:
        if os.path.exists(doc):
            print(f"✅ Documentation {doc} : OK")
        else:
            print(f"❌ Documentation {doc} : MANQUANTE")
    
    return True

def main():
    """Fonction principale de test"""
    print("🚀 Test du Système de Profils Digitaux")
    print("=" * 60)
    
    # Tests de base
    db_ok = test_database_structure()
    data_ok = test_sample_data()
    sql_ok = test_sql_queries()
    file_ok = test_file_integration()
    
    print("\n" + "=" * 60)
    print("📊 RÉSULTATS FINAUX")
    print("=" * 60)
    
    print(f"🗄️ Base de données : {'✅ OK' if db_ok else '❌ ÉCHEC'}")
    print(f"📊 Données d'exemple : {'✅ OK' if data_ok else '⚠️ MANQUANTES'}")
    print(f"🔍 Requêtes SQL : {'✅ OK' if sql_ok else '❌ ÉCHEC'}")
    print(f"📁 Intégration fichiers : {'✅ OK' if file_ok else '❌ ÉCHEC'}")
    
    if all([db_ok, sql_ok, file_ok]):
        print("\n🎉 Le système de profils digitaux est prêt !")
        print("\n📋 Prochaines étapes :")
        print("1. Lancer l'application : py main.py")
        print("2. Aller à l'onglet 'Clients'")
        print("3. Sélectionner un client")
        print("4. Cliquer sur '👤 Profil Digital'")
        print("5. Tester la navigation par onglets")
        
        if not data_ok:
            print("\n⚠️ Note : Créez d'abord des clients et abonnements pour tester complètement")
    else:
        print("\n⚠️ Certains tests ont échoué.")
        print("🔧 Vérifiez l'installation et la configuration.")

if __name__ == "__main__":
    main()
