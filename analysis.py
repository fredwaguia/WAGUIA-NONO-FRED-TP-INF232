"""
analysis.py — Module d'analyse descriptive et de visualisation.
Génère toutes les statistiques et graphiques Plotly du tableau de bord.
Auteur : TP INF 232
"""

import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots


# ─────────────────────────────────────────────
#  Statistiques descriptives générales
# ─────────────────────────────────────────────

def stats_descriptives(df: pd.DataFrame) -> dict:
    """
    Calcule les statistiques descriptives clés sur les montants d'achat.

    Args:
        df (pd.DataFrame): Données de ventes.

    Returns:
        dict: Dictionnaire avec moyenne, médiane, écart-type, min, max.
    """
    if df.empty:
        return {}

    col = "montant_achat"
    return {
        "Total enregistrements": len(df),
        "Chiffre d'affaires total (FCFA)": df[col].sum(),
        "Montant moyen (FCFA)": df[col].mean(),
        "Médiane (FCFA)": df[col].median(),
        "Écart-type": df[col].std(),
        "Minimum (FCFA)": df[col].min(),
        "Maximum (FCFA)": df[col].max(),
        "Satisfaction moyenne (/5)": df["satisfaction"].mean(),
    }


# ─────────────────────────────────────────────
#  Graphique 1 : Répartition des ventes par catégorie (Pie chart)
# ─────────────────────────────────────────────

def pie_categorie(df: pd.DataFrame) -> go.Figure:
    """
    Génère un pie chart de la répartition des ventes par catégorie.

    Args:
        df (pd.DataFrame): Données de ventes.

    Returns:
        go.Figure: Figure Plotly.
    """
    if df.empty:
        return go.Figure()

    ventes_cat = (
        df.groupby("categorie")["montant_achat"]
        .sum()
        .reset_index()
        .rename(columns={"montant_achat": "Total"})
    )

    fig = px.pie(
        ventes_cat,
        names="categorie",
        values="Total",
        title="📦 Répartition du CA par Catégorie",
        hole=0.45,
        color_discrete_sequence=px.colors.sequential.Blues_r,
    )
    fig.update_traces(textposition="inside", textinfo="percent+label")
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#FAFAFA",
        legend=dict(orientation="h", yanchor="bottom", y=-0.2),
    )
    return fig


# ─────────────────────────────────────────────
#  Graphique 2 : Distribution des budgets (Histogramme)
# ─────────────────────────────────────────────

def histogramme_budgets(df: pd.DataFrame) -> go.Figure:
    """
    Génère un histogramme de la distribution des budgets clients.

    Args:
        df (pd.DataFrame): Données de ventes.

    Returns:
        go.Figure: Figure Plotly.
    """
    if df.empty:
        return go.Figure()

    fig = px.histogram(
        df,
        x="budget",
        nbins=20,
        title="💰 Distribution des Budgets Clients (FCFA)",
        color_discrete_sequence=["#4F8BF9"],
        opacity=0.85,
        marginal="box",
    )
    fig.update_layout(
        xaxis_title="Budget (FCFA)",
        yaxis_title="Nombre de clients",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#FAFAFA",
        bargap=0.05,
    )
    return fig


# ─────────────────────────────────────────────
#  Graphique 3 : Matrice de corrélation
# ─────────────────────────────────────────────

def matrice_correlation(df: pd.DataFrame) -> go.Figure:
    """
    Génère une heatmap de corrélation entre les variables numériques.
    Prépare le terrain pour les futures analyses de régression/classification.

    Args:
        df (pd.DataFrame): Données de ventes.

    Returns:
        go.Figure: Figure Plotly.
    """
    if df.empty or len(df) < 3:
        return go.Figure()

    cols_num = ["age_client", "budget", "montant_achat", "satisfaction"]
    df_num = df[cols_num].dropna()

    if df_num.empty:
        return go.Figure()

    corr = df_num.corr().round(2)

    labels = {
        "age_client": "Âge",
        "budget": "Budget",
        "montant_achat": "Montant achat",
        "satisfaction": "Satisfaction",
    }
    corr.index = [labels[c] for c in corr.index]
    corr.columns = [labels[c] for c in corr.columns]

    fig = go.Figure(
        data=go.Heatmap(
            z=corr.values,
            x=corr.columns.tolist(),
            y=corr.index.tolist(),
            colorscale="RdBu",
            zmid=0,
            text=corr.values,
            texttemplate="%{text}",
            showscale=True,
        )
    )
    fig.update_layout(
        title="🔗 Matrice de Corrélation (Variables Numériques)",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#FAFAFA",
    )
    return fig


# ─────────────────────────────────────────────
#  Graphique 4 : Satisfaction moyenne par catégorie (Bar chart)
# ─────────────────────────────────────────────

def bar_satisfaction(df: pd.DataFrame) -> go.Figure:
    """
    Génère un bar chart de la satisfaction moyenne par catégorie de produit.

    Args:
        df (pd.DataFrame): Données de ventes.

    Returns:
        go.Figure: Figure Plotly.
    """
    if df.empty:
        return go.Figure()

    sat_cat = (
        df.groupby("categorie")["satisfaction"]
        .mean()
        .round(2)
        .reset_index()
        .sort_values("satisfaction", ascending=False)
    )

    fig = px.bar(
        sat_cat,
        x="categorie",
        y="satisfaction",
        title="⭐ Satisfaction Moyenne par Catégorie",
        color="satisfaction",
        color_continuous_scale="Blues",
        text="satisfaction",
    )
    fig.update_traces(texttemplate="%{text}/5", textposition="outside")
    fig.update_layout(
        xaxis_title="Catégorie",
        yaxis_title="Satisfaction (/5)",
        yaxis_range=[0, 5.5],
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#FAFAFA",
        coloraxis_showscale=False,
    )
    return fig


# ─────────────────────────────────────────────
#  Graphique 5 : Scatter — Budget vs Montant achat
# ─────────────────────────────────────────────

def scatter_budget_achat(df: pd.DataFrame) -> go.Figure:
    """
    Génère un scatter plot Budget vs Montant d'achat coloré par catégorie.
    Utile pour visualiser les futurs axes de régression linéaire.

    Args:
        df (pd.DataFrame): Données de ventes.

    Returns:
        go.Figure: Figure Plotly.
    """
    if df.empty or len(df) < 2:
        return go.Figure()

    fig = px.scatter(
        df,
        x="budget",
        y="montant_achat",
        color="categorie",
        size="satisfaction",
        hover_data=["nom_client", "produit", "region"],
        title="📈 Budget vs Montant d'Achat (par Catégorie)",
        trendline="ols",
        trendline_scope="overall",
    )
    fig.update_layout(
        xaxis_title="Budget déclaré (FCFA)",
        yaxis_title="Montant réel d'achat (FCFA)",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="#FAFAFA",
        legend=dict(orientation="h", yanchor="bottom", y=-0.3),
    )
    return fig
