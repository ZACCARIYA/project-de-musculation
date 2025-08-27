#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Serveur Web Flask pour le Système de Tickets Intelligents
Affiche le statut des abonnements via QR Code
"""

from flask import Flask, render_template_string, request, jsonify
import sqlite3
import os
from datetime import datetime, timedelta
import json

app = Flask(__name__)

# Configuration de la base de données
DATABASE_PATH = "gym_management.db"

def get_db_connection():
    """Crée une connexion à la base de données"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def get_subscription_status(subscription_id):
    """Récupère le statut complet d'un abonnement"""
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Récupérer les détails de l'abonnement avec les informations client
        query = """
        SELECT 
            s.id as subscription_id,
            s.type_abonnement,
            s.date_debut,
            s.date_fin,
            s.frais_inscription,
            s.assurance,
            s.montant_total,
            s.statut,
            s.client_id,
            c.nom,
            c.prenom,
            c.telephone,
            c.email,
            c.photo_path
        FROM subscriptions s
        JOIN clients c ON s.client_id = c.id
        WHERE s.id = ?
        """
        
        cursor.execute(query, (subscription_id,))
        subscription = cursor.fetchone()
        
        if not subscription:
            return None
        
        # Récupérer l'historique des paiements
        payments_query = """
        SELECT 
            p.montant,
            p.mode_paiement,
            p.date_paiement,
            p.statut,
            p.reference
        FROM payments p
        WHERE p.subscription_id = ?
        ORDER BY p.date_paiement DESC
        """
        
        cursor.execute(payments_query, (subscription_id,))
        payments = cursor.fetchall()
        
        # Calculer les statistiques
        total_paid = sum(p['montant'] for p in payments if p['statut'] == 'Payé')
        remaining_amount = subscription['montant_total'] - total_paid
        
        # Calculer les jours restants
        end_date = datetime.strptime(subscription['date_fin'], '%Y-%m-%d')
        days_remaining = (end_date - datetime.now()).days
        
        # Déterminer le statut
        if days_remaining < 0:
            status = "Expiré"
            status_color = "danger"
        elif days_remaining <= 7:
            status = "Expire bientôt"
            status_color = "warning"
        else:
            status = "Actif"
            status_color = "success"
        
        conn.close()
        
        return {
            'subscription': dict(subscription),
            'payments': [dict(p) for p in payments],
            'total_paid': total_paid,
            'remaining_amount': remaining_amount,
            'days_remaining': days_remaining,
            'status': status,
            'status_color': status_color
        }
        
    except Exception as e:
        print(f"Erreur lors de la récupération du statut: {e}")
        return None

@app.route('/')
def home():
    """Page d'accueil avec instructions"""
    html = """
    <!DOCTYPE html>
    <html lang="fr">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>🏋️ Salle de Musculation - Vérification Abonnement</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
        <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
        <style>
            body { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; }
            .hero-card { background: rgba(255,255,255,0.95); border-radius: 20px; box-shadow: 0 15px 35px rgba(0,0,0,0.1); }
            .feature-icon { font-size: 3rem; color: #667eea; }
            .qr-example { background: #f8f9fa; border-radius: 15px; padding: 20px; }
        </style>
    </head>
    <body>
        <div class="container py-5">
            <div class="row justify-content-center">
                <div class="col-lg-8">
                    <div class="hero-card p-5 text-center">
                        <div class="feature-icon mb-4">
                            <i class="fas fa-qrcode"></i>
                        </div>
                        <h1 class="display-4 fw-bold text-primary mb-4">
                            🏋️ Vérification Abonnement
                        </h1>
                        <p class="lead text-muted mb-5">
                            Scannez le QR Code de votre ticket de paiement pour vérifier le statut de votre abonnement
                        </p>
                        
                        <div class="qr-example mb-4">
                            <h5><i class="fas fa-info-circle text-info"></i> Comment utiliser :</h5>
                            <ol class="text-start">
                                <li>Scannez le QR Code de votre ticket de paiement</li>
                                <li>Consultez le statut de votre abonnement</li>
                                <li>Vérifiez vos informations et paiements</li>
                                <li>Contactez la réception si nécessaire</li>
                            </ol>
                        </div>
                        
                        <div class="row text-center">
                            <div class="col-md-4">
                                <div class="feature-icon mb-3">
                                    <i class="fas fa-clock text-success"></i>
                                </div>
                                <h5>Statut en Temps Réel</h5>
                                <p class="text-muted">Vérifiez l'état de votre abonnement</p>
                            </div>
                            <div class="col-md-4">
                                <div class="feature-icon mb-3">
                                    <i class="fas fa-credit-card text-primary"></i>
                                </div>
                                <h5>Historique Paiements</h5>
                                <p class="text-muted">Consultez vos transactions</p>
                            </div>
                            <div class="col-md-4">
                                <div class="feature-icon mb-3">
                                    <i class="fas fa-calendar text-warning"></i>
                                </div>
                                <h5>Dates Importantes</h5>
                                <p class="text-muted">Suivez vos échéances</p>
                            </div>
                        </div>
                        
                        <hr class="my-5">
                        
                        <div class="alert alert-info">
                            <i class="fas fa-phone me-2"></i>
                            <strong>Besoin d'aide ?</strong> Contactez la réception au 06 12 34 56 78
                        </div>
                    </div>
                </div>
            </div>
        </div>
        
        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    </body>
    </html>
    """
    return html

