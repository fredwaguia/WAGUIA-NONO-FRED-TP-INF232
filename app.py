"""
app.py — Application principale Streamlit.
Tableau de bord de collecte et d'analyse descriptive des ventes
d'accessoires électroniques et d'électroménager.
Auteur : TP INF 232 — INF 232 EC2 : Analyse de données
"""

import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

import database as db
import analysis as an

# ─────────────────────────────────────────────
#  Configuration de la page
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="TechRetail Analytics — TP INF 232",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
#  Injection CSS personnalisée
# ─────────────────────────────────────────────
st.markdown("""
<style>
    /* En-tête principal */
    .hero-title {
        font-size: 2.6rem;
        font-weight: 800;
        background: linear-gradient(90deg, #4F8BF9, #A78BFA);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }
    .hero-subtitle {
        font-size: 1.05rem;
        color: #9CA3AF;
        margin-bottom: 1.5rem;
    }

    /* Cartes KPI */
    .kpi-card {
        background: #1C1F2E;
        border-radius: 12px;
        padding: 1.2rem 1.5rem;
        border-left: 4px solid #4F8BF9;
        margin-bottom: 0.5rem;
    }
    .kpi-label { font-size: 0.82rem; color: #9CA3AF; margin: 0; }
    .kpi-value { font-size: 1.8rem; font-weight: 700; color: #FAFAFA; margin: 0; }

    /* Badges de section */
    .section-badge {
        display: inline-block;
        background: rgba(79,139,249,0.15);
        color: #4F8BF9;
        border-radius: 20px;
        padding: 0.25rem 0.9rem;
        font-size: 0.8rem;
        font-weight: 600;
        margin-bottom: 0.8rem;
        border: 1px solid rgba(79,139,249,0.3);
    }

    /* Séparateur */
    hr { border-color: rgba(255,255,255,0.07); }

    /* Masquer le menu Streamlit */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  Initialisation de la base de données
# ─────────────────────────────────────────────
try:
    db.init_db()
except RuntimeError as e:
    st.error(f"❌ Impossible d'initialiser la base de données : {e}")
    st.stop()

# ─────────────────────────────────────────────
#  Données référentielles
# ─────────────────────────────────────────────
CATEGORIES = {
    "Téléphonie & Accessoires": [
        "Smartphone", "Écouteurs sans-fil", "Chargeur rapide",
        "Câble USB-C", "Coque de protection", "Montre connectée",
    ],
    "Électroménager Cuisine": [
        "Micro-ondes", "Blender", "Cafetière", "Grille-pain",
        "Friteuse à air", "Robot culinaire",
    ],
    "Informatique": [
        "Ordinateur portable", "Clé USB", "Disque dur externe",
        "Webcam HD", "Clavier sans-fil", "Souris ergonomique",
    ],
    "Audiovisuel & Divertissement": [
        "Télévision LED", "Sound bar", "Décodeur TV", "Console de jeux",
        "Projecteur portable", "Câble HDMI",
    ],
    "Électroménager Maison": [
        "Aspirateur", "Fer à repasser", "Ventilateur", "Climatiseur",
        "Machine à laver", "Réfrigérateur",
    ],
}

REGIONS = [
    "Abidjan", "Bouaké", "Yamoussoukro", "San-Pédro",
    "Daloa", "Korhogo", "Man", "Autre",
]

MODES_PAIEMENT = [
    "Espèces", "Mobile Money (Wave)", "Mobile Money (Orange Money)",
    "Carte bancaire", "Virement", "Crédit boutique",
]

# ─────────────────────────────────────────────
#  En-tête principal
# ─────────────────────────────────────────────
st.markdown(
    '<p class="hero-title">📊 TechRetail Analytics</p>'
    '<p class="hero-subtitle">'
    'Plateforme interne de collecte et d\'analyse descriptive des ventes — '
    'Accessoires Électroniques &amp; Électroménager'
    '</p>',
    unsafe_allow_html=True,
)
st.markdown("---")

# ─────────────────────────────────────────────
#  Sidebar — Navigation
# ─────────────────────────────────────────────
with st.sidebar:
    st.image(
        "https://img.icons8.com/fluency/96/analytics.png",
        width=80,
    )
    st.markdown("## Navigation")
    page = st.radio(
        "Aller à :",
        ["🏠 Accueil & KPI", "📝 Saisie des Ventes", "📈 Tableau de Bord", "📋 Données Brutes"],
        label_visibility="collapsed",
    )
    st.markdown("---")
    nb = db.compter_ventes()
    st.metric("Enregistrements totaux", nb)
    st.caption(f"Dernière mise à jour : {datetime.now().strftime('%d/%m/%Y %H:%M')}")

# ─────────────────────────────────────────────
#  Chargement des données
# ─────────────────────────────────────────────
@st.cache_data(ttl=30)
def get_data() -> pd.DataFrame:
    """Charge les données depuis SQLite avec cache de 30 secondes."""
    try:
        return db.charger_donnees()
    except RuntimeError as e:
        st.error(f"Erreur de chargement : {e}")
        return pd.DataFrame()


# ════════════════════════════════════════════════════════════
#  PAGE 1 : Accueil & KPI
# ════════════════════════════════════════════════════════════
if page == "🏠 Accueil & KPI":
    st.markdown('<span class="section-badge">VUE D\'ENSEMBLE</span>', unsafe_allow_html=True)
    st.subheader("Tableau de Bord Exécutif")

    df = get_data()
    stats = an.stats_descriptives(df)

    if not stats:
        st.info(
            "🚀 **Aucune donnée disponible.** "
            "Commencez par saisir des ventes via l'onglet **📝 Saisie des Ventes**.",
        )
    else:
        # KPIs principaux
        col1, col2, col3, col4 = st.columns(4)
        kpis = [
            (col1, "Total Enregistrements", int(stats.get("Total enregistrements", 0)), ""),
            (col2, "Chiffre d'Affaires (FCFA)", f"{stats.get('Chiffre d\'affaires total (FCFA)', 0):,.0f}", ""),
            (col3, "Panier Moyen (FCFA)", f"{stats.get('Montant moyen (FCFA)', 0):,.0f}", ""),
            (col4, "Satisfaction Moyenne", f"{stats.get('Satisfaction moyenne (/5)', 0):.2f}/5", ""),
        ]
        for col, label, value, _ in kpis:
            with col:
                st.markdown(
                    f'<div class="kpi-card">'
                    f'<p class="kpi-label">{label}</p>'
                    f'<p class="kpi-value">{value}</p>'
                    f'</div>',
                    unsafe_allow_html=True,
                )

        st.markdown("---")

        # Mini-graphiques d'aperçu
        col_a, col_b = st.columns(2)
        with col_a:
            st.plotly_chart(an.pie_categorie(df), use_container_width=True)
        with col_b:
            st.plotly_chart(an.bar_satisfaction(df), use_container_width=True)


# ════════════════════════════════════════════════════════════
#  PAGE 2 : Formulaire de Saisie
# ════════════════════════════════════════════════════════════
elif page == "📝 Saisie des Ventes":
    st.markdown('<span class="section-badge">COLLECTE DE DONNÉES</span>', unsafe_allow_html=True)
    st.subheader("📝 Enregistrement d'une Nouvelle Vente")
    st.caption(
        "Remplissez tous les champs marqués d'un \\* puis cliquez sur **Valider**. "
        "Les données sont enregistrées de façon persistante."
    )

    with st.form("form_vente", clear_on_submit=True):
        st.markdown("#### 👤 Informations Client")
        c1, c2 = st.columns(2)
        with c1:
            nom_client = st.text_input("Nom / Prénom du client *", placeholder="Ex : Kouamé Jean")
        with c2:
            age_client = st.number_input(
                "Âge du client *", min_value=1, max_value=120, value=30, step=1
            )

        region = st.selectbox("Région / Ville *", REGIONS)

        st.markdown("#### 🛒 Détails de la Vente")
        c3, c4 = st.columns(2)
        with c3:
            categorie = st.selectbox("Catégorie de produit *", list(CATEGORIES.keys()))
        with c4:
            produit = st.selectbox(
                "Produit *",
                CATEGORIES[categorie],
            )

        c5, c6 = st.columns(2)
        with c5:
            budget = st.number_input(
                "Budget déclaré par le client (FCFA) *",
                min_value=500, max_value=10_000_000, value=50_000, step=500,
            )
        with c6:
            montant_achat = st.number_input(
                "Montant réel de la vente (FCFA) *",
                min_value=500, max_value=10_000_000, value=45_000, step=500,
            )

        mode_paiement = st.selectbox("Mode de paiement *", MODES_PAIEMENT)

        st.markdown("#### ⭐ Retour Client")
        satisfaction = st.slider(
            "Niveau de satisfaction (1 = Très insatisfait, 5 = Très satisfait) *",
            min_value=1, max_value=5, value=4,
        )
        commentaire = st.text_area(
            "Commentaire libre (optionnel)",
            placeholder="Ex : Livraison rapide, produit conforme à la description...",
            max_chars=500,
        )

        st.markdown("---")
        soumis = st.form_submit_button("✅ Valider et Enregistrer", use_container_width=True)

    if soumis:
        # ── Validation stricte ──────────────────────────────
        erreurs = []

        if not nom_client.strip():
            erreurs.append("Le **nom du client** est obligatoire.")
        elif len(nom_client.strip()) < 3:
            erreurs.append("Le **nom du client** doit contenir au moins 3 caractères.")

        if age_client < 10 or age_client > 100:
            erreurs.append("L'**âge** doit être compris entre 10 et 100 ans.")

        if budget <= 0:
            erreurs.append("Le **budget** doit être strictement positif.")

        if montant_achat <= 0:
            erreurs.append("Le **montant d'achat** doit être strictement positif.")

        if montant_achat > budget * 3:
            erreurs.append(
                "Le **montant d'achat** ne peut pas dépasser 3× le budget déclaré "
                "(vérifiez les valeurs saisies)."
            )

        if erreurs:
            for err in erreurs:
                st.error(f"⚠️ {err}")
        else:
            donnees = {
                "nom_client": nom_client.strip().title(),
                "age_client": int(age_client),
                "categorie": categorie,
                "produit": produit,
                "budget": float(budget),
                "montant_achat": float(montant_achat),
                "satisfaction": int(satisfaction),
                "mode_paiement": mode_paiement,
                "region": region,
                "commentaire": commentaire.strip() if commentaire else "",
            }
            try:
                db.inserer_vente(donnees)
                st.success(
                    f"✅ Vente enregistrée avec succès pour **{donnees['nom_client']}** ! "
                    f"({donnees['produit']} — {donnees['montant_achat']:,.0f} FCFA)"
                )
                # Invalide le cache pour refléter les nouvelles données
                get_data.clear()
            except RuntimeError as e:
                st.error(f"❌ Erreur d'enregistrement : {e}")


# ════════════════════════════════════════════════════════════
#  PAGE 3 : Tableau de Bord Analytique
# ════════════════════════════════════════════════════════════
elif page == "📈 Tableau de Bord":
    st.markdown('<span class="section-badge">ANALYSE DESCRIPTIVE</span>', unsafe_allow_html=True)
    st.subheader("📈 Tableau de Bord Analytique")

    df = get_data()

    if df.empty:
        st.warning("Aucune donnée disponible. Veuillez d'abord saisir des ventes.")
        st.stop()

    # ── Filtres ──────────────────────────────────────────
    with st.expander("🎛️ Filtres", expanded=False):
        col_f1, col_f2, col_f3 = st.columns(3)
        with col_f1:
            cats_sel = st.multiselect(
                "Catégories", df["categorie"].unique().tolist(),
                default=df["categorie"].unique().tolist(),
            )
        with col_f2:
            regions_sel = st.multiselect(
                "Régions", df["region"].unique().tolist(),
                default=df["region"].unique().tolist(),
            )
        with col_f3:
            sat_min, sat_max = st.slider(
                "Satisfaction", min_value=1, max_value=5, value=(1, 5)
            )

    # Application des filtres
    mask = (
        df["categorie"].isin(cats_sel)
        & df["region"].isin(regions_sel)
        & df["satisfaction"].between(sat_min, sat_max)
    )
    df_filtre = df[mask]

    if df_filtre.empty:
        st.warning("Aucune donnée ne correspond aux filtres sélectionnés.")
        st.stop()

    # ── Statistiques descriptives ─────────────────────────
    st.markdown("#### 📊 Statistiques Descriptives")
    stats = an.stats_descriptives(df_filtre)
    cols_s = st.columns(4)
    metriques = [
        ("Total enregistrements", "📁", ""),
        ("Chiffre d'affaires total (FCFA)", "💵", "FCFA"),
        ("Montant moyen (FCFA)", "📊", "FCFA"),
        ("Satisfaction moyenne (/5)", "⭐", "/5"),
    ]
    for i, (cle, emoji, unite) in enumerate(metriques):
        val = stats.get(cle, 0)
        if isinstance(val, float):
            affichage = f"{val:,.2f} {unite}".strip()
        else:
            affichage = f"{val:,} {unite}".strip()
        cols_s[i].metric(label=f"{emoji} {cle}", value=affichage)

    st.markdown("---")

    # ── Graphiques principaux ─────────────────────────────
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "🥧 Catégories",
        "💰 Budgets",
        "🔗 Corrélations",
        "⭐ Satisfaction",
        "📈 Régression",
    ])

    with tab1:
        st.plotly_chart(an.pie_categorie(df_filtre), use_container_width=True)

    with tab2:
        st.plotly_chart(an.histogramme_budgets(df_filtre), use_container_width=True)

    with tab3:
        if len(df_filtre) < 3:
            st.info("La matrice de corrélation nécessite au moins 3 enregistrements.")
        else:
            st.plotly_chart(an.matrice_correlation(df_filtre), use_container_width=True)
            st.caption(
                "📌 La matrice de corrélation mesure les relations linéaires entre variables "
                "numériques (−1 : corrélation négative parfaite, +1 : positive parfaite). "
                "Elle constitue le socle des futures analyses par **régression linéaire** et "
                "**classification** abordées dans le cours INF 232."
            )

    with tab4:
        st.plotly_chart(an.bar_satisfaction(df_filtre), use_container_width=True)

    with tab5:
        if len(df_filtre) < 2:
            st.info("Le graphique de régression nécessite au moins 2 enregistrements.")
        else:
            st.plotly_chart(an.scatter_budget_achat(df_filtre), use_container_width=True)
            st.caption(
                "📌 La droite de tendance (OLS) préfigure la **régression linéaire simple** "
                "entre le budget déclaré et le montant d'achat réel."
            )

    # ── Tableau des statistiques complètes ───────────────
    with st.expander("🔢 Statistiques complètes (toutes variables numériques)"):
        num_cols = ["age_client", "budget", "montant_achat", "satisfaction"]
        st.dataframe(
            df_filtre[num_cols].describe().round(2).rename(columns={
                "age_client": "Âge",
                "budget": "Budget",
                "montant_achat": "Montant Achat",
                "satisfaction": "Satisfaction",
            }),
            use_container_width=True,
        )


# ════════════════════════════════════════════════════════════
#  PAGE 4 : Données Brutes
# ════════════════════════════════════════════════════════════
elif page == "📋 Données Brutes":
    st.markdown('<span class="section-badge">DONNÉES BRUTES</span>', unsafe_allow_html=True)
    st.subheader("📋 Consultation et Export des Données")

    df = get_data()

    if df.empty:
        st.info("Aucune donnée disponible pour le moment.")
    else:
        # Recherche rapide
        recherche = st.text_input("🔍 Rechercher (nom, produit, région…)", "")
        if recherche:
            mask_r = df.apply(
                lambda row: recherche.lower() in row.astype(str).str.lower().str.cat(sep=" "),
                axis=1,
            )
            df_affiche = df[mask_r]
        else:
            df_affiche = df

        st.caption(f"{len(df_affiche)} enregistrement(s) affiché(s) sur {len(df)} total.")
        st.dataframe(df_affiche, use_container_width=True, height=420)

        # Export CSV
        csv = df_affiche.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Télécharger en CSV",
            data=csv,
            file_name=f"ventes_techretail_{datetime.now().strftime('%Y%m%d_%H%M')}.csv",
            mime="text/csv",
            use_container_width=True,
        )
