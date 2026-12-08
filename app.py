import streamlit as st
import plotly.express as px
import pandas as pd
from lumus_theme import (
    inject_lumus_css,
    render_lumus_header,
    render_mint_kpi,
    render_forest_impact,
    aplicar_tema_plotly,
    render_lumus_footer,
    LUMUS_COLORS,
)

st.set_page_config(
    page_title="Clínica Néfron | LUMUS Engenharia Elétrica",
    page_icon="⚡",
    layout="wide",
)

# 1. Injeta toda a identidade visual do site da Lumus
inject_lumus_css()

# 2. Cabeçalho Hero no padrão do site
render_lumus_header(
    cliente="Clínica Néfron",
    subtitulo="Auditoria tarifária, demanda contratada, correção de fator de potência e análise de geração solar fotovoltaica.",
)

# 3. Cards KPI em Verde Menta (#ECFDF5)
col1, col2, col3, col4 = st.columns(4)
with col1:
    render_mint_kpi("R$ 18.450,00", "Fatura Média Mensal", "Consolidado das unidades")
with col2:
    render_mint_kpi("R$ 3.120/mês", "Economia Potencial", "Adequação tarifária + FP")
with col3:
    render_mint_kpi("0,87 → 0,95", "Fator de Potência", "Meta regulatória ANEEL (≥ 0,92)")
with col4:
    render_mint_kpi("84,2%", "Autoconsumo Solar", "Injeção e compensação GD")

st.markdown("<br>", unsafe_allow_html=True)

# 4. Abas estilizadas em Verde Esmeralda (#10B981)
tab1, tab2, tab3 = st.tabs([
    "📊 Análise Tarifária & Demanda",
    "⚡ Fator de Potência & Reativos",
    "☀️ Geração Solar (GD)",
])

with tab1:
    st.markdown(
        """
        <div class="lumus-card">
            <span class="lumus-tag">Análise Tarifária</span>
            <span class="lumus-tag">Gestão Energética</span>
            <span class="lumus-tag">Demanda Contratada</span>
            <div class="lumus-case-banner">✔ Oportunidade identificada de redução de custos fixos na fatura</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    # Exemplo de aplicação do tema Lumus em qualquer gráfico Plotly existente:
    df_exemplo = pd.DataFrame({
        "Mês": ["Jan", "Fev", "Mar", "Abr", "Mai", "Jun"],
        "Demanda Medida (kW)": [68, 74, 82, 79, 85, 76],
        "Demanda Contratada (kW)": [75, 75, 75, 75, 75, 75],
    })
    fig = px.bar(
        df_exemplo,
        x="Mês",
        y=["Demanda Medida (kW)", "Demanda Contratada (kW)"],
        barmode="group",
        color_discrete_sequence=[LUMUS_COLORS["emerald"], LUMUS_COLORS["forest_bg"]],
    )
    st.plotly_chart(aplicar_tema_plotly(fig, "Histórico de Demanda Medida vs. Contratada"), use_container_width=True)

# 5. Bloco de Impacto Verde Floresta Profundo (estilo "Lumus em Números")
render_forest_impact(
    titulo_normal="Resumo Executivo em",
    titulo_destaque="Números",
    subtitulo="Indicadores consolidados de viabilidade técnica e retorno financeiro para a Clínica Néfron.",
    itens=[
        {"valor": "R$ 37.440", "titulo": "Economia Anual Estimada", "desc": "Redução direta nas faturas Neoenergia Cosern"},
        {"valor": "100%", "titulo": "Eliminação de Multas", "desc": "Zero excedente reativo com banco de capacitores"},
        {"valor": "9 meses", "titulo": "Payback Estimado", "desc": "Retorno sobre o investimento das adequações"},
    ],
)

# 6. Rodapé Institucional
render_lumus_footer()