@app.route('/subscription/<int:subscription_id>')
def subscription_status(subscription_id):
    """Affiche le statut d'un abonnement spécifique"""
    status_data = get_subscription_status(subscription_id)
    
    if not status_data:
        return render_template_string("""
        <!DOCTYPE html>
        <html lang="fr">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>❌ Abonnement Non Trouvé</title>
            <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
            <style>
                body { background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%); min-height: 100vh; }
                .error-card { background: rgba(255,255,255,0.95); border-radius: 20px; box-shadow: 0 15px 35px rgba(0,0,0,0.1); }
            </style>
        </head>
        <body>
            <div class="container py-5">
                <div class="row justify-content-center">
                    <div class="col-lg-6">
                        <div class="error-card p-5 text-center">
                            <div class="display-1 text-danger mb-4">❌</div>
                            <h1 class="text-danger mb-4">Abonnement Non Trouvé</h1>
                            <p class="lead mb-4">L'abonnement demandé n'existe pas ou a été supprimé.</p>
                            <a href="/" class="btn btn-primary btn-lg">Retour à l'Accueil</a>
                        </div>
                    </div>
                </div>
            </div>
        </body>
        </html>
        """)
    
    subscription = status_data['subscription']
    payments = status_data['payments']
    
    # Formatage des dates
    def format_date(date_str):
        try:
            date_obj = datetime.strptime(date_str, '%Y-%m-%d')
            return date_obj.strftime('%d/%m/%Y')
        except:
            return date_str
    
    def format_datetime(datetime_str):
        try:
            datetime_obj = datetime.strptime(datetime_str, '%Y-%m-%d %H:%M:%S')
            return datetime_obj.strftime('%d/%m/%Y à %H:%M')
        except:
            return datetime_str
    
    html = f"""
    <!DOCTYPE html>
    <html lang="fr">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>🎫 Statut Abonnement - {subscription['nom']} {subscription['prenom']}</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
        <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
        <style>
            body {{ 
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); 
                min-height: 100vh; 
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            }}
            .status-card {{ 
                background: rgba(255,255,255,0.95); 
                border-radius: 20px; 
                box-shadow: 0 15px 35px rgba(0,0,0,0.1); 
                backdrop-filter: blur(10px);
            }}
            .status-badge {{ 
                font-size: 1.2rem; 
                padding: 10px 20px; 
                border-radius: 25px;
            }}
            .info-card {{ 
                background: #f8f9fa; 
                border-radius: 15px; 
                border-left: 5px solid #667eea;
                transition: transform 0.2s;
            }}
            .info-card:hover {{ transform: translateY(-2px); }}
            .payment-row {{ 
                background: white; 
                border-radius: 10px; 
                margin-bottom: 10px; 
                padding: 15px;
                border-left: 4px solid #28a745;
            }}
            .header-gradient {{ 
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                color: white;
                border-radius: 20px 20px 0 0;
            }}
            .qr-info {{ 
                background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
                color: white;
                border-radius: 15px;
            }}
        </style>
    </head>
    <body>
        <div class="container py-4">
            <div class="row justify-content-center">
                <div class="col-lg-10">
                    <div class="status-card">
                        <!-- Header -->
                        <div class="header-gradient p-4 text-center">
                            <div class="row align-items-center">
                                <div class="col-md-8 text-start">
                                    <h1 class="display-6 fw-bold mb-2">
                                        🎫 Ticket de Paiement
                                    </h1>
                                    <h2 class="h4 mb-0">
                                        {subscription['nom']} {subscription['prenom']}
                                    </h2>
                                </div>
                                <div class="col-md-4 text-end">
                                    <span class="badge status-badge bg-{status_data['status_color']}">
                                        {status_data['status']}
                                    </span>
                                </div>
                            </div>
                        </div>
                        
                        <div class="p-4">
                            <!-- Informations Client -->
                            <div class="row mb-4">
                                <div class="col-md-6">
                                    <div class="info-card p-3 h-100">
                                        <h5><i class="fas fa-user text-primary me-2"></i>Informations Client</h5>
                                        <hr>
                                        <p><strong>Nom :</strong> {subscription['nom']}</p>
                                        <p><strong>Prénom :</strong> {subscription['prenom']}</p>
                                        <p><strong>Téléphone :</strong> {subscription['telephone']}</p>
                                        <p><strong>Email :</strong> {subscription['email']}</p>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="info-card p-3 h-100">
                                        <h5><i class="fas fa-dumbbell text-success me-2"></i>Détails Abonnement</h5>
                                        <hr>
                                        <p><strong>Type :</strong> {subscription['type_abonnement']}</p>
                                        <p><strong>Date début :</strong> {format_date(subscription['date_debut'])}</p>
                                        <p><strong>Date fin :</strong> {format_date(subscription['date_fin'])}</p>
                                        <p><strong>Jours restants :</strong> 
                                            <span class="badge bg-{status_data['status_color']}">
                                                {status_data['days_remaining']} jours
                                            </span>
                                        </p>
                                    </div>
                                </div>
                            </div>
                            
                            <!-- Statut Financier -->
                            <div class="row mb-4">
                                <div class="col-md-4">
                                    <div class="info-card p-3 text-center">
                                        <div class="display-6 text-success mb-2">
                                            <i class="fas fa-money-bill-wave"></i>
                                        </div>
                                        <h5>Montant Total</h5>
                                        <h3 class="text-success">{subscription['montant_total']:.2f} DH</h3>
                                    </div>
                                </div>
                                <div class="col-md-4">
                                    <div class="info-card p-3 text-center">
                                        <div class="display-6 text-primary mb-2">
                                            <i class="fas fa-check-circle"></i>
                                        </div>
                                        <h5>Payé</h5>
                                        <h3 class="text-primary">{status_data['total_paid']:.2f} DH</h3>
                                    </div>
                                </div>
                                <div class="col-md-4">
                                    <div class="info-card p-3 text-center">
                                        <div class="display-6 text-warning mb-2">
                                            <i class="fas fa-clock"></i>
                                        </div>
                                        <h5>Restant</h5>
                                        <h3 class="text-warning">{status_data['remaining_amount']:.2f} DH</h3>
                                    </div>
                                </div>
                            </div>
                            
                            <!-- Historique des Paiements -->
                            <div class="info-card p-3 mb-4">
                                <h5><i class="fas fa-history text-info me-2"></i>Historique des Paiements</h5>
                                <hr>
                                {f'''
                                <div class="table-responsive">
                                    <table class="table table-hover">
                                        <thead class="table-light">
                                            <tr>
                                                <th>Date</th>
                                                <th>Montant</th>
                                                <th>Mode</th>
                                                <th>Statut</th>
                                                <th>Référence</th>
                                            </tr>
                                        </thead>
                                        <tbody>
                                            {''.join([f'''
                                            <tr class="{'table-success' if p['statut'] == 'Payé' else 'table-warning'}">
                                                <td>{format_datetime(p['date_paiement'])}</td>
                                                <td><strong>{p['montant']:.2f} DH</strong></td>
                                                <td>{p['mode_paiement']}</td>
                                                <td>
                                                    <span class="badge bg-{'success' if p['statut'] == 'Payé' else 'warning'}">
                                                        {p['statut']}
                                                    </span>
                                                </td>
                                                <td><code>{p['reference']}</code></td>
                                            </tr>
                                            ''' for p in payments])}
                                        </tbody>
                                    </table>
                                </div>
                                ''' if payments else '<p class="text-muted">Aucun paiement enregistré</p>'}
                            </div>
                            
                            <!-- Informations Supplémentaires -->
                            <div class="row mb-4">
                                <div class="col-md-6">
                                    <div class="info-card p-3">
                                        <h5><i class="fas fa-shield-alt text-info me-2"></i>Assurance</h5>
                                        <hr>
                                        <p><strong>Montant :</strong> {subscription['assurance']:.2f} DH</p>
                                        <p><strong>Frais d'inscription :</strong> {subscription['frais_inscription']:.2f} DH</p>
                                    </div>
                                </div>
                                <div class="col-md-6">
                                    <div class="qr-info p-3 text-center">
                                        <div class="display-4 mb-3">
                                            <i class="fas fa-qrcode"></i>
                                        </div>
                                        <h5>Ticket Numéro</h5>
                                        <h3 class="mb-0">{subscription['subscription_id']:06d}</h3>
                                        <small>Scannez ce QR Code pour vérifier votre statut</small>
                                    </div>
                                </div>
                            </div>
                            
                            <!-- Actions -->
                            <div class="text-center">
                                <a href="/" class="btn btn-outline-primary btn-lg me-3">
                                    <i class="fas fa-home me-2"></i>Accueil
                                </a>
                                <button class="btn btn-success btn-lg" onclick="window.print()">
                                    <i class="fas fa-print me-2"></i>Imprimer
                                </button>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </div>
        
        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
    </body>
    </html>
    """
    
    return html

@app.route('/api/subscription/<int:subscription_id>')
def api_subscription_status(subscription_id):
    """API JSON pour récupérer le statut d'un abonnement"""
    status_data = get_subscription_status(subscription_id)
    
    if not status_data:
        return jsonify({'error': 'Abonnement non trouvé'}), 404
    
    return jsonify(status_data)

if __name__ == '__main__':
    print("🚀 Démarrage du serveur de vérification des abonnements...")
    print("📱 Accédez à l'application via : http://localhost:5000")
    print("🔍 Exemple de vérification : http://localhost:5000/subscription/1")
    print("📊 API JSON : http://localhost:5000/api/subscription/1")
    print("\n💡 Gardez ce serveur ouvert pour que les QR Codes fonctionnent !")
    
    app.run(host='0.0.0.0', port=5000, debug=False)
