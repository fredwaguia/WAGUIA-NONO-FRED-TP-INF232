"""
database.py — Gestion de la base de données SQLite.
Module responsable de la persistance des données collectées.
Auteur : TP INF 232
"""

import sqlite3
import pandas as pd
import os

# Chemin vers la base de données SQLite
DB_PATH = os.path.join(os.path.dirname(__file__), "data", "ventes.db")


def init_db() -> None:
    """
    Initialise la base de données et crée la table 'ventes'
    si elle n'existe pas encore.
    """
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    try:
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS ventes (
                    id              INTEGER PRIMARY KEY AUTOINCREMENT,
                    date_saisie     TEXT    NOT NULL DEFAULT (date('now')),
                    nom_client      TEXT    NOT NULL,
                    age_client      INTEGER NOT NULL,
                    categorie       TEXT    NOT NULL,
                    produit         TEXT    NOT NULL,
                    budget          REAL    NOT NULL,
                    montant_achat   REAL    NOT NULL,
                    satisfaction    INTEGER NOT NULL,
                    mode_paiement   TEXT    NOT NULL,
                    region          TEXT    NOT NULL,
                    commentaire     TEXT
                )
            """)
            conn.commit()
    except sqlite3.Error as e:
        raise RuntimeError(f"Erreur d'initialisation de la base de données : {e}")


def inserer_vente(donnees: dict) -> bool:
    """
    Insère une nouvelle vente dans la base de données.

    Args:
        donnees (dict): Dictionnaire contenant les champs de la vente.

    Returns:
        bool: True si l'insertion a réussi, False sinon.
    """
    try:
        with sqlite3.connect(DB_PATH) as conn:
            conn.execute("""
                INSERT INTO ventes
                    (nom_client, age_client, categorie, produit, budget,
                     montant_achat, satisfaction, mode_paiement, region, commentaire)
                VALUES
                    (:nom_client, :age_client, :categorie, :produit, :budget,
                     :montant_achat, :satisfaction, :mode_paiement, :region, :commentaire)
            """, donnees)
            conn.commit()
        return True
    except sqlite3.Error as e:
        raise RuntimeError(f"Erreur lors de l'insertion : {e}")


def charger_donnees() -> pd.DataFrame:
    """
    Charge toutes les ventes depuis la base de données.

    Returns:
        pd.DataFrame: DataFrame contenant toutes les ventes enregistrées.
    """
    try:
        with sqlite3.connect(DB_PATH) as conn:
            df = pd.read_sql_query("SELECT * FROM ventes ORDER BY id DESC", conn)
        return df
    except sqlite3.Error as e:
        raise RuntimeError(f"Erreur lors du chargement des données : {e}")


def compter_ventes() -> int:
    """
    Retourne le nombre total de ventes enregistrées.

    Returns:
        int: Nombre d'enregistrements dans la table 'ventes'.
    """
    try:
        with sqlite3.connect(DB_PATH) as conn:
            result = conn.execute("SELECT COUNT(*) FROM ventes").fetchone()
        return result[0] if result else 0
    except sqlite3.Error as e:
        return 0
