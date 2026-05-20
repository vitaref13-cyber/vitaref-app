import streamlit as st

# Configuration de la page
st.set_page_config(page_title="VITA REF - Ton Bilan Vitalité", page_icon="🚀", layout="centered")

# --- STYLE PERSONNALISÉ (Couleurs Vert & Or) ---
st.markdown("""
    <style>
    .main { background-color: #f5f7f5; }
    h1, h2, h3 { color: #1e3d2b; }
    .stButton>button { 
        background-color: #1e3d2b; 
        color: white; 
        border-radius: 20px; 
        border: 2px solid #b89b5e;
    }
    .result-box {
        background-color: white;
        padding: 20px;
        border-radius: 15px;
        border-left: 5px solid #b89b5e;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- EN-TÊTE ---
# Note : Remplace l'URL par l'image de ta bannière une fois hébergée
st.image("https://images.unsplash.com/photo-1517836357463-d25dfeac3438?auto=format&fit=crop&q=80&w=1600&h=400", use_column_width=True)
st.title("Prêt(e) pour le meilleur choix de ta vie ? 💥🚀")
st.write("Une véritable aventure humaine pour vivre une vie plus saine.")

# --- FORMULAIRE ---
with st.form("bilan_form"):
    st.subheader("👤 Faisons connaissance")
    col1, col2 = st.columns(2)
    with col1:
        prenom = st.text_input("Prénom")
    with col2:
        nom = st.text_input("Nom")
    
    email = st.text_input("Email")
    telephone = st.text_input("Téléphone")
    
    st.divider()
    
    st.subheader("⚡ Ton état de forme")
    poids = st.number_input("Ton poids actuel (kg)", min_value=30, max_value=200, value=70)
    energie = st.select_slider(
        "Comment évalues-tu ton niveau d'énergie ?",
        options=["Épuisé(e) 🔴", "Fatigue (15h) 🟡", "Au top ! 🟢"]
    )
    
    objectif = st.selectbox(
        "Quel est ton objectif prioritaire ? ✨",
        ["Perte de poids 📉", "Stabilisation ⚖️", "Prise de masse 🏋️‍♀️", "Éclat de la peau / Vitalité 🌟"]
    )
    
    interet_revenus = st.radio(
        "Serais-tu intéressé(e) par générer un complément de revenus en aidant les autres ? 💸",
        ["Oui, l'idée de 'Team Member' m'intrigue !", "Non, je reste focus sur mon bien-être."]
    )
    
    submitted = st.form_submit_button("VOIR MON BILAN VITA REF")

# --- TABLEAU DE BORD (S'affiche après soumission) ---
if submitted:
    st.balloons()
    st.success(f"Merci {prenom} ! Voici tes premiers conseils personnalisés :")
    
    # 💧 Calcul Hydratation (Principe Ebook : 1L pour 30kg)
    besoin_eau = round(poids / 30, 1)
    
    st.markdown(f"""
    <div class="result-box">
        <h3>💧 Ton Objectif Hydratation</h3>
        <p>Selon ton poids de <b>{poids} kg</b>, ton corps a besoin de boire minimum <b>{besoin_eau} Litres</b> d'eau par jour.</p>
        <p><i>Astuce VITA REF : Une bonne hydratation évite les migraines et la sécheresse cutanée.</i></p>
    </div>
    """, unsafe_allow_html=True)
    
    # 🍽️ Conseil Assiette (Règle 80/20)
    st.markdown(f"""
    <div class="result-box">
        <h3>🍽️ Ton Équilibre Nutritionnel</h3>
        <p>Pour ton objectif de <b>{objectif}</b>, vise l'assiette idéale :</p>
        <ul>
            <li><b>1/2</b> de l'assiette en Légumes</li>
            <li><b>1/4</b> en Protéines</li>
            <li><b>1/4</b> en Féculents complets</li>
        </ul>
        <p>Applique la règle du <b>80/20</b> : 80% de nutrition saine et 20% de plaisir !</p>
    </div>
    """, unsafe_allow_html=True)

    # 📞 Appel à l'action
    st.info("📊 **Prochaine étape :** Je t'ai envoyé un message pour planifier ton **Body Scan offert** (Plan-de-Cuques ou en ligne) !")
