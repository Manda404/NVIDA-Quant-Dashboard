from datetime import date

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import yfinance as yf

st.set_page_config(page_title="NVIDIA · Market Observatory", page_icon="◈", layout="wide")

# Le choix reste actif pendant la session, y compris lors des changements de filtres.
st.session_state.setdefault("light_theme", True)


def toggle_theme():
    st.session_state.light_theme = not st.session_state.light_theme


st.button(
    "☾ Passer au thème sombre" if st.session_state.light_theme else "☀ Passer au thème clair",
    key="theme_button", on_click=toggle_theme,
    help="Changer les couleurs de l'interface et des graphiques.",
)

LIGHT_COLORS = {
    "#182217": "#e5efdc", "#0b100f": "#f5f7f2", "#edf3ed": "#1d3025",
    "#101714": "#edf2e9", "#26332b": "#cbd8c8", "#2a362e": "#cbd8c8",
    "#a5d875": "#426b20", "#f1f5ef": "#182b20", "#94a59b": "#526459",
    "#425738": "#a8bd99", "#b8ed71": "#47751b", "#92a398": "#526459",
    "#1b261d": "#ffffff", "#121a16": "#edf3e7", "#2a392e": "#cbd8c8",
    "#a4b4a9": "#526459", "#d5f5a4": "#345d17", "#29372e": "#cbd8c8",
    "#91a397": "#526459", "#81968a": "#526459", "#131c17": "#ffffff",
    "#9db0a2": "#526459", "#24352a": "#e7efdf", "#25342b": "#e1e8dc",
    "#415447": "#a3b49e", "#8ea99a": "#5b7185", "#ee9c94": "#b34d48",
    "#f2e8c9": "#9b751e", "#7ea8b6": "#387a99", "#91bfa6": "#56866c",
}


def theme_color(value):
    return LIGHT_COLORS.get(value, value) if st.session_state.light_theme else value


css = """
<style>
.stApp {background: radial-gradient(ellipse at 85% 0%, #182217 0%, #0b100f 45%); color: #edf3ed;}
.block-container {max-width: 1580px; padding: 3rem 2.5rem 2rem;}
[data-testid="stHeader"] {background: transparent;}
[data-testid="stSidebar"] {background: #101714; border-right: 1px solid #26332b;}
.hero {display: flex; justify-content: space-between; align-items: center; gap: 24px;
 padding: 20px 0 28px; border-bottom: 1px solid #2a362e; margin-bottom: 24px;}
.brand-dot {color: #b8ed71;}
.eyebrow {font-size: 11px; letter-spacing: 3px; color: #a5d875; font-weight: 700; text-transform: uppercase;}
.hero h1 {font-size: clamp(32px, 4vw, 52px); letter-spacing: -2px; font-weight: 650;
 line-height: 1.1; margin: 10px 0; padding: 0; color: #f1f5ef;}
.hero .author {color: #b8ed71; font-size: 18px; font-weight: 600; margin: 0 0 12px;}
.hero p {color: #94a59b; font-size: 14px; margin: 0;}
.ticker {padding: 12px 20px; border: 1px solid #425738; border-radius: 40px;
 background: #b8ed7110; color: #b8ed71; font-size: 13px; letter-spacing: 2px; white-space: nowrap;}
.section-label {margin: 28px 0 14px; font-size: 11px; letter-spacing: 2px; color: #92a398; text-transform: uppercase;}
[data-testid="stMetric"] {background: linear-gradient(135deg, #1b261d, #121a16);
 border: 1px solid #2a392e; border-radius: 16px; padding: 20px 18px; min-height: 135px;}
[data-testid="stMetricLabel"] {color: #a4b4a9; font-size: 12px;}
[data-testid="stMetricValue"] {color: #d5f5a4; font-size: clamp(22px, 2.2vw, 34px); font-weight: 600; letter-spacing: -1px;}
[data-testid="stPlotlyChart"] {border: 1px solid #29372e; border-radius: 18px; overflow: hidden;}
[data-testid="stCaptionContainer"] {color: #91a397;}
.footer {border-top: 1px solid #29372e; margin-top: 26px; padding-top: 18px;
 display: flex; justify-content: space-between; gap: 12px; color: #81968a; font-size: 11px;}
@media (max-width: 700px) {
 .block-container {padding: 2rem 1rem;} .hero {align-items: flex-start; flex-direction: column;}
 .hero h1 {letter-spacing: -1px;} .footer {flex-direction: column;}
}
/* Les contrôles natifs suivent aussi la palette choisie. */
.stApp, [data-testid="stSidebar"], [data-testid="stMain"] {
 --text-color: #edf3ed;
 --background-color: #0b100f;
 --secondary-background-color: #131c17;
 color-scheme: THEME_SCHEME;
}
[data-testid="stWidgetLabel"], [data-testid="stMarkdownContainer"],
[data-testid="stMetricLabel"] p {color: #edf3ed;}
[data-testid="stDateInput"] input, [data-baseweb="input"],
[data-baseweb="input"] > div, [data-baseweb="calendar"] {
 background-color: #131c17; color: #edf3ed;
}
[data-testid="stBaseButton-secondary"] {
 background-color: #131c17; color: #edf3ed; border-color: #425738;
 border-radius: 24px;
}
[data-testid="stBaseButton-secondary"]:hover {border-color: #b8ed71; color: #b8ed71;}
</style>
"""
if st.session_state.light_theme:
    # Longest values first prevents replacing a prefix inside another color.
    for dark, light in sorted(LIGHT_COLORS.items(), key=lambda item: -len(item[0])):
        css = css.replace(dark, light)
