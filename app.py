import streamlit as st
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
import io
st.set_page_config(page_title="Generateur de Rapports Techniques", layout="wide")
st.title("Generateur de Rapports Techniques avec PDF")
st.sidebar.header("Informations du projet")
nom_projet = st.sidebar.text_input("Nom du projet", "Mon Projet")
surface = st.sidebar.number_input("Surface (m2)", 10, 10000, 150)
nb_etages = st.sidebar.number_input("Nombre d etages", 1, 10, 2)
type_batiment = st.sidebar.selectbox("Type de batiment", ["Residentiel", "Commercial", "Industriel", "Public"])
materiau = st.sidebar.selectbox("Materiau principal", ["Beton", "Acier", "Bois", "Verre", "Brique"])
if st.sidebar.button("Generer le rapport technique"):
    prix_m2 = {"Beton": 120, "Acier": 200, "Bois": 150, "Verre": 180, "Brique": 100}
    cout = surface * nb_etages * prix_m2[materiau]
    tva = cout * 0.20
    total = cout + tva
    st.subheader("Devis estimatif")
    col1, col2 = st.columns(2)
    with col1: st.metric("Total HT", f"{cout:,.2f} Euro")
    with col2: st.metric("TVA 20%", f"{tva:,.2f} Euro")
    st.metric("Total TTC", f"{total:,.2f} Euro")
    suggestions = ""
    if type_batiment == "Residentiel":
        suggestions = "- Isolation thermique renforcee (RT2020)\n- Ventilation double flux\n- Menuiseries haute performance\n- Plancher chauffant recommande"
    elif type_batiment == "Commercial":
        suggestions = "- Systeme de climatisation centrale\n- Eclairage LED avec detection presence\n- Acces PMR obligatoire\n- Sprinklers securite incendie"
    elif type_batiment == "Industriel":
        suggestions = "- Chape industrielle renforcee\n- Pont roulant a prevoir\n- Hauteur sous plafond minimale 8m\n- Ventilation haute capacite"
    else:
        suggestions = "- Accessibilite PMR complete\n- Signaletique conforme\n- Isolation acoustique renforcee\n- Materiaux ignifuges"
    normes = ""
    if materiau == "Beton":
        normes = "EUROCODE 2 - Calcul des structures en beton"
    elif materiau == "Acier":
        normes = "EUROCODE 3 - Structures metalliques"
    elif materiau == "Bois":
        normes = "EUROCODE 5 - Structures en bois"
    else:
        normes = "EUROCODE 6 - Structures en maconnerie"
    rapport = f"""
RAPPORT TECHNIQUE ARCHITECTURAL
========================================
Projet: {nom_projet}
Date: {datetime.now().strftime('%d/%m/%Y')}
Type: {type_batiment}
Surface: {surface} m2
Etages: {nb_etages}
Materiau: {materiau}
----------------------------------------
DEVIS ESTIMATIF:
Total TTC: {total:,.2f} Euro
----------------------------------------
SUGGESTIONS TECHNIQUES:
{suggestions}
----------------------------------------
NORMES APPLICABLES:
{normes}
EUROCODE 8 - Conception parasismique
RT2020 - Reglementation thermique
========================================
Cabinet d'architecture
"""
    st.subheader("Rapport technique genere")
    st.text_area("Contenu du rapport", rapport, height=400)
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle('CustomTitle', parent=styles['Heading1'], fontSize=14, spaceAfter=20)
    story = []
    for line in rapport.split('\n'):
        if line.strip():
            if '=' in line:
                story.append(Spacer(1, 6))
            else:
                story.append(Paragraph(line, styles['Normal']))
    doc.build(story)
    buffer.seek(0)
    st.download_button("Telecharger en PDF", buffer, file_name=f"Rapport_{nom_projet}.pdf", mime="application/pdf")
    st.download_button("Telecharger en TXT", rapport, file_name=f"Rapport_{nom_projet}.txt")
    st.success("Rapport genere en PDF et TXT !")