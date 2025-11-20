import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from scipy.stats import chi2_contingency
from statsmodels.stats.proportion import proportions_ztest

# --- CONFIGURATION ---
st.set_page_config(
    page_title="A/B Testing • Portfolio Harry Tegué",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- STYLES GLOBAUX ---
st.markdown("""
<style>

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

footer {
    visibility: hidden;
}

#MainMenu {visibility: hidden;}
header {visibility: hidden;}

.footer {
    position: fixed;
    left: 0;
    bottom: 0;
    width: 100%;
    background-color: #0E1117;
    color: #A8A8A8;
    text-align: center;
    padding: 8px;
    font-size: 14px;
    border-top: 1px solid #333;
}

.section-title {
    font-size: 26px;
    font-weight: 700;
    color: #00B4D8;
}

.kpi {
    background-color: #111418;
    padding: 20px;
    border-radius: 12px;
    text-align: center;
    border: 1px solid #333;
}

[data-testid="stMetricValue"] {
    font-size: 26px !important;
    color: #00B4D8;
}

</style>
""", unsafe_allow_html=True)

# --- HEADER ---
st.markdown("<h1 style='text-align:center; color:white;'> A/B Testing Data Experience</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center; color:#A8A8A8;'>Application portfolio interactive – Harry Tegué</p>", unsafe_allow_html=True)

st.markdown("---")

# --- TABS ---
tab1, tab2 = st.tabs(["Dataset de base", " Analyse interactive"])

# --------------------------------------------------------------------
# TAB 1 : DATASET DE BASE
# --------------------------------------------------------------------
with tab1:
    st.markdown("<p class='section-title'> Dataset de base</p>", unsafe_allow_html=True)

    try:
        df = pd.read_csv("data/raw/ab_testing_raw.csv")
    except:
        st.error("⚠ Fichier manquant : place `ab_testing_clean.csv` dans data/processed/")
        st.stop()

    df["converted_label"] = df["converted"].map({0: "Non converti", 1: "Converti"})

    # --- KPI ---
    col1, col2, col3 = st.columns(3)
    col1.metric("Utilisateurs", f"{len(df):,}")
    col2.metric("Taux global", f"{df['converted'].mean()*100:.2f}%")
    col3.metric("Groupes", df["group"].nunique())

    # --- DONUT ---
    st.markdown("### Répartition des conversions")
    fig_donut = px.pie(df, names="converted_label", hole=0.48,
                       color="converted_label",
                       color_discrete_map={"Converti": "#00B4D8", "Non converti": "#FF6B6B"})
    st.plotly_chart(fig_donut, use_container_width=True)

    # --- BAR ---
    st.markdown("### Taux de conversion par groupe")
    conv_group = df.groupby("group")["converted"].mean().reset_index()
    fig_bar = px.bar(conv_group, x="group", y="converted", text="converted",
                     color="group",
                     color_discrete_sequence=["#00B4D8", "#FF6B6B"])
    fig_bar.update_traces(texttemplate='%{text:.2%}', textposition="outside")
    st.plotly_chart(fig_bar, use_container_width=True)

# --------------------------------------------------------------------
# TAB 2 : ANALYSE INTERACTIVE
# --------------------------------------------------------------------
with tab2:
    st.markdown("<p class='section-title'> Analyse interactive (Import CSV)</p>", unsafe_allow_html=True)

    uploaded_file = st.file_uploader("Importer un fichier CSV", type=["csv"])

    if uploaded_file:
        df_new = pd.read_csv(uploaded_file)

        st.sidebar.subheader("🔧 Paramètres")
        group_col = st.sidebar.selectbox("Colonne du groupe", df_new.columns)
        conv_col = st.sidebar.selectbox("Colonne de conversion", df_new.columns)

        df_new = df_new[[group_col, conv_col]].dropna()
        df_new[conv_col] = df_new[conv_col].astype(int)

        conv_rate = df_new.groupby(group_col)[conv_col].mean()
        diff = abs(conv_rate.iloc[0] - conv_rate.iloc[1]) * 100

        # KPI INTERACTIFS
        col1, col2, col3 = st.columns(3)
        col1.metric("📊 Taux Groupe 1", f"{conv_rate.iloc[0]*100:.2f}%")
        col2.metric("📊 Taux Groupe 2", f"{conv_rate.iloc[1]*100:.2f}%")
        col3.metric("Différence", f"{diff:.2f}%")

        # BAR INTERACTIF
        st.markdown("### 📈 Répartition des conversions")
        fig_bar2 = px.bar(df_new, x=group_col, y=conv_col, color=group_col)
        st.plotly_chart(fig_bar2, use_container_width=True)

        # TABLE DE CONTINGENCE
        contingency = pd.crosstab(df_new[group_col], df_new[conv_col])

        chi2, p, dof, expected = chi2_contingency(contingency)
        successes = df_new.groupby(group_col)[conv_col].sum()
        nobs = df_new[group_col].value_counts()
        z_stat, p_val = proportions_ztest(successes, nobs)

        col4, col5 = st.columns(2)
        col4.metric(" P-value Chi²", f"{p:.4f}")
        col5.metric(" P-value Z-test", f"{p_val:.4f}")

        st.markdown("### Interprétation")
        if p_val < 0.05:
            st.success(" Différence significative détectée (p < 0.05)")
        else:
            st.info(" Aucune différence significative (p ≥ 0.05)")

    else:
        st.info("↩Importez un fichier CSV pour commencer.")

# --------------------------------------------------------------------
# FOOTER
# --------------------------------------------------------------------
st.markdown("""
<div class="footer">
@copyright  <b>HARRY TEGUE</b> — Portfolio Data Science • 2025  
</div>
""", unsafe_allow_html=True)
