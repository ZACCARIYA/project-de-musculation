#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test des Dépendances - Système de Tickets Intelligents
Vérifie que toutes les bibliothèques nécessaires sont installées
"""

def test_dependencies():
    """Teste l'installation de toutes les dépendances"""
    print("🔍 Test des Dépendances - Système de Tickets Intelligents")
    print("=" * 60)
    
    dependencies = [
        ("qrcode", "Génération de QR Codes"),
        ("PIL", "Traitement d'images (Pillow)"),
        ("flask", "Serveur web Flask"),
        ("requests", "Requêtes HTTP"),
        ("reportlab", "Génération de PDF"),
        ("sqlite3", "Base de données SQLite"),
        ("datetime", "Gestion des dates"),
        ("os", "Système d'exploitation"),
        ("subprocess", "Processus système"),
        ("webbrowser", "Navigation web")
    ]
    
    results = []
    
    for module_name, description in dependencies:
        try:
            if module_name == "PIL":
                from PIL import Image
                status = "✅"
            elif module_name == "sqlite3":
                import sqlite3
                status = "✅"
            elif module_name == "datetime":
                import datetime
                status = "✅"
            elif module_name == "os":
                import os
                status = "✅"
            elif module_name == "subprocess":
                import subprocess
                status = "✅"
            elif module_name == "webbrowser":
                import webbrowser
                status = "✅"
            else:
                __import__(module_name)
                status = "✅"
            
            results.append((module_name, description, status, "OK"))
            
        except ImportError as e:
            status = "❌"
            results.append((module_name, description, status, f"Erreur: {e}"))
        except Exception as e:
            status = "⚠️"
            results.append((module_name, description, status, f"Problème: {e}"))
    
    # Affichage des résultats
    print(f"{'Module':<15} {'Description':<30} {'Statut':<5} {'Détails'}")
    print("-" * 60)
    
    for module, desc, status, details in results:
        print(f"{module:<15} {desc:<30} {status:<5} {details}")
    
    print("\n" + "=" * 60)
    
    # Résumé
    success_count = sum(1 for _, _, status, _ in results if status == "✅")
    total_count = len(results)
    
    print(f"📊 Résumé : {success_count}/{total_count} dépendances installées avec succès")
    
    if success_count == total_count:
        print("🎉 Toutes les dépendances sont installées ! Le système est prêt.")
        return True
    else:
        print("⚠️ Certaines dépendances sont manquantes. Vérifiez l'installation.")
        return False

def test_qr_code_generation():
    """Teste la génération de QR Code"""
    print("\n🔍 Test de Génération de QR Code")
    print("-" * 40)
    
    try:
        import qrcode
        from PIL import Image
        
        # Créer un QR Code de test
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_L,
            box_size=10,
            border=4,
        )
        
        test_url = "http://localhost:5000/subscription/1"
        qr.add_data(test_url)
        qr.make(fit=True)
        
        # Créer l'image
        qr_img = qr.make_image(fill_color="black", back_color="white")
        
        # Sauvegarder temporairement
        test_file = "test_qr_code.png"
        qr_img.save(test_file)
        
        print(f"✅ QR Code généré avec succès : {test_file}")
        print(f"🔗 URL encodée : {test_url}")
        
        # Nettoyer
        import os
        if os.path.exists(test_file):
            os.remove(test_file)
            print("🧹 Fichier de test supprimé")
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors de la génération du QR Code : {e}")
        return False

def test_flask_server():
    """Teste le serveur Flask"""
    print("\n🔍 Test du Serveur Flask")
    print("-" * 40)
    
    try:
        import flask
        print(f"✅ Flask installé : version {flask.__version__}")
        
        # Vérifier que le fichier serveur existe
        import os
        server_file = "subscription_status_server.py"
        
        if os.path.exists(server_file):
            print(f"✅ Fichier serveur trouvé : {server_file}")
            
            # Lire le fichier pour vérifier la syntaxe
            with open(server_file, 'r', encoding='utf-8') as f:
                content = f.read()
                if "from flask import Flask" in content:
                    print("✅ Syntaxe Flask détectée dans le fichier")
                else:
                    print("⚠️ Syntaxe Flask non détectée")
        else:
            print(f"❌ Fichier serveur manquant : {server_file}")
            return False
        
        return True
        
    except Exception as e:
        print(f"❌ Erreur lors du test Flask : {e}")
        return False

def test_database_connection():
    """Teste la connexion à la base de données"""
    print("\n🔍 Test de Connexion Base de Données")
    print("-" * 40)
    
    try:
        import sqlite3
        import os
        
        db_file = "gym_management.db"
        
        if os.path.exists(db_file):
            print(f"✅ Base de données trouvée : {db_file}")
            
            # Tester la connexion
            conn = sqlite3.connect(db_file)
            cursor = conn.cursor()
            
            # Vérifier les tables
            cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
            tables = cursor.fetchall()
            
            print(f"✅ Connexion réussie. Tables trouvées : {len(tables)}")
            
            for table in tables:
                print(f"   📋 {table[0]}")
            
            conn.close()
            return True
        else:
            print(f"⚠️ Base de données non trouvée : {db_file}")
            print("💡 Créez d'abord un client et un abonnement dans l'application")
            return False
        
    except Exception as e:
        print(f"❌ Erreur lors du test de la base de données : {e}")
        return False

def main():
    """Fonction principale de test"""
    print("🚀 Test du Système de Tickets Intelligents")
    print("=" * 60)
    
    # Tests des dépendances
    deps_ok = test_dependencies()
    
    if deps_ok:
        # Tests fonctionnels
        qr_ok = test_qr_code_generation()
        flask_ok = test_flask_server()
        db_ok = test_database_connection()
        
        print("\n" + "=" * 60)
        print("📊 RÉSULTATS FINAUX")
        print("=" * 60)
        
        print(f"🔧 Dépendances : {'✅ OK' if deps_ok else '❌ ÉCHEC'}")
        print(f"📱 QR Code : {'✅ OK' if qr_ok else '❌ ÉCHEC'}")
        print(f"🌐 Flask : {'✅ OK' if flask_ok else '❌ ÉCHEC'}")
        print(f"🗄️ Base de données : {'✅ OK' if db_ok else '❌ ÉCHEC'}")
        
        if all([deps_ok, qr_ok, flask_ok, db_ok]):
            print("\n🎉 Tous les tests sont réussis !")
            print("🚀 Le système de tickets intelligents est prêt à l'emploi.")
            print("\n📋 Prochaines étapes :")
            print("1. Lancer l'application : py main.py")
            print("2. Démarrer le serveur web via le bouton '🌐 Démarrer Serveur Web'")
            print("3. Générer un ticket de paiement pour tester les QR Codes")
        else:
            print("\n⚠️ Certains tests ont échoué.")
            print("🔧 Vérifiez l'installation des composants manquants.")
    else:
        print("\n❌ Impossible de continuer les tests sans les dépendances de base.")
        print("🔧 Installez d'abord les dépendances manquantes.")

if __name__ == "__main__":
    main()
