# TechRetail Analytics — TP INF 232

## Structure du projet

```
TP_INF232/
├── app.py               # Application Streamlit principale
├── database.py          # Gestion SQLite (persistance des données)
├── analysis.py          # Statistiques et visualisations Plotly
├── requirements.txt     # Dépendances Python
├── .streamlit/
│   └── config.toml      # Thème visuel sombre
└── data/
    └── ventes.db        # Base de données SQLite (auto-créée)
```

## Lancement local

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Déploiement Streamlit Community Cloud

1. Pusher ce dossier sur GitHub (repo public ou privé)
2. Aller sur https://share.streamlit.io
3. Sélectionner le repo → branche `main` → fichier `app.py`
4. Cliquer sur **Deploy**
