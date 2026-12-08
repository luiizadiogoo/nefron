import streamlit as st
import plotly.graph_objects as go

# Paleta oficial LUMUS Engenharia Elétrica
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
}

PLOTLY_PALETTE = [
    "#10B981",  # Verde Esmeralda Lumus (Principal)
    "#062E22",  # Verde Floresta Profundo
    "#34D399",  # Verde Menta Vibrante
    "#0F172A",  # Slate Escuro
    "#F59E0B",  # Âmbar (Alerta / Ultrapassagem / Reativo)
    "#EF4444",  # Vermelho (Crítico / Multa)
]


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
            padding-top: 1.5rem;
            padding-bottom: 2rem;
            max-width: 1280px;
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
            padding: 1.75rem 2rem;
            margin-bottom: 1.5rem;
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
            padding: 0.3rem 0.75rem;
            border-radius: 999px;
            margin-bottom: 0.65rem;
        }

        .lumus-hero-title {
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-size: 1.85rem;
            font-weight: 800;
            line-height: 1.15;
            color: #0F172A;
            margin: 0 0 0.45rem 0;
        }

        .lumus-hero-title span {
            color: #10B981;
        }

        .lumus-hero-sub {
            color: #475569;
            font-size: 0.95rem;
            margin: 0;
            max-width: 680px;
        }

        /* Cards KPI Verde Menta (estilo Hero do site) */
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
            font-size: 1.65rem;
            font-weight: 800;
            color: #065F46;
            line-height: 1.15;
            margin-bottom: 0.25rem;
        }

        .lumus-mint-label {
            font-size: 0.82rem;
            font-weight: 600;
            color: #047857;
        }

        .lumus-mint-delta {
            font-size: 0.75rem;
            color: #475569;
            margin-top: 0.35rem;
        }

        /* Card Branco Padrão (estilo Eixos de Atuação & Cases) */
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

        /* Faixa Verde Esmeralda de Economia (estilo Cases de Sucesso) */
        .lumus-case-banner {
            background: #10B981;
            color: #FFFFFF;
            font-family: 'Plus Jakarta Sans', sans-serif;
            font-weight: 700;
            font-size: 0.95rem;
            text-align: center;
            padding: 0.65rem 1rem;
            border-radius: 10px;
            margin: 0.75rem 0 1rem 0;
        }

        /* Seção Verde Floresta Profundo (estilo "Lumus em Números") */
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
            font-size: 1.65rem;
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
            gap: 0.5rem;
            background-color: #FFFFFF;
            padding: 0.4rem;
            border-radius: 12px;
            border: 1px solid #E2E8F0;
        }

        .stTabs [data-baseweb="tab"] {
            border-radius: 8px;
            font-weight: 600;
            color: #475569;
            padding: 0.5rem 1rem;
        }

        .stTabs [aria-selected="true"] {
            background-color: #10B981 !important;
            color: #FFFFFF !important;
        }

        /* Botões principais */
        .stButton > button {
            background-color: #10B981;
            color: #FFFFFF;
            border: none;
            border-radius: 10px;
            font-weight: 600;
            padding: 0.55rem 1.2rem;
            transition: background-color 0.2s ease;
        }

        .stButton > button:hover {
            background-color: #059669;
            color: #FFFFFF;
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
        <div style="width:40px; height:40px; border-radius:10px; background:linear-gradient(135deg, #10B981 0%, #059669 100%); display:flex; align-items:center; justify-content:center; box-shadow:0 6px 14px rgba(16,185,129,0.28);">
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


def render_lumus_header(cliente: str, subtitulo: str, badge: str = "DIAGNÓSTICO & EFICIÊNCIA ENERGÉTICA"):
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


def render_forest_impact(titulo_normal: str, titulo_destaque: str, subtitulo: str, itens: list[dict]):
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
            <div style="font-size:0.72rem; font-weight:700; letter-spacing:0.1em; color:#34D399; text-transform:uppercase;">RESULTADOS DO DIAGNÓSTICO</div>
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
        margin=dict(l=20, r=20, t=50 if titulo else 25, b=20),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1,
            bgcolor="rgba(255,255,255,0.8)",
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
                <div style="color:#F8FAFC; font-weight:600;">Eficiência e Segurança Energética</div>
                <div>+250 projetos entregues · +130 clientes atendidos · +R$ 5 milhões economizados</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )