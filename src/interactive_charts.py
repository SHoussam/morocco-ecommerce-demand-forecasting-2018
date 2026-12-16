"""
Module de visualisation interactive (Plotly + Focus au clic) pour les notebooks.

Ce module sépare la logique HTML/CSS/JavaScript (stockée dans
`src/templates/focus_chart.html`) du code analytique Python du notebook
`notebooks/02_exploration.ipynb`.

Fonctions & constantes exportées :
    - PALETTE            : palette de couleurs cohérente sur tout le projet.
    - BASE_LAYOUT        : mise en page Plotly par défaut (responsive, police, marges).
    - MAROC_COORDS       : coordonnées GPS (lat, lon) des 21 villes marocaines du dataset.
    - prepare_focus_df() : normalise les noms de colonnes d'un DataFrame pour le panneau Focus.
    - render_focus_chart(): affiche une figure Plotly responsive avec panneau 'Focus & Détails'.
"""

from __future__ import annotations

import json
import uuid
from pathlib import Path
from typing import Any

import pandas as pd
import plotly.graph_objects as go
from IPython.display import HTML, display

# ---------------------------------------------------------------------------
# 1. Palette de couleurs & style global Plotly
# ---------------------------------------------------------------------------
PALETTE: dict[str, str] = {
    "cobalt": "#1E4D8C",        # Couleur principale (quantités, barres principales)
    "cobalt_light": "#6EA3DC",  # Série brute journalière (arrière-plan)
    "emerald": "#157A6E",       # Chiffre d'affaires & profits positifs
    "amber": "#B4690E",         # Tendance STL, catégorie Furniture, bandeau Ramadan
    "plum": "#6B3FA0",          # Résidus STL & modes de paiement
    "crimson": "#B83232",       # Courbe Pareto 80 %, pertes, lags significatifs
    "slate": "#334E68",         # Série observée STL
    "ink": "#0F1E2E",           # Texte principal
}

BASE_LAYOUT: dict[str, Any] = {
    "template": "plotly_white",
    "autosize": True,
    "paper_bgcolor": "rgba(0,0,0,0)",
    "plot_bgcolor": "rgba(0,0,0,0)",
    "font": {
        "family": "Plus Jakarta Sans, Inter, Segoe UI, system-ui, sans-serif",
        "size": 12,
        "color": PALETTE["ink"],
    },
    "hoverlabel": {
        "bgcolor": "#FFFFFF",
        "font_size": 12,
        "font_color": PALETTE["ink"],
        "bordercolor": "#C3D0DF",
    },
    "margin": {"l": 56, "r": 24, "t": 96, "b": 48},
}

# Coordonnées géographiques (latitude, longitude) des 21 villes du jeu de données
MAROC_COORDS: dict[str, tuple[float, float]] = {
    "Agadir": (30.4278, -9.5981),
    "Al Hoceima": (35.2517, -3.9372),
    "Berrechid": (33.2655, -7.5875),
    "Béni Mellal": (32.3373, -6.3498),
    "Casablanca": (33.5731, -7.5898),
    "Essaouira": (31.5085, -9.7595),
    "Fès": (34.0181, -5.0078),
    "Inezgane": (30.3558, -9.5364),
    "Kasba Tadla": (32.5978, -6.2685),
    "Khénifra": (32.9340, -5.6616),
    "Kénitra": (34.2610, -6.5802),
    "Marrakech": (31.6295, -7.9811),
    "Meknès": (33.8935, -5.5473),
    "Mohammedia": (33.6866, -7.3830),
    "Rabat": (34.0209, -6.8416),
    "Safi": (32.2994, -9.2372),
    "Salé": (34.0531, -6.7985),
    "Tanger": (35.7595, -5.8340),
    "Taza": (34.2133, -4.0103),
    "Tiznit": (29.6974, -9.7316),
    "Tétouan": (35.5889, -5.3626),
}

# Chemin vers le template HTML/CSS/JS séparé
TEMPLATE_PATH: Path = Path(__file__).resolve().parent / "templates" / "focus_chart.html"


# ---------------------------------------------------------------------------
# 2. Préparation des données pour le panneau Focus
# ---------------------------------------------------------------------------
def prepare_focus_df(df: pd.DataFrame) -> pd.DataFrame:
    """Renomme les colonnes avec espaces/tirets en attributs Python propres.

    Permet une itération rapide via `itertuples()` lors de la sérialisation JSON.
    """
    return df.rename(
        columns={
            "Order ID": "Order_ID",
            "Order Date": "Order_Date",
            "Sub-Category": "Sub_Category",
            "Total Sales": "Total_Sales",
            "Payment Mode": "Payment_Mode",
        }
    )


