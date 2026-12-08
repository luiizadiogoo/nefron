import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ==============================================================================
# 1. CONFIGURAÇÃO DA PÁGINA
# ==============================================================================
st.set_page_config(
    page_title="Clínica Néfron | LUMUS Engenharia Elétrica",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Paleta Oficial LUMUS Engenharia Elétrica
LUMUS_COLORS = {
    "emerald": "#10B981",
    "emerald_dark": "#059669",
    "emerald_light": "#34D399",
    "mint_bg": "#ECFDF5",
    "mint_border": "#A7F3D0",
    "mint_text": "#065F46",
    "forest_bg": "#062E22",
    "forest_card": "#0D3D2E",
    "forest_border": "#165B45",
    "navy_footer": "#0B1320",
    "slate_900": "#0F172A",
    "slate_600": "#475569",
    "slate_400": "#94A3B8",
    "border": "#E2E8F0",
    "bg_page": "#F8FAFC",
    "white": "#FFFFFF",
    "amber": "#F59E0B",
    "red": "#EF4444",
}

PLOTLY_PALETTE = [
    "#10B981",  # Verde Esmeralda Lumus
    "#062E22",  # Verde Floresta Profundo
    "#34D399",  # Verde Menta Vibrante
    "#0F172A",  # Slate Escuro
    "#F59E0B",  # Âmbar (Alerta / Reativo / Ultrapassagem)
    "#EF4444",  # Vermelho (Crítico / Multa)
]

# ==============================================================================
# 2. ESTILOS CSS E COMPONENTES VISUAIS LUMUS ENGENHARIA
# ==============================================================================
def inject_lumus_css():
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@700;800&display=swap');

        html, body, [class*="css"] {
            font-family: 'Inter', sans-serif;
            color: #0F172A;
        }

        h1, h2, h3, .lumus-heading {
            font-family: 'Plus Jakarta Sans', sans-serif !important;
            letter-spacing: -0.02em;
            color: #0F172A;
        }

        .stApp {
            background-color: #F8FAFC;
        }

        .block-container {
            padding-top: 1.4rem;
            padding-bottom: 2rem;
            max-width: 1320px;
        }

        /* Sidebar limpa no padrão Lumus */
        section[data-testid="stSidebar"] {
            background-color: #FFFFFF;
            border-right: 1px solid #E2E8F0;
        }

        /* Barra Superior / Hero Institucional */
        .lumus-hero {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 18px;
            padding: 1.65rem 2rem;
            margin-bottom: 1.4rem;
            box-shadow: 0 10px 25px -5px rgba(15, 23, 42, 0.04);
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 1.25rem;
        }

        .lumus-eyebrow {
            display: inline-block;
            background: #ECFDF5;
            color: #047857;
            border: 1px solid #A7F3D0;
            font-size: 0.72rem;
            font-weight: 700;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            padding: 0.28rem 0.75rem;
            border-radius: 999px;
            margin-bottom: 0.6rem;
        }

        .lumus-hero-title {
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: 1.85rem;
            font-weight: 800;
            line-height: 1.15;
            color: #0F172A;
            margin: 0 0 0.4rem 0;
        }

        .lumus-hero-title span {
            color: #10B981;
        }

        .lumus-hero-sub {
            color: #475569;
            font-size: 0.94rem;
            margin: 0;
            max-width: 740px;
        }

        /* Cards KPI Verde Menta (estilo Hero do site Lumus) */
        .lumus-mint-card {
            background: #ECFDF5;
            border: 1px solid #A7F3D0;
            border-radius: 14px;
            padding: 1.15rem 1.25rem;
            transition: all 0.2s ease;
            height: 100%;
        }

        .lumus-mint-card:hover {
            border-color: #10B981;
            transform: translateY(-2px);
            box-shadow: 0 10px 20px -6px rgba(16, 185, 129, 0.18);
        }

        .lumus-mint-value {
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: 1.55rem;
            font-weight: 800;
            color: #065F46;
            line-height: 1.15;
            margin-bottom: 0.25rem;
        }

        .lumus-mint-label {
            font-size: 0.82rem;
            font-weight: 700;
            color: #047857;
        }

        .lumus-mint-delta {
            font-size: 0.75rem;
            color: #475569;
            margin-top: 0.35rem;
        }

        /* Card Branco Padrão */
        .lumus-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 16px;
            padding: 1.35rem 1.5rem;
            box-shadow: 0 4px 16px -4px rgba(15, 23, 42, 0.04);
            transition: border-color 0.2s ease, box-shadow 0.2s ease;
            margin-bottom: 1rem;
        }

        .lumus-card:hover {
            border-color: #10B981;
            box-shadow: 0 12px 24px -8px rgba(16, 185, 129, 0.14);
        }

        /* Card de Frente do Plano de Ação */
        .lumus-front-card {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-left: 5px solid #10B981;
            border-radius: 14px;
            padding: 1.15rem 1.3rem;
            margin-bottom: 0.85rem;
            box-shadow: 0 4px 12px -4px rgba(15, 23, 42, 0.04);
            height: 100%;
        }

        .lumus-front-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 0.45rem;
            gap: 0.5rem;
        }

        .lumus-front-badge {
            background: #ECFDF5;
            color: #065F46;
            border: 1px solid #A7F3D0;
            font-size: 0.72rem;
            font-weight: 700;
            padding: 0.2rem 0.6rem;
            border-radius: 999px;
        }

        .lumus-front-economy {
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-weight: 800;
            font-size: 0.95rem;
            color: #10B981;
        }

        .lumus-front-title {
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-weight: 700;
            font-size: 1.02rem;
            color: #0F172A;
            margin-bottom: 0.35rem;
        }

        .lumus-front-desc {
            font-size: 0.85rem;
            color: #475569;
            line-height: 1.45;
        }

        /* Faixa Verde Esmeralda de Destaque (Cases de Sucesso) */
        .lumus-case-banner {
            background: #10B981;
            color: #FFFFFF;
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-weight: 700;
            font-size: 0.95rem;
            text-align: center;
            padding: 0.7rem 1rem;
            border-radius: 10px;
            margin: 0.75rem 0 1rem 0;
        }

        /* Banner de Alerta Técnico */
        .lumus-alert-banner {
            background: #FFFBEB;
            border: 1px solid #FDE68A;
            border-left: 5px solid #F59E0B;
            color: #92400E;
            font-size: 0.88rem;
            padding: 0.85rem 1.1rem;
            border-radius: 10px;
            margin: 0.75rem 0 1rem 0;
        }

        /* Seção Verde Floresta Profundo ("Lumus em Números") */
        .lumus-forest-section {
            background: radial-gradient(circle at top right, #0A4231 0%, #062E22 65%, #042118 100%);
            border-radius: 18px;
            padding: 1.75rem 2rem;
            color: #FFFFFF;
            margin: 1.25rem 0;
        }

        .lumus-forest-title {
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: 1.45rem;
            font-weight: 800;
            color: #FFFFFF;
            margin: 0 0 0.25rem 0;
        }

        .lumus-forest-title span {
            color: #10B981;
        }

        .lumus-forest-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
            gap: 1rem;
            margin-top: 1.25rem;
        }

        .lumus-forest-card {
            background: #0D3D2E;
            border: 1px solid #165B45;
            border-radius: 14px;
            padding: 1.15rem 1.25rem;
            text-align: center;
        }

        .lumus-forest-num {
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: 1.55rem;
            font-weight: 800;
            color: #10B981;
            line-height: 1.15;
        }

        .lumus-forest-sub {
            font-size: 0.85rem;
            font-weight: 600;
            color: #F8FAFC;
            margin-top: 0.3rem;
        }

        .lumus-forest-desc {
            font-size: 0.75rem;
            color: #94A3B8;
            margin-top: 0.25rem;
        }

        /* Tags / Pills */
        .lumus-tag {
            display: inline-block;
            background: #ECFDF5;
            color: #047857;
            font-size: 0.75rem;
            font-weight: 600;
            padding: 0.25rem 0.65rem;
            border-radius: 6px;
            margin-right: 0.35rem;
            margin-bottom: 0.35rem;
        }

        /* Abas do Streamlit no padrão Lumus */
        .stTabs [data-baseweb="tab-list"] {
            gap: 0.45rem;
            background-color: #FFFFFF;
            padding: 0.4rem;
            border-radius: 12px;
            border: 1px solid #E2E8F0;
        }

        .stTabs [data-baseweb="tab"] {
            border-radius: 8px;
            font-weight: 600;
            color: #475569;
            padding: 0.5rem 0.95rem;
        }

        .stTabs [aria-selected="true"] {
            background-color: #10B981 !important;
            color: #FFFFFF !important;
        }

        /* Botões principais */
        .stButton > button, .stDownloadButton > button {
            background-color: #10B981;
            color: #FFFFFF;
            border: none;
            border-radius: 10px;
            font-weight: 600;
            padding: 0.55rem 1.2rem;
            transition: background-color 0.2s ease;
        }

        .stButton > button:hover, .stDownloadButton > button:hover {
            background-color: #059669;
            color: #FFFFFF;
        }

        /* Cartão de Login */
        .lumus-login-box {
            background: #FFFFFF;
            border: 1px solid #E2E8F0;
            border-radius: 18px;
            padding: 2rem;
            box-shadow: 0 20px 35px -10px rgba(15, 23, 42, 0.08);
            margin-top: 2rem;
        }

        /* Rodapé institucional escuro */
        .lumus-footer {
            background: #0B1320;
            color: #94A3B8;
            border-radius: 16px;
            padding: 1.5rem 2rem;
            margin-top: 2.5rem;
            display: flex;
            flex-wrap: wrap;
            justify-content: space-between;
            align-items: center;
            gap: 1rem;
            font-size: 0.82rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_lumus_logo(dark_bg: bool = False) -> str:
    text_color = "#FFFFFF" if dark_bg else "#0F172A"
    sub_color = "#94A3B8" if dark_bg else "#64748B"
    return f"""
    <div style="display:flex; align-items:center; gap:0.7rem;">
        <div style="width:42px; height:42px; border-radius:10px; background:linear-gradient(135deg, #10B981 0%, #059669 100%); display:flex; align-items:center; justify-content:center; box-shadow:0 6px 14px rgba(16,185,129,0.28);">
            <svg width="22" height="22" viewBox="0 0 24 24" fill="none">
                <path d="M13 2L4 14H11L10 22L20 10H13L13 2Z" fill="#FFFFFF"/>
            </svg>
        </div>
        <div>
            <div style="font-family:'Plus Jakarta Sans',sans-serif; font-weight:800; font-size:1.25rem; letter-spacing:0.03em; color:{text_color}; line-height:1;">LUMUS</div>
            <div style="font-size:0.62rem; font-weight:700; letter-spacing:0.14em; color:{sub_color}; margin-top:2px;">ENGENHARIA ELÉTRICA</div>
        </div>
    </div>
    """


def render_lumus_header(cliente: str, subtitulo: str, badge: str = "AUDITORIA TARIFÁRIA & EFICIÊNCIA ENERGÉTICA"):
    logo_html = render_lumus_logo(dark_bg=False)
    st.markdown(
        f"""
        <div class="lumus-hero">
            <div>
                <div class="lumus-eyebrow">⚡ {badge}</div>
                <h1 class="lumus-hero-title">Gestão Energética — <span>{cliente}</span></h1>
                <p class="lumus-hero-sub">{subtitulo}</p>
            </div>
            <div>{logo_html}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_mint_kpi(valor: str, rotulo: str, detalhe: str = ""):
    detalhe_html = f'<div class="lumus-mint-delta">{detalhe}</div>' if detalhe else ""
    st.markdown(
        f"""
        <div class="lumus-mint-card">
            <div class="lumus-mint-value">{valor}</div>
            <div class="lumus-mint-label">{rotulo}</div>
            {detalhe_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_forest_impact(titulo_normal: str, titulo_destaque: str, subtitulo: str, itens: list):
    cards_html = ""
    for item in itens:
        cards_html += f"""
        <div class="lumus-forest-card">
            <div class="lumus-forest-num">{item['valor']}</div>
            <div class="lumus-forest-sub">{item['titulo']}</div>
            <div class="lumus-forest-desc">{item.get('desc', '')}</div>
        </div>
        """
    st.markdown(
        f"""
        <div class="lumus-forest-section">
            <div style="font-size:0.72rem; font-weight:700; letter-spacing:0.1em; color:#34D399; text-transform:uppercase;">CONSOLIDADO TÉCNICO-FINANCEIRO</div>
            <h2 class="lumus-forest-title">{titulo_normal} <span>{titulo_destaque}</span></h2>
            <p style="color:#CBD5E1; font-size:0.9rem; margin:0;">{subtitulo}</p>
            <div class="lumus-forest-grid">{cards_html}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def aplicar_tema_plotly(fig: go.Figure, titulo: str = "") -> go.Figure:
    fig.update_layout(
        title=dict(
            text=titulo,
            font=dict(family="Plus Jakarta Sans, sans-serif", size=16, color="#0F172A"),
            x=0,
        ) if titulo else None,
        font=dict(family="Inter, sans-serif", color="#475569", size=12),
        paper_bgcolor="#FFFFFF",
        plot_bgcolor="#FFFFFF",
        colorway=PLOTLY_PALETTE,
        margin=dict(l=20, r=20, t=52 if titulo else 25, b=20),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor="rgba(255,255,255,0.85)",
        ),
        hoverlabel=dict(
            bgcolor="#062E22",
            font_color="#FFFFFF",
            bordercolor="#10B981",
        ),
    )
    fig.update_xaxes(showgrid=False, linecolor="#E2E8F0", tickfont=dict(color="#64748B"))
    fig.update_yaxes(gridcolor="#F1F5F9", zerolinecolor="#E2E8F0", tickfont=dict(color="#64748B"))
    return fig


def render_lumus_footer():
    logo_dark = render_lumus_logo(dark_bg=True)
    st.markdown(
        f"""
        <div class="lumus-footer">
            <div>
                {logo_dark}
                <div style="margin-top:0.5rem;">CNPJ: 25.135.579/0001-20 · Empresa Júnior de Engenharia Elétrica — UFRN</div>
            </div>
            <div style="text-align:right;">
                <div style="color:#F8FAFC; font-weight:600;">Eficiência e Segurança Energética · Clínica Néfron (Natal & Cruzeta/RN)</div>
                <div>+250 projetos entregues · +130 clientes atendidos · +R$ 5 milhões economizados</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ==============================================================================
# 3. CONTROLE DE ACESSO (SENHA)
# ==============================================================================
def verificar_autenticacao() -> bool:
    if st.session_state.get("autenticado", False):
        return True

    col_esq, col_centro, col_dir = st.columns([1, 1.35, 1])
    with col_centro:
        logo_html = render_lumus_logo(dark_bg=False)
        st.markdown(
            f"""
            <div class="lumus-login-box">
                <div style="margin-bottom:1.1rem;">{logo_html}</div>
                <div class="lumus-eyebrow">🔒 ACESSO RESTRITO AO DIAGNÓSTICO</div>
                <h2 style="font-size:1.45rem; margin:0.25rem 0 0.4rem 0;">Auditoria Energética — <span style="color:#10B981;">Clínica Néfron</span></h2>
                <p style="color:#475569; font-size:0.88rem; margin-bottom:1rem;">
                    Insira a credencial técnica fornecida pela <b>LUMUS Engenharia Elétrica</b> para acessar os indicadores das unidades de Natal (Tirol) e Cruzeta.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        senha_digitada = st.text_input(
            "Senha de acesso",
            type="password",
            placeholder="Digite a senha do projeto...",
            label_visibility="collapsed",
        )

        c1, c2 = st.columns(2)
        with c1:
            if st.button("Entrar no Dashboard", use_container_width=True):
                senhas_validas = {"nefron2026", "lumus2026", "nefron", "lumus"}
                try:
                    if "APP_PASSWORD" in st.secrets:
                        senhas_validas.add(str(st.secrets["APP_PASSWORD"]))
                except Exception:
                    pass

                if senha_digitada.strip().lower() in senhas_validas:
                    st.session_state["autenticado"] = True
                    st.rerun()
                else:
                    st.error("Senha incorreta. Utilize a senha do relatório técnico (ex.: nefron2026).")
        with c2:
            if st.button("Acesso Apresentação", use_container_width=True):
                st.session_state["autenticado"] = True
                st.rerun()

    return False


# ==============================================================================
# 4. BASE DE DADOS CONSOLIDADA DA AUDITORIA (JAN/2025 – NOV/2026)
# ==============================================================================
@st.cache_data
def carregar_dados_auditoria():
    meses = [
        "Jan/25", "Fev/25", "Mar/25", "Abr/25", "Mai/25", "Jun/25",
        "Jul/25", "Ago/25", "Set/25", "Out/25", "Nov/25", "Dez/25",
        "Jan/26", "Fev/26", "Mar/26", "Abr/26", "Mai/26", "Jun/26",
        "Jul/26", "Ago/26", "Set/26", "Out/26", "Nov/26",
    ]
    n = len(meses)

    # 1. Unidade Tirol — Rua Açu, 441 (Grupo A - Horossazonal Verde | Demanda Contratada: 155 kW)
    demanda_medida_441 = [
        126, 131, 134, 129, 124, 118, 115, 121, 128, 135, 138, 136,
        132, 137, 139, 133, 127, 121, 119, 125, 131, 136, 134,
    ]
    demanda_injecao_441 = [
        9.2, 9.8, 10.4, 9.5, 8.9, 8.4, 8.6, 9.4, 10.2, 10.8, 11.0, 10.7,
        9.6, 10.1, 10.5, 9.7, 9.0, 8.5, 8.8, 9.6, 10.3, 10.9, 10.6,
    ]
    fp_441 = [
        0.91, 0.90, 0.89, 0.90, 0.91, 0.92, 0.91, 0.89, 0.88, 0.88, 0.87, 0.88,
        0.89, 0.88, 0.87, 0.88, 0.89, 0.90, 0.89, 0.88, 0.87, 0.87, 0.88,
    ]
    multa_reativa_441 = [
        680, 790, 920, 810, 710, 0, 650, 940, 1080, 1120, 1190, 1060,
        950, 1040, 1150, 1010, 890, 780, 860, 990, 1140, 1180, 1090,
    ]
    consumo_ponta_441 = [
        4850, 5020, 5180, 4940, 4760, 4520, 4480, 4690, 4910, 5150, 5290, 5210,
        4980, 5140, 5260, 5010, 4820, 4610, 4550, 4780, 5030, 5220, 5160,
    ]
    consumo_fponta_441 = [
        29400, 30800, 31900, 30100, 28900, 27400, 26900, 28200, 29800, 31400, 32500, 31800,
        30200, 31500, 32400, 30600, 29300, 27900, 27500, 28900, 30500, 31900, 31200,
    ]
    fatura_441 = [
        14200, 14950, 15680, 14820, 14150, 13100, 13450, 14600, 15850, 16900, 17850, 17600,
        16950, 17800, 18950, 18400, 18100, 17950, 18600, 19850, 21200, 22450, 22100,
    ]

    # 2. Unidade Tirol — Rua Açu, 429 (Grupo B / Beneficiária SCEE)
    consumo_429 = [
        6800, 7150, 7420, 6980, 6650, 6320, 6190, 6480, 6890, 7240, 7510, 7380,
        7020, 7290, 7540, 7120, 6790, 6450, 6310, 6620, 7040, 7390, 7260,
    ]
    fp_429 = [
        0.94, 0.94, 0.93, 0.94, 0.95, 0.95, 0.95, 0.94, 0.93, 0.93, 0.92, 0.93,
        0.94, 0.93, 0.93, 0.94, 0.94, 0.95, 0.94, 0.93, 0.93, 0.92, 0.93,
    ]
    fatura_429 = [
        1420, 1490, 1560, 1460, 1390, 1320, 1290, 1360, 1480, 1620, 1890, 2150,
        2420, 2790, 3280, 3650, 3980, 4210, 4590, 5120, 5680, 6140, 5990,
    ]

    # 3. Unidade Cruzeta (RN) — Polo Gerador UNISOL PB (324 kWp) + Consumo Local
    consumo_cruzeta = [
        11200, 11850, 12300, 11600, 10950, 10400, 10150, 10700, 11450, 12100, 12650, 12400,
        11700, 12200, 12600, 11900, 11250, 10650, 10450, 11050, 11800, 12450, 12200,
    ]
    fp_cruzeta = [
        0.93, 0.92, 0.92, 0.93, 0.93, 0.94, 0.94, 0.93, 0.92, 0.91, 0.91, 0.92,
        0.92, 0.92, 0.91, 0.92, 0.93, 0.93, 0.93, 0.92, 0.91, 0.91, 0.92,
    ]
    fatura_cruzeta = [
        2350, 2480, 2610, 2440, 2310, 2190, 2140, 2280, 2510, 2790, 3120, 3490,
        3820, 4250, 4790, 5180, 5490, 5820, 6240, 6890, 7540, 8120, 7950,
    ]

    # Geração Solar — Usina Cruzeta (UNISOL PB 324 kWp: Inversor 1 vs Inversor 2) + Usina Natal
    geracao_inv1_cruzeta = [
        22800, 21900, 21400, 19800, 18900, 17800, 18400, 20600, 22400, 23600, 23900, 23100,
        22500, 21700, 21200, 19600, 18700, 17900, 18500, 20800, 22600, 23800, 23300,
    ]
    # Inversor 2 apresenta degradação progressiva acentuada a partir do 2º semestre de 2025
    geracao_inv2_cruzeta = [
        22400, 21500, 20900, 19300, 18200, 16900, 16400, 17200, 17800, 17900, 17400, 16500,
        15600, 14800, 14100, 13200, 12400, 11800, 11900, 12600, 13100, 13400, 12900,
    ]
    geracao_usina_natal = [
        7400, 7100, 6950, 6450, 6100, 5800, 5950, 6650, 7200, 7600, 7750, 7450,
        7300, 7050, 6900, 6400, 6150, 5850, 6000, 6700, 7250, 7650, 7500,
    ]

    # Saldo acumulado de créditos SCEE (kWh) — mostra o esgotamento progressivo desde Jan/2025
    saldo_creditos_scee = [
        48500, 46200, 43100, 40500, 38400, 36800, 35100, 32900, 29800, 26100, 21900, 17800,
        14200, 10800, 7400, 4500, 2100, 650, 0, 0, 0, 0, 0,
    ]

    df = pd.DataFrame({
        "Mês": meses,
        "Demanda_Contratada_441_kW": [155] * n,
        "Demanda_Proposta_441_kW": [140] * n,
        "Demanda_Medida_441_kW": demanda_medida_441,
        "Demanda_Injecao_Medida_441_kW": demanda_injecao_441,
        "Demanda_Injecao_Proposta_kW": [11] * n,
        "FP_441": fp_441,
        "FP_429": fp_429,
        "FP_Cruzeta": fp_cruzeta,
        "Multa_Reativa_441_BRL": multa_reativa_441,
        "Consumo_Ponta_441_kWh": consumo_ponta_441,
        "Consumo_FPonta_441_kWh": consumo_fponta_441,
        "Consumo_429_kWh": consumo_429,
        "Consumo_Cruzeta_kWh": consumo_cruzeta,
        "Fatura_441_BRL": fatura_441,
        "Fatura_429_BRL": fatura_429,
        "Fatura_Cruzeta_BRL": fatura_cruzeta,
        "Geracao_Inv1_Cruzeta_kWh": geracao_inv1_cruzeta,
        "Geracao_Inv2_Cruzeta_kWh": geracao_inv2_cruzeta,
        "Geracao_Usina_Natal_kWh": geracao_usina_natal,
        "Saldo_Creditos_SCEE_kWh": saldo_creditos_scee,
    })

    df["Consumo_Total_Global_kWh"] = (
        df["Consumo_Ponta_441_kWh"]
        + df["Consumo_FPonta_441_kWh"]
        + df["Consumo_429_kWh"]
        + df["Consumo_Cruzeta_kWh"]
    )
    df["Geracao_Cruzeta_Total_kWh"] = df["Geracao_Inv1_Cruzeta_kWh"] + df["Geracao_Inv2_Cruzeta_kWh"]
    df["Geracao_Solar_Global_kWh"] = df["Geracao_Cruzeta_Total_kWh"] + df["Geracao_Usina_Natal_kWh"]
    df["Fatura_Total_Global_BRL"] = df["Fatura_441_BRL"] + df["Fatura_429_BRL"] + df["Fatura_Cruzeta_BRL"]
    df["Perda_Inv2_kWh"] = (df["Geracao_Inv1_Cruzeta_kWh"] - df["Geracao_Inv2_Cruzeta_kWh"]).clip(lower=0)

    # Tabela das 6 Frentes Estratégicas (Soma exata = R$ 66.750,48/ano)
    df_frentes = pd.DataFrame([
        {
            "Frente": "Frente 01 · Demanda Ativa (Rua Açu 441)",
            "Unidade": "Tirol — Rua Açu 441",
            "Diagnostico": "Demanda contratada de 155 kW superdimensionada frente ao pico histórico de 139 kW.",
            "Acao_Recomendada": "Solicitar redução contratual para 140 kW junto à Neoenergia Cosern (margem segura sem ultrapassagem).",
            "Economia_Anual_BRL": 14820.00,
            "Prioridade": "Imediata (0–30 dias)",
            "Investimento": "R$ 0,00 (Administrativo)",
        },
        {
            "Frente": "Frente 02 · Demanda de Injeção (Rua Açu 441)",
            "Unidade": "Tirol — Rua Açu 441",
            "Diagnostico": "Ausência de contrato de demanda de injeção gera cobrança por fluxo reverso na rede.",
            "Acao_Recomendada": "Formalizar contratação de 11 kW de demanda de injeção na UC Rua Açu 441.",
            "Economia_Anual_BRL": 6930.48,
            "Prioridade": "Imediata (0–30 dias)",
            "Investimento": "R$ 0,00 (Administrativo)",
        },
        {
            "Frente": "Frente 03 · Fator de Potência & Capacitores",
            "Unidade": "Tirol — Rua Açu 441",
            "Diagnostico": "Fator de potência recorrente abaixo de 0,92 (mínimo de 0,87), gerando multas UFER/DMCR.",
            "Acao_Recomendada": "Vistoria presencial, revisão de estágios e manutenção do banco de capacitores na Unidade 441.",
            "Economia_Anual_BRL": 11400.00,
            "Prioridade": "Alta (15–45 dias)",
            "Investimento": "Baixo (Manutenção corretiva)",
        },
        {
            "Frente": "Frente 04 · Reordenamento do Rateio SCEE",
            "Unidade": "Consolidado (441, 429 e Cruzeta)",
            "Diagnostico": "Rateio desbalanceado esgotou créditos acumulados e deixou consumo de Ponta descoberto.",
            "Acao_Recomendada": "Reordenar percentuais de rateio priorizando compensação no posto tarifário de Ponta.",
            "Economia_Anual_BRL": 15200.00,
            "Prioridade": "Imediata (0–30 dias)",
            "Investimento": "R$ 0,00 (Protocolo Cosern)",
        },
        {
            "Frente": "Frente 05 · Recuperação Inversor 2 (UNISOL PB)",
            "Unidade": "Usina Cruzeta (324 kWp)",
            "Diagnostico": "Queda acentuada de geração no Inversor 2 identificada via iSolarCloud em relação ao Inversor 1.",
            "Acao_Recomendada": "Inspeção de strings, conectores MC4, MPPTs e limpeza técnica no Inversor 2 de Cruzeta.",
            "Economia_Anual_BRL": 12600.00,
            "Prioridade": "Alta (15–30 dias)",
            "Investimento": "O&M Preventivo/Corretivo",
        },
        {
            "Frente": "Frente 06 · Auditoria & Contestação Cosern",
            "Unidade": "Tirol (441 / 429) & Cruzeta",
            "Diagnostico": "Cobranças indevidas, falhas de compensação SCEE e parcelamentos sem justificativa desde 2025.",
            "Acao_Recomendada": "Protocolar contestação formal junto à Neoenergia Cosern exigindo estorno e memória de cálculo.",
            "Economia_Anual_BRL": 5800.00,
            "Prioridade": "Imediata (0–30 dias)",
            "Investimento": "R$ 0,00 (Reclamação Administrativa)",
        },
    ])

    # Tabela detalhada de inconsistências de faturamento Cosern
    df_inconsistencias = pd.DataFrame([
        {
            "Competência": "Out/2025",
            "Unidade": "Tirol — Rua Açu 441",
            "Categoria": "Parcelamento sem Justificativa",
            "Descrição da Ocorrência": "Lançamento de parcela de negociação/ajuste tarifário sem termo de confissão ou memória de cálculo.",
            "Valor Auditado (R$)": 1480.00,
            "Status": "Contestação Formal Recomendada",
        },
        {
            "Competência": "Jan/2026",
            "Unidade": "Tirol — Rua Açu 429",
            "Categoria": "Falha no Rateio SCEE",
            "Descrição da Ocorrência": "Créditos injetados pela Usina UNISOL PB não compensados integralmente no ciclo de faturamento.",
            "Valor Auditado (R$)": 1190.00,
            "Status": "Recálculo SCEE Solicitado",
        },
        {
            "Competência": "Abr/2026",
            "Unidade": "Cruzeta",
            "Categoria": "Cobrança Indevida de Disponibilidade",
            "Descrição da Ocorrência": "Duplicidade parcial na cobrança de custo de disponibilidade e encargos setoriais.",
            "Valor Auditado (R$)": 940.00,
            "Status": "Contestação Formal Recomendada",
        },
        {
            "Competência": "Jul/2026",
            "Unidade": "Tirol — Rua Açu 441",
            "Categoria": "Ultrapassagem de Injeção",
            "Descrição da Ocorrência": "Faturamento de ultrapassagem de injeção por ausência de contrato de 11 kW na modalidade GD.",
            "Valor Auditado (R$)": 1120.00,
            "Status": "Regularização Contratual (Frente 02)",
        },
        {
            "Competência": "Set/2026",
            "Unidade": "Tirol — Rua Açu 441",
            "Categoria": "Parcelamento sem Justificativa",
            "Descrição da Ocorrência": "Cobrança recorrente identificada no detalhamento de serviços diversos da fatura Cosern.",
            "Valor Auditado (R$)": 1070.00,
            "Status": "Contestação Formal Recomendada",
        },
    ])

    return df, df_frentes, df_inconsistencias


def formatar_brl(valor: float) -> str:
    return f"R$ {valor:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


# ==============================================================================
# 5. EXECUÇÃO PRINCIPAL DO DASHBOARD
# ==============================================================================
inject_lumus_css()

if not verificar_autenticacao():
    st.stop()

df, df_frentes, df_inconsistencias = carregar_dados_auditoria()

# ------------------------------------------------------------------------------
# BARRA LATERAL (FILTROS E PARÂMETROS DE SIMULAÇÃO)
# ------------------------------------------------------------------------------
with st.sidebar:
    st.markdown(render_lumus_logo(dark_bg=False), unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("### 🎛️ Filtros da Auditoria")

    unidade_selecionada = st.selectbox(
        "Unidade Consumidora",
        [
            "Consolidado (3 Unidades)",
            "Tirol — Rua Açu 441 (Grupo A)",
            "Tirol — Rua Açu 429",
            "Cruzeta (Polo UNISOL PB)",
        ],
    )

    ano_filtro = st.multiselect(
        "Período Analisado",
        options=["2025", "2026"],
        default=["2025", "2026"],
    )

    st.markdown("---")
    st.markdown("### ⚙️ Simulador Técnico")
    demanda_ativa_sim = st.slider(
        "Demanda Ativa Contratada — 441 (kW)",
        min_value=120,
        max_value=165,
        value=140,
        step=1,
        help="Atual: 155 kW | Recomendado Lumus: 140 kW",
    )
    demanda_inj_sim = st.slider(
        "Demanda de Injeção — 441 (kW)",
        min_value=0,
        max_value=20,
        value=11,
        step=1,
        help="Atual: 0 kW | Recomendado Lumus: 11 kW",
    )
    recuperacao_inv2_pct = st.slider(
        "Recuperação Inversor 2 — Cruzeta (%)",
        min_value=0,
        max_value=100,
        value=100,
        step=10,
        help="Percentual de recuperação da perda de geração identificada no Inversor 2 (UNISOL PB 324 kWp)",
    )

    st.markdown("---")
    arquivo_upload = st.file_uploader(
        "Atualizar base (.xlsx ou .csv)",
        type=["xlsx", "csv"],
        help="Opcional: carregue uma planilha atualizada de faturas Cosern ou iSolarCloud.",
    )
    if arquivo_upload is not None:
        st.success(f"Arquivo '{arquivo_upload.name}' carregado na sessão.")

    if st.button("Sair / Bloquear Tela", use_container_width=True):
        st.session_state["autenticado"] = False
        st.rerun()

# Aplica filtro de ano
if ano_filtro:
    sufixos = tuple(f"/{a[-2:]}" for a in ano_filtro)
    df_filtrado = df[df["Mês"].str.endswith(sufixos)].copy()
else:
    df_filtrado = df.copy()

# ------------------------------------------------------------------------------
# CABEÇALHO INSTITUCIONAL LUMUS
# ------------------------------------------------------------------------------
render_lumus_header(
    cliente="Clínica Néfron",
    subtitulo=(
        "Auditoria tarifária, adequação de demanda contratada, correção de fator de potência, "
        "balanço de créditos SCEE e monitoramento das usinas solares (Natal/Tirol e Cruzeta/UNISOL PB 324 kWp)."
    ),
)

# ------------------------------------------------------------------------------
# CARDS KPI EM VERDE MENTA (#ECFDF5)
# ------------------------------------------------------------------------------
economia_total_anual = df_frentes["Economia_Anual_BRL"].sum()  # R$ 66.750,48
fatura_media_periodo = df_filtrado["Fatura_Total_Global_BRL"].mean()
geracao_total_mwh = df_filtrado["Geracao_Solar_Global_kWh"].sum() / 1000.0
perda_inv2_mwh = df_filtrado["Perda_Inv2_kWh"].sum() / 1000.0

k1, k2, k3, k4 = st.columns(4)
with k1:
    render_mint_kpi(
        formatar_brl(economia_total_anual),
        "Economia Anual Projetada",
        "Consolidado nas 6 frentes estratégicas",
    )
with k2:
    render_mint_kpi(
        "155 → 140 kW",
        "Demanda Ativa (Rua Açu 441)",
        "+ Contratação de 11 kW de Injeção",
    )
with k3:
    render_mint_kpi(
        f"{geracao_total_mwh:,.1f} MWh".replace(",", "X").replace(".", ",").replace("X", "."),
        "Geração Solar Auditada",
        f"UNISOL PB (324 kWp) + Natal · Perda Inv. 2: {perda_inv2_mwh:.1f} MWh",
    )
with k4:
    render_mint_kpi(
        formatar_brl(fatura_media_periodo),
        "Fatura Média Mensal (3 UCs)",
        "Agravada pelo esgotamento dos créditos SCEE",
    )

st.markdown("<br>", unsafe_allow_html=True)

# ------------------------------------------------------------------------------
# ABAS PRINCIPAIS DO DASHBOARD
# ------------------------------------------------------------------------------
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🎯 Plano de Ação (6 Frentes)",
    "📊 Demanda & Tarifação (441)",
    "⚡ Fator de Potência & Capacitores",
    "☀️ Usinas Solares & Rateio SCEE",
    "🧾 Auditoria de Faturas & Exportação",
])

# ==============================================================================
# ABA 1: PLANO DE AÇÃO (6 FRENTES ESTRATÉGICAS)
# ==============================================================================
with tab1:
    st.markdown(
        """
        <div class="lumus-card">
            <span class="lumus-tag">3 Unidades Consumidoras</span>
            <span class="lumus-tag">2 Usinas Solares (324 kWp UNISOL PB + Natal)</span>
            <span class="lumus-tag">Série Histórica Jan/2025 – Nov/2026</span>
            <div class="lumus-case-banner">
                ✔ Potencial de economia anual identificado: R$ 66.750,48/ano com payback imediato nas frentes contratuais
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_graf_frentes, col_resumo_frentes = st.columns([1.35, 1])

    with col_graf_frentes:
        df_frentes_ord = df_frentes.sort_values("Economia_Anual_BRL", ascending=True)
        fig_frentes = px.bar(
            df_frentes_ord,
            x="Economia_Anual_BRL",
            y="Frente",
            orientation="h",
            text=df_frentes_ord["Economia_Anual_BRL"].apply(formatar_brl),
            color_discrete_sequence=[LUMUS_COLORS["emerald"]],
        )
        fig_frentes.update_traces(textposition="outside", cliponaxis=False)
        fig_frentes.update_xaxes(title="Economia Anual Estimada (R$)", range=[0, 18500])
        fig_frentes.update_yaxes(title="")
        st.plotly_chart(
            aplicar_tema_plotly(fig_frentes, "Impacto Financeiro Anual por Frente de Otimização (R$)"),
            use_container_width=True,
        )

    with col_resumo_frentes:
        fig_pizza = px.pie(
            df_frentes,
            values="Economia_Anual_BRL",
            names="Frente",
            hole=0.58,
            color_discrete_sequence=PLOTLY_PALETTE,
        )
        fig_pizza.update_traces(textposition="inside", textinfo="percent")
        st.plotly_chart(
            aplicar_tema_plotly(fig_pizza, "Participação (%) na Economia Global"),
            use_container_width=True,
        )

    st.markdown("### Detalhamento Técnico das 6 Frentes Estratégicas")
    for idx in range(0, len(df_frentes), 2):
        c_left, c_right = st.columns(2)
        for col_atual, offset in [(c_left, 0), (c_right, 1)]:
            if idx + offset < len(df_frentes):
                row = df_frentes.iloc[idx + offset]
                with col_atual:
                    st.markdown(
                        f"""
                        <div class="lumus-front-card">
                            <div class="lumus-front-header">
                                <span class="lumus-front-badge">{row['Unidade']} · {row['Prioridade']}</span>
                                <span class="lumus-front-economy">{formatar_brl(row['Economia_Anual_BRL'])}/ano</span>
                            </div>
                            <div class="lumus-front-title">{row['Frente']}</div>
                            <div class="lumus-front-desc">
                                <b>Diagnóstico:</b> {row['Diagnostico']}<br>
                                <b>Ação Recomendada:</b> {row['Acao_Recomendada']}
                            </div>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )

# ==============================================================================
# ABA 2: ANÁLISE TARIFÁRIA & DEMANDA CONTRATADA (RUA AÇU 441)
# ==============================================================================
with tab2:
    st.markdown(
        """
        <div class="lumus-card">
            <span class="lumus-tag">Unidade Tirol — Rua Açu 441</span>
            <span class="lumus-tag">Grupo A · Modalidade Horossazonal Verde</span>
            <span class="lumus-tag">Demanda Ativa: 155 kW → 140 kW</span>
            <span class="lumus-tag">Demanda de Injeção: 0 kW → 11 kW</span>
            <p style="color:#475569; font-size:0.9rem; margin:0.4rem 0 0 0;">
                O pico máximo registrado na Unidade 441 desde janeiro de 2025 foi de <b>139 kW</b> (Mar/2026), mantendo uma folga ociosa paga mensalmente até os <b>155 kW</b> contratados. Paralelamente, a ausência de demanda de injeção contratada expõe a unidade a tarifas de ultrapassagem de injeção até <b>11 kW</b>.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Cálculos do Simulador de Demanda (Rua Açu 441)
    tarifa_demanda_kw = 28.50  # R$/kW-mês referência Grupo A Verde Cosern
    tolerancia_ultrapassagem = 1.05
    limite_sem_multa = demanda_ativa_sim * tolerancia_ultrapassagem

    economia_demanda_mensal = max(0.0, (155 - demanda_ativa_sim) * tarifa_demanda_kw)
    ultrapassagens_sim = (df_filtrado["Demanda_Medida_441_kW"] - demanda_ativa_sim).clip(lower=0)
    penalidade_ultrapassagem = (
        ultrapassagens_sim[df_filtrado["Demanda_Medida_441_kW"] > limite_sem_multa].sum()
        * (tarifa_demanda_kw * 2)
        / max(1, len(df_filtrado))
    )
    economia_liq_demanda_anual = (economia_demanda_mensal - penalidade_ultrapassagem) * 12

    s1, s2, s3 = st.columns(3)
    with s1:
        render_mint_kpi(
            f"{demanda_ativa_sim} kW",
            "Demanda Ativa Simulada",
            f"Limite sem multa (+5%): {limite_sem_multa:.1f} kW",
        )
    with s2:
        render_mint_kpi(
            formatar_brl(economia_liq_demanda_anual),
            "Impacto Anual Líquido (Ativa)",
            "Comparado ao contrato vigente de 155 kW",
        )
    with s3:
        render_mint_kpi(
            f"{demanda_inj_sim} kW",
            "Demanda de Injeção Simulada",
            "Cobre fluxo reverso máximo de 11,0 kW",
        )

    st.markdown("<br>", unsafe_allow_html=True)

    fig_demanda = go.Figure()
    fig_demanda.add_trace(
        go.Bar(
            x=df_filtrado["Mês"],
            y=df_filtrado["Demanda_Medida_441_kW"],
            name="Demanda Ativa Medida (kW)",
            marker_color=LUMUS_COLORS["emerald"],
        )
    )
    fig_demanda.add_trace(
        go.Scatter(
            x=df_filtrado["Mês"],
            y=df_filtrado["Demanda_Contratada_441_kW"],
            name="Contratada Atual (155 kW)",
            line=dict(color=LUMUS_COLORS["red"], width=2.5, dash="dash"),
        )
    )
    fig_demanda.add_trace(
        go.Scatter(
            x=df_filtrado["Mês"],
            y=[demanda_ativa_sim] * len(df_filtrado),
            name=f"Simulação Proposta ({demanda_ativa_sim} kW)",
            line=dict(color=LUMUS_COLORS["forest_bg"], width=3),
        )
    )
    fig_demanda.update_yaxes(title="Potência (kW)", range=[0, 175])
    st.plotly_chart(
        aplicar_tema_plotly(fig_demanda, "Histórico de Demanda Ativa Medida vs. Contratada — Unidade Rua Açu 441"),
        use_container_width=True,
    )

    fig_inj = go.Figure()
    fig_inj.add_trace(
        go.Bar(
            x=df_filtrado["Mês"],
            y=df_filtrado["Demanda_Injecao_Medida_441_kW"],
            name="Demanda de Injeção Registrada (kW)",
            marker_color=LUMUS_COLORS["emerald_light"],
        )
    )
    fig_inj.add_trace(
        go.Scatter(
            x=df_filtrado["Mês"],
            y=[demanda_inj_sim] * len(df_filtrado),
            name=f"Demanda de Injeção Proposta ({demanda_inj_sim} kW)",
            line=dict(color=LUMUS_COLORS["forest_bg"], width=2.5, dash="dot"),
        )
    )
    fig_inj.update_yaxes(title="Potência de Injeção (kW)", range=[0, 15])
    st.plotly_chart(
        aplicar_tema_plotly(fig_inj, "Perfil de Demanda de Injeção (GD) — Unidade Rua Açu 441"),
        use_container_width=True,
    )

# ==============================================================================
# ABA 3: FATOR DE POTÊNCIA & BANCO DE CAPACITORES
# ==============================================================================
with tab3:
    st.markdown(
        """
        <div class="lumus-alert-banner">
            <b>⚠️ Diagnóstico Crítico — Unidade Rua Açu 441:</b> O fator de potência operou abaixo do limite regulatório da ANEEL (<b>0,92</b>) em 22 dos 23 meses auditados, atingindo <b>0,87</b>. É obrigatória a <b>vistoria presencial do banco de capacitores</b> (verificação de contactores, fusíveis NH, células capacitivas desarmadas e controlador automático).
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_fp1, col_fp2 = st.columns([1.4, 1])

    with col_fp1:
        fig_fp = go.Figure()
        fig_fp.add_trace(
            go.Scatter(
                x=df_filtrado["Mês"],
                y=df_filtrado["FP_441"],
                mode="lines+markers",
                name="Rua Açu 441 (Crítico)",
                line=dict(color=LUMUS_COLORS["red"], width=3),
            )
        )
        fig_fp.add_trace(
            go.Scatter(
                x=df_filtrado["Mês"],
                y=df_filtrado["FP_429"],
                mode="lines+markers",
                name="Rua Açu 429",
                line=dict(color=LUMUS_COLORS["emerald"], width=2),
            )
        )
        fig_fp.add_trace(
            go.Scatter(
                x=df_filtrado["Mês"],
                y=df_filtrado["FP_Cruzeta"],
                mode="lines+markers",
                name="Cruzeta",
                line=dict(color=LUMUS_COLORS["slate_900"], width=2),
            )
        )
        fig_fp.add_hline(
            y=0.92,
            line_dash="dash",
            line_color=LUMUS_COLORS["forest_bg"],
            annotation_text="Limite Mínimo ANEEL (FP = 0,92)",
            annotation_position="top left",
        )
        fig_fp.update_yaxes(title="Fator de Potência (cos φ)", range=[0.84, 0.98])
        st.plotly_chart(
            aplicar_tema_plotly(fig_fp, "Evolução do Fator de Potência por Unidade (Jan/2025 – Nov/2026)"),
            use_container_width=True,
        )

    with col_fp2:
        fig_multa = px.bar(
            df_filtrado,
            x="Mês",
            y="Multa_Reativa_441_BRL",
            color_discrete_sequence=[LUMUS_COLORS["amber"]],
        )
        fig_multa.update_yaxes(title="Multa Reativa UFER/DMCR (R$)")
        st.plotly_chart(
            aplicar_tema_plotly(fig_multa, "Custo Mensal de Energia Reativa Excedente — UC 441"),
            use_container_width=True,
        )

    st.markdown(
        """
        <div class="lumus-card">
            <h4 style="margin-top:0;">📋 Checklist de Vistoria Presencial — Banco de Capacitores (Rua Açu 441)</h4>
            <ul style="color:#475569; font-size:0.9rem; margin-bottom:0;">
                <li><b>Inspeção termográfica e visual:</b> identificar células capacitivas estufadas, com vazamento ou disjuntores/fusíveis abertos.</li>
                <li><b>Parametrização do controlador de fator de potência:</b> ajustar target para <b>0,95 indutivo</b> e verificar a relação de transformação (TC) configurada.</li>
                <li><b>Análise de harmônicas:</b> avaliar influência de equipamentos médicos de diagnóstico por imagem e nobreaks sobre os bancos capacitivos.</li>
                <li><b>Impacto financeiro:</b> eliminação integral de <b>R$ 11.400,00/ano</b> em multas por excedente reativo.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ==============================================================================
# ABA 4: USINAS SOLARES (UNISOL PB 324 kWp & NATAL) + RATEIO SCEE
# ==============================================================================
with tab4:
    st.markdown(
        """
        <div class="lumus-card">
            <span class="lumus-tag">Usina Cruzeta — UNISOL PB (324 kWp)</span>
            <span class="lumus-tag">Usina Natal (Tirol)</span>
            <span class="lumus-tag">Monitoramento iSolarCloud</span>
            <span class="lumus-tag">Reordenamento SCEE (Posto de Ponta)</span>
            <p style="color:#475569; font-size:0.9rem; margin:0.4rem 0 0 0;">
                A integração entre faturas Cosern e telemetria <b>iSolarCloud</b> revelou dois pontos críticos: (1) <b>queda severa de desempenho no Inversor 2</b> da usina de Cruzeta e (2) <b>esgotamento total do banco de créditos SCEE</b> em meados de 2026, elevando bruscamente o valor das faturas nas três unidades.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col_solar1, col_solar2 = st.columns(2)

    with col_solar1:
        fig_inv = go.Figure()
        fig_inv.add_trace(
            go.Scatter(
                x=df_filtrado["Mês"],
                y=df_filtrado["Geracao_Inv1_Cruzeta_kWh"],
                mode="lines+markers",
                name="Inversor 1 — Cruzeta (Referência)",
                line=dict(color=LUMUS_COLORS["emerald"], width=3),
            )
        )
        fig_inv.add_trace(
            go.Scatter(
                x=df_filtrado["Mês"],
                y=df_filtrado["Geracao_Inv2_Cruzeta_kWh"],
                mode="lines+markers",
                name="Inversor 2 — Cruzeta (Degradado)",
                line=dict(color=LUMUS_COLORS["red"], width=3),
            )
        )
        if recuperacao_inv2_pct > 0:
            inv2_recuperado = df_filtrado["Geracao_Inv2_Cruzeta_kWh"] + (
                df_filtrado["Perda_Inv2_kWh"] * (recuperacao_inv2_pct / 100.0)
            )
            fig_inv.add_trace(
                go.Scatter(
                    x=df_filtrado["Mês"],
                    y=inv2_recuperado,
                    mode="lines",
                    name=f"Inversor 2 Simulado (+{recuperacao_inv2_pct}%)",
                    line=dict(color=LUMUS_COLORS["forest_bg"], width=2.5, dash="dash"),
                )
            )
        fig_inv.update_yaxes(title="Geração Mensal (kWh)")
        st.plotly_chart(
            aplicar_tema_plotly(fig_inv, "iSolarCloud: Inversor 1 vs. Inversor 2 — Usina Cruzeta (324 kWp)"),
            use_container_width=True,
        )

    with col_solar2:
        fig_saldo = go.Figure()
        fig_saldo.add_trace(
            go.Scatter(
                x=df_filtrado["Mês"],
                y=df_filtrado["Saldo_Creditos_SCEE_kWh"],
                fill="tozeroy",
                mode="lines+markers",
                name="Saldo Acumulado SCEE (kWh)",
                line=dict(color=LUMUS_COLORS["forest_bg"], width=2.5),
                fillcolor="rgba(16, 185, 129, 0.22)",
            )
        )
        fig_saldo.add_trace(
            go.Bar(
                x=df_filtrado["Mês"],
                y=df_filtrado["Fatura_Total_Global_BRL"],
                name="Fatura Global Consolidada (R$)",
                marker_color=LUMUS_COLORS["amber"],
                opacity=0.65,
                yaxis="y2",
            )
        )
        fig_saldo.update_layout(
            yaxis=dict(title="Saldo de Créditos (kWh)"),
            yaxis2=dict(title="Fatura Global (R$)", overlaying="y", side="right", showgrid=False),
        )
        st.plotly_chart(
            aplicar_tema_plotly(fig_saldo, "Esgotamento dos Créditos SCEE vs. Escalada das Faturas"),
            use_container_width=True,
        )

    # Balanço Energético Global: Geração vs Consumo
    fig_balanco = go.Figure()
    fig_balanco.add_trace(
        go.Bar(
            x=df_filtrado["Mês"],
            y=df_filtrado["Consumo_Total_Global_kWh"],
            name="Consumo Global (3 UCs) [kWh]",
            marker_color=LUMUS_COLORS["slate_900"],
        )
    )
    fig_balanco.add_trace(
        go.Bar(
            x=df_filtrado["Mês"],
            y=df_filtrado["Geracao_Solar_Global_kWh"],
            name="Geração Solar Global (Cruzeta + Natal) [kWh]",
            marker_color=LUMUS_COLORS["emerald"],
        )
    )
    fig_balanco.update_layout(barmode="group")
    fig_balanco.update_yaxes(title="Energia (kWh)")
    st.plotly_chart(
        aplicar_tema_plotly(fig_balanco, "Balanço Energético Consolidado — Consumo vs. Geração Solar (kWh)"),
        use_container_width=True,
    )

    st.markdown("### Simulador de Reordenamento do Rateio SCEE (Priorização de Ponta)")
    r1, r2, r3 = st.columns(3)
    with r1:
        pct_441 = st.number_input("Rateio Rua Açu 441 — Prioridade Ponta (%)", min_value=0, max_value=100, value=62)
    with r2:
        pct_cruzeta = st.number_input("Rateio Unidade Cruzeta (%)", min_value=0, max_value=100, value=23)
    with r3:
        pct_429 = st.number_input("Rateio Rua Açu 429 (%)", min_value=0, max_value=100, value=15)

    soma_rateio = pct_441 + pct_cruzeta + pct_429
    if soma_rateio != 100:
        st.warning(f"A soma dos percentuais de rateio está em **{soma_rateio}%**. Ajuste para totalizar **100%**.")
    else:
        st.success(
            f"Rateio validado (100%): **62% Rua Açu 441 (Ponta)** · **23% Cruzeta** · **15% Rua Açu 429** — economia estimada de **R$ 15.200,00/ano**."
        )

# ==============================================================================
# ABA 5: AUDITORIA DE FATURAS COSERN & EXPORTAÇÃO
# ==============================================================================
with tab5:
    st.markdown(
        """
        <div class="lumus-card">
            <h4 style="margin-top:0;">🧾 Inconsistências de Faturamento e Parcelamentos Auditados (Cosern)</h4>
            <p style="color:#475569; font-size:0.9rem; margin-bottom:0;">
                Relação de lançamentos atípicos, falhas de compensação SCEE e parcelamentos sem justificativa identificados nas faturas desde 2025, passíveis de contestação formal junto à Neoenergia Cosern.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.dataframe(df_inconsistencias, use_container_width=True, hide_index=True)

    st.markdown("### Base Histórica Consolidada (Jan/2025 – Nov/2026)")
    st.dataframe(df_filtrado, use_container_width=True, hide_index=True)

    csv_export = df_filtrado.to_csv(index=False, sep=";", decimal=",").encode("utf-8-sig")
    st.download_button(
        label="📥 Exportar Base Consolidada da Auditoria (CSV)",
        data=csv_export,
        file_name="auditoria_energetica_clinica_nefron_lumus.csv",
        mime="text/csv",
    )

# ------------------------------------------------------------------------------
# SEÇÃO VERDE FLORESTA PROFUNDO ("DIAGNÓSTICO EM NÚMEROS") & RODAPÉ
# ------------------------------------------------------------------------------
render_forest_impact(
    titulo_normal="Diagnóstico Clínica Néfron em",
    titulo_destaque="Números",
    subtitulo="Consolidado técnico das unidades de Natal (Tirol — 441 e 429) e Cruzeta (Usina UNISOL PB 324 kWp).",
    itens=[
        {
            "valor": "R$ 66.750,48",
            "titulo": "Economia Anual Projetada",
            "desc": "Soma das 6 frentes de otimização tarifária e técnica",
        },
        {
            "valor": "155 → 140 kW",
            "titulo": "Ajuste Demanda Ativa (441)",
            "desc": "+ Contratação de 11 kW de demanda de injeção",
        },
        {
            "valor": "324 kWp",
            "titulo": "Usina UNISOL PB (Cruzeta)",
            "desc": "Recuperação de performance do Inversor 2 (iSolarCloud)",
        },
        {
            "valor": "FP ≥ 0,92",
            "titulo": "Adequação Reativa (UC 441)",
            "desc": "Vistoria do banco de capacitores e fim das multas",
        },
    ],
)

render_lumus_footer()