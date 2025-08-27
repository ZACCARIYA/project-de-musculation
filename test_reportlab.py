#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Test simple pour vérifier que reportlab fonctionne
"""

try:
    from reportlab.lib.pagesizes import A4
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.lib.units import inch
    from reportlab.lib import colors
    
    print("✅ reportlab importé avec succès !")
    
    # Test de création d'un PDF simple
    doc = SimpleDocTemplate("test_reportlab.pdf", pagesize=A4)
    story = []
    styles = getSampleStyleSheet()
    
    # Titre
    title = Paragraph("Test ReportLab", styles['Heading1'])
    story.append(title)
    story.append(Spacer(1, 20))
    
    # Contenu
    content = Paragraph("Ceci est un test de la bibliothèque reportlab pour la génération de PDF.", styles['Normal'])
    story.append(content)
    
    # Construire le PDF
    doc.build(story)
    
    print("✅ PDF de test créé avec succès : test_reportlab.pdf")
    print("🎉 reportlab fonctionne parfaitement !")
    
except ImportError as e:
    print(f"❌ Erreur d'import : {e}")
    print("💡 Installez reportlab avec : pip install reportlab")
except Exception as e:
    print(f"❌ Erreur lors de la création du PDF : {e}")
    print("💡 Vérifiez que reportlab est correctement installé")