def _serialize_records(df_source: pd.DataFrame) -> str:
    """Convertit les lignes du DataFrame en JSON compact pour le filtrage côté client.

    Clés courtes utilisées dans focus_chart.html :
        id = Order ID, d = Date (YYYY-MM-DD), ci = Ville, st = Région,
        ca = Catégorie, sc = Sous-catégorie, q = Quantité, s = CA (MAD),
        p = Profit (MAD), pm = Mode de paiement.
    """
    df_norm = prepare_focus_df(df_source)
    records = [
        {
            "id": str(row.Order_ID),
            "d": pd.Timestamp(row.Order_Date).strftime("%Y-%m-%d"),
            "ci": str(row.City),
            "st": str(row.State),
            "ca": str(row.Category),
            "sc": str(row.Sub_Category),
            "q": int(row.Quantity),
            "s": round(float(row.Total_Sales), 2),
            "p": round(float(row.Profit), 2),
            "pm": str(row.Payment_Mode),
        }
        for row in df_norm.itertuples(index=False)
    ]
    return json.dumps(records, ensure_ascii=False, separators=(",", ":"))


# ---------------------------------------------------------------------------
# 3. Affichage d'un graphique Plotly responsive + panneau Focus au clic
# ---------------------------------------------------------------------------
def render_focus_chart(
    fig: go.Figure,
    df_source: pd.DataFrame | None = None,
    focus_mode: str = "none",
    hint: str = "Cliquez sur un élément du graphique pour focaliser et voir les commandes détaillées.",
    height: int = 460,
    extra_data: dict[str, Any] | None = None,
) -> None:
    """Rend une figure Plotly 100 % responsive avec panneau 'Focus & Détails' au clic.

    Paramètres
    ----------
    fig : plotly.graph_objects.Figure
        La figure Plotly à afficher.
    df_source : pandas.DataFrame | None
        Table des transactions utilisée pour alimenter le panneau Focus au clic.
    focus_mode : str
        Stratégie de filtrage déclenchée lors d'un clic sur le graphique :
        - 'date_auto'    : détecte jour (YYYY-MM-DD), semaine ('W:...') ou mois ('M:...').
        - 'weekday'      : filtre sur le jour de la semaine (Lundi..Dimanche).
        - 'sub_category' : filtre sur la sous-catégorie cliquée.
        - 'city'         : filtre sur la ville cliquée (barre ou bulle sur carte).
        - 'payment'      : filtre sur le mode de paiement cliqué.
        - 'lag'          : affiche l'interprétation SARIMA du lag ACF/PACF cliqué.
        - 'none'         : graphique responsive seul, sans panneau de détail.
    hint : str
        Texte affiché dans le bandeau d'aide au-dessus du graphique.
    height : int
        Hauteur du graphique en pixels.
    extra_data : dict | None
        Données supplémentaires passées au JS (ex. valeurs ACF, PACF et seuil 95 %).
    """
    # 1. Charger le template HTML/CSS/JS depuis src/templates/focus_chart.html
    template = TEMPLATE_PATH.read_text(encoding="utf-8")

    # 2. Forcer le mode responsive et le raffinement typographique/grille sur la figure
    fig.update_layout(
        autosize=True,
        height=height,
        title_font={"size": 15, "color": PALETTE["ink"]},
    )
    fig.update_xaxes(gridcolor="#ECF1F6", linecolor="#D8E2EC", tickfont={"color": "#486581", "size": 11.5})
    fig.update_yaxes(gridcolor="#ECF1F6", zerolinecolor="#CBD5E1", tickfont={"color": "#486581", "size": 11.5})

    # 3. Sérialiser la figure, les transactions et les métadonnées statistiques
    uid = f"plt_{uuid.uuid4().hex[:10]}"
    records_json = (
        _serialize_records(df_source)
        if df_source is not None and focus_mode not in ("none", "lag")
        else "[]"
    )
    extra_json = json.dumps(extra_data or {}, ensure_ascii=False, separators=(",", ":"))

    # 4. Injecter les valeurs dans le template HTML
    html = (
        template.replace("__UID__", uid)
        .replace("__HINT__", hint)
        .replace("__HEIGHT__", str(height))
        .replace("__FIG_JSON__", fig.to_json())
        .replace("__RECORDS_JSON__", records_json)
        .replace("__FOCUS_MODE__", focus_mode)
        .replace("__EXTRA_JSON__", extra_json)
    )

    # 5. Afficher le widget interactif dans la sortie de la cellule Jupyter
    display(HTML(html))