css = css.replace("THEME_SCHEME", "light" if st.session_state.light_theme else "dark")
st.markdown(css, unsafe_allow_html=True)

st.markdown("""
<div class="hero">
 <div><div class="eyebrow">Market Observatory / 01</div>
 <h1>NVIDIA<span class="brand-dot">.</span> Analytics</h1>
 <p class="author">Par Manda Surel</p>
 <p>Une lecture claire de la performance et du risque.</p></div>
 <div class="ticker">NVDA &nbsp; / &nbsp; NASDAQ</div>
</div>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("### Explorer le marché")
    st.caption("Ajustez la période et les courbes de tendance.")
    start_date = st.date_input("Date de début", date(2021, 1, 1))
    end_date = st.date_input("Date de fin (exclue)", date.today())
    st.divider()
    st.markdown("**Indicateurs techniques**")
    ma50 = st.toggle("Moyenne mobile · 50 séances", True)
    ma200 = st.toggle("Moyenne mobile · 200 séances", True)
    st.divider()
    st.caption("Source : Yahoo Finance · Cours ajustés\n\nCache des données : 15 minutes.")

st.caption(f"PÉRIODE SÉLECTIONNÉE  ·  {start_date:%d/%m/%Y} → {end_date:%d/%m/%Y} (fin exclue)  ·  USD  /  Ouvrez la barre latérale pour modifier les filtres.")
if start_date >= end_date:
    st.warning("Choisissez une date de début antérieure à la date de fin.")
    st.stop()


@st.cache_data(ttl=900, show_spinner=False)
def load_prices(ticker, start, end):
    data = yf.download(ticker, start=start, end=end, auto_adjust=True, progress=False)
    if isinstance(data.columns, pd.MultiIndex):
        data.columns = data.columns.get_level_values(0)
    return data.dropna(subset=["Close"]) if not data.empty else data


try:
    with st.spinner("Chargement des données de marché…"):
        nvda = load_prices("NVDA", start_date, end_date).copy()
        sp500 = load_prices("^GSPC", start_date, end_date)
except Exception:
    st.error("Le téléchargement des cours a échoué. Vérifiez votre connexion puis réessayez.")
    st.stop()

if len(nvda) < 2:
    st.warning("Il faut au moins deux séances disponibles pour analyser cette période.")
    st.stop()

nvda["Return"] = nvda["Close"].pct_change()
nvda["MA50"] = nvda["Close"].rolling(50).mean()
nvda["MA200"] = nvda["Close"].rolling(200).mean()
current_price = nvda["Close"].iloc[-1]
total_return = (current_price / nvda["Close"].iloc[0] - 1) * 100
volatility = nvda["Return"].std() * np.sqrt(252) * 100
annual_return = ((1 + nvda["Return"].mean()) ** 252 - 1) * 100
sharpe = (annual_return / 100 - 0.04) / (volatility / 100) if volatility > 0 else np.nan
drawdown = (nvda["Close"] / nvda["Close"].cummax() - 1) * 100
daily_change = nvda["Return"].iloc[-1] * 100

st.markdown('<div class="section-label">01 / En un regard</div>', unsafe_allow_html=True)
cols = st.columns(5)
cols[0].metric("Dernière clôture", f"${current_price:,.2f}", f"{daily_change:+.2f}% · dernière séance", help=f"Dernière séance disponible : {nvda.index[-1]:%d/%m/%Y}.")
cols[1].metric("Performance cumulée", f"{total_return:+.1f}%", help="Variation du cours ajusté sur la période sélectionnée.")
cols[2].metric("Volatilité annualisée", f"{volatility:.1f}%", help="Écart-type des rendements quotidiens, annualisé sur 252 séances.")
cols[3].metric("Ratio de Sharpe", f"{sharpe:.2f}" if pd.notna(sharpe) else "—", help="Rendement moyen annualisé au-delà d'un taux sans risque de 4 %, divisé par la volatilité annualisée.")
cols[4].metric("Repli maximal", f"{drawdown.min():.1f}%", help="Plus forte baisse depuis un sommet sur la période.")

GREEN, MUTED, RED = (theme_color(value) for value in ("#b8ed71", "#8ea99a", "#ee9c94"))


def chart(fig, title, subtitle, *, height=370, ytitle=None, legend=False):
    fig.update_layout(
        template="plotly_white" if st.session_state.light_theme else "plotly_dark",
        paper_bgcolor=theme_color("#131c17"), plot_bgcolor=theme_color("#131c17"),
        title=dict(text=f"{title}<br><sup>{subtitle}</sup>", x=0.06, y=0.92,
                   font=dict(size=17, color=theme_color("#edf3ed"))),
        height=height, margin=dict(l=55, r=25, t=90, b=55),
        font=dict(family="Arial, sans-serif", size=11, color=theme_color("#9db0a2")),
        hovermode="x unified", hoverlabel=dict(bgcolor=theme_color("#24352a"), font_color=theme_color("#edf3ed")),
        showlegend=legend, legend=dict(orientation="h", y=-0.18, x=0),
        yaxis_title=ytitle,
    )
    fig.update_xaxes(showgrid=False, zeroline=False, automargin=True)
    fig.update_yaxes(gridcolor=theme_color("#25342b"), zerolinecolor=theme_color("#415447"), automargin=True)
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False}, theme=None)


st.markdown('<div class="section-label">02 / Performance & référence</div>', unsafe_allow_html=True)
left, right = st.columns([1.2, 1], gap="medium")
with left:
    fig = go.Figure(go.Scatter(x=nvda.index, y=nvda["Close"], name="NVDA",
                              line=dict(color=GREEN, width=2.5)))
    for enabled, column, name, color in (
        (ma50, "MA50", "MM 50", theme_color("#f2e8c9")),
        (ma200, "MA200", "MM 200", theme_color("#7ea8b6")),
    ):
        if enabled:
            fig.add_scatter(x=nvda.index, y=nvda[column], name=name,
                            line=dict(color=color, width=1.3, dash="dot"))
    chart(fig, "La trajectoire NVIDIA", "Cours ajusté · moyennes mobiles en séances", ytitle="USD", legend=True)

with right:
    comparison = pd.concat([nvda["Close"].rename("NVDA"), sp500["Close"].rename("S&P 500")], axis=1).dropna() if not sp500.empty else pd.DataFrame()
    if comparison.empty:
        st.info("La comparaison au S&P 500 est indisponible pour cette période.")
    else:
        comparison = comparison / comparison.iloc[0] * 100
        fig = go.Figure()
        for name, color in (("NVDA", GREEN), ("S&P 500", MUTED)):
            fig.add_scatter(x=comparison.index, y=comparison[name], name=name,
                            line=dict(color=color, width=2.3))
        chart(fig, "Face au marché", "Base 100 · mêmes dates de départ pour les deux indices", ytitle="Base 100", legend=True)

st.markdown('<div class="section-label">03 / Anatomie du risque</div>', unsafe_allow_html=True)
bottom1, bottom2, bottom3 = st.columns(3, gap="medium")
with bottom1:
    monthly = nvda["Close"].resample("ME").last().pct_change().dropna() * 100
    fig = go.Figure(go.Bar(x=monthly.index, y=monthly,
                          marker_color=[GREEN if value >= 0 else RED for value in monthly],
                          hovertemplate="%{x|%b %Y}<br>%{y:+.2f}%<extra></extra>"))
    chart(fig, "Le rythme mensuel", "Variation des clôtures de fin de mois", height=300, ytitle="Rendement (%)")
with bottom2:
    fig = go.Figure(go.Histogram(x=nvda["Return"].dropna() * 100, nbinsx=45,
                                marker_color=theme_color("#91bfa6"), marker_line_width=0.5,
                                marker_line_color=theme_color("#131c17")))
    fig.update_xaxes(title_text="Rendement (%)")
    chart(fig, "Les mouvements quotidiens", "Distribution des rendements par séance", height=300, ytitle="Séances")
with bottom3:
    fig = go.Figure(go.Scatter(x=nvda.index, y=drawdown, line=dict(color=RED, width=1.6),
                              fill="tozeroy", fillcolor="rgba(179,77,72,0.12)" if st.session_state.light_theme else "rgba(238,156,148,0.12)",
                              hovertemplate="%{x|%d %b %Y}<br>%{y:.2f}%<extra></extra>"))
    chart(fig, "La distance au sommet", "Repli depuis le plus haut de la période", height=300, ytitle="Repli (%)")

st.markdown(f"""
<div class="footer"><span>NVIDIA / MARKET OBSERVATORY</span>
<span>Yahoo Finance · Dernière séance : {nvda.index[-1]:%d/%m/%Y} · Cours ajustés, non temps réel</span></div>
""", unsafe_allow_html=True)
