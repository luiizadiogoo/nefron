import io

import streamlit as st
import pandas as pd
import plotly.graph_objects as go

# ==============================================================================
# 1. CONFIGURAÇÃO
# ==============================================================================
st.set_page_config(
    page_title="Clínica Néfron | LUMUS Engenharia Elétrica",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

C = {
    "ink": "#0B1F18",
    "forest": "#062E22",
    "forest2": "#0D3D2E",
    "emerald": "#10B981",
    "emerald_d": "#059669",
    "emerald_l": "#34D399",
    "mint": "#ECFDF5",
    "paper": "#F5F8F6",
    "line": "#E3E9E6",
    "muted": "#5B6B64",
    "amber": "#F59E0B",
    "red": "#E5484D",
}
PLOT_CFG = {"displayModeBar": False}

ORDEM_MESES = {
    "jan": 1, "fev": 2, "mar": 3, "abr": 4, "mai": 5, "jun": 6,
    "jul": 7, "ago": 8, "set": 9, "out": 10, "nov": 11, "dez": 12,
}


def render_html(html_str: str):
    """Remove indentação/linhas vazias para o Markdown não transformar HTML em bloco de código."""
    limpo = "\n".join(l.lstrip() for l in html_str.splitlines() if l.strip())
    st.markdown(limpo, unsafe_allow_html=True)


def brl(v: float) -> str:
    return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def brl0(v: float) -> str:
    return f"R$ {v:,.0f}".replace(",", ".")


def num(v: float, casas: int = 1) -> str:
    return f"{v:,.{casas}f}".replace(",", "X").replace(".", ",").replace("X", ".")


# ==============================================================================
# 2. SISTEMA DE DESIGN (CSS)
# ==============================================================================
def inject_css():
    render_html(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,500;12..96,700;12..96,800&family=Inter:wght@400;500;600&display=swap');

        :root{
            --ink:#0B1F18; --forest:#062E22; --forest2:#0D3D2E;
            --emerald:#10B981; --emerald-d:#059669; --emerald-l:#34D399;
            --mint:#ECFDF5; --paper:#F5F8F6; --line:#E3E9E6; --muted:#5B6B64;
            --amber:#F59E0B; --red:#E5484D;
        }
        html, body, [class*="css"], .stApp { font-family:'Inter',sans-serif; color:var(--ink); }
        .stApp { background:var(--paper); }
        h1,h2,h3,h4 { font-family:'Bricolage Grotesque',sans-serif !important; letter-spacing:-0.025em; color:var(--ink); }
        .block-container { max-width:1280px; padding-top:1.2rem; padding-bottom:2rem; }

        /* Limpa elementos padrão sem esconder o botão de abrir a sidebar */
        #MainMenu, footer, [data-testid="stDecoration"] { display:none !important; }
        header[data-testid="stHeader"] { background:transparent; }

        /* ---------- Barra superior ---------- */
        .topbar { display:flex; justify-content:space-between; align-items:center; padding:0.2rem 0.25rem 1rem; }
        .topbar-meta { color:var(--muted); font-size:0.82rem; }
        .topbar-meta b { color:var(--ink); font-weight:600; }

        /* ---------- Hero ---------- */
        .hero {
            position:relative; overflow:hidden; border-radius:24px; color:#fff;
            background:
              radial-gradient(900px 420px at 92% -10%, rgba(16,185,129,.38) 0%, transparent 60%),
              radial-gradient(600px 400px at -5% 110%, rgba(52,211,153,.14) 0%, transparent 60%),
              linear-gradient(160deg,#0A4231 0%,#062E22 55%,#041E16 100%);
            padding:2.4rem 2.6rem 0; margin-bottom:1.6rem;
            box-shadow:0 30px 60px -30px rgba(6,46,34,.55);
            animation:heroIn .7s cubic-bezier(.2,.7,.2,1) both;
        }
        @keyframes heroIn { from{opacity:0; transform:translateY(10px);} to{opacity:1; transform:none;} }
        .hero-grid { display:grid; grid-template-columns:1.05fr 1fr; gap:2.2rem; align-items:center; }
        .hero-kicker { color:#A7F3D0; font-size:0.86rem; font-weight:500; margin-bottom:0.9rem; }
        .hero h1 { color:#fff !important; font-size:2.55rem; line-height:1.06; font-weight:800; margin:0 0 1rem; }
        .hero h1 .big {
            display:inline-block; color:#34D399; font-size:1.18em;
            font-variant-numeric:tabular-nums;
        }
        .hero-sub { color:#C7DBD2; font-size:0.98rem; line-height:1.55; max-width:520px; margin:0; }
        .hero-chart { background:rgba(255,255,255,.045); border:1px solid rgba(167,243,208,.16); border-radius:18px; padding:1rem 1.1rem .5rem; backdrop-filter:blur(4px); }
        .hero-chart-head { display:flex; justify-content:space-between; align-items:baseline; gap:.5rem; margin-bottom:.1rem; }
        .hero-chart-head span:first-child { font-size:.82rem; color:#C7DBD2; }
        .hero-chart-head span:last-child { font-family:'Bricolage Grotesque',sans-serif; font-weight:700; color:#FCD34D; font-size:.9rem; }

        .hero-strip { display:grid; grid-template-columns:repeat(4,1fr); margin:2.2rem -2.6rem 0; border-top:1px solid rgba(167,243,208,.16); background:rgba(0,0,0,.18); }
        .hero-stat { padding:1.15rem 1.6rem; border-right:1px solid rgba(167,243,208,.12); }
        .hero-stat:last-child { border-right:none; }
        .hero-stat b { display:block; font-family:'Bricolage Grotesque',sans-serif; font-size:1.45rem; font-weight:800; color:#fff; font-variant-numeric:tabular-nums; line-height:1.15; }
        .hero-stat span { display:block; font-size:.8rem; color:#A7C9BB; margin-top:.2rem; }

        /* ---------- Títulos de seção ---------- */
        .sec-head { margin:1.4rem 0 .7rem; }
        .sec-head h3 { font-size:1.28rem; font-weight:700; margin:0; }
        .sec-head p { color:var(--muted); font-size:.88rem; margin:.15rem 0 0; max-width:760px; }

        /* ---------- Faixa de indicadores ---------- */
        .kpis { display:grid; grid-template-columns:repeat(auto-fit,minmax(190px,1fr)); background:#fff; border:1px solid var(--line); border-radius:16px; overflow:hidden; margin:.4rem 0 1.1rem; }
        .kpi { padding:1.05rem 1.3rem; border-right:1px solid var(--line); }
        .kpi:last-child { border-right:none; }
        .kpi b { display:block; font-family:'Bricolage Grotesque',sans-serif; font-size:1.55rem; font-weight:800; color:var(--forest); line-height:1.15; font-variant-numeric:tabular-nums; }
        .kpi span { display:block; font-size:.82rem; font-weight:600; color:var(--ink); margin-top:.15rem; }
        .kpi small { display:block; font-size:.76rem; color:var(--muted); margin-top:.2rem; }
        .kpi.warn b { color:#B45309; } .kpi.bad b { color:var(--red); }

        /* ---------- Gráficos em contêiner ---------- */
        [data-testid="stVerticalBlockBorderWrapper"] {
            background:#fff; border:1px solid var(--line) !important; border-radius:18px !important;
            box-shadow:0 1px 0 rgba(11,31,24,.02);
        }
        .chips { display:flex; flex-wrap:wrap; gap:1rem; font-size:.78rem; color:var(--muted); margin:.1rem 0 .2rem; }
        .chips i { display:inline-block; width:10px; height:10px; border-radius:3px; margin-right:.4rem; vertical-align:-1px; }

        /* ---------- Plano de ação: lista tipo extrato ---------- */
        .ledger { background:#fff; border:1px solid var(--line); border-radius:18px; overflow:hidden; }
        .lrow { border-bottom:1px solid var(--line); }
        .lrow:last-child { border-bottom:none; }
        .lrow summary { list-style:none; cursor:pointer; display:grid; grid-template-columns:1.7fr 1.1fr 1fr; gap:1.2rem; align-items:center; padding:1.05rem 1.4rem; }
        .lrow summary::-webkit-details-marker { display:none; }
        .lrow summary:hover { background:#FAFCFB; }
        .lrow[open] summary { background:var(--mint); }
        .l-title { font-family:'Bricolage Grotesque',sans-serif; font-weight:700; font-size:1.02rem; line-height:1.25; }
        .l-unit { color:var(--muted); font-size:.8rem; margin-top:.15rem; }
        .pill { display:inline-block; font-size:.73rem; font-weight:600; padding:.18rem .6rem; border-radius:999px; }
        .pill.imediata { background:#D1FAE5; color:#065F46; }
        .pill.alta { background:#FEF3C7; color:#92400E; }
        .l-inv { color:var(--muted); font-size:.78rem; margin-top:.3rem; }
        .l-val { text-align:right; }
        .l-val b { font-family:'Bricolage Grotesque',sans-serif; font-size:1.12rem; font-weight:800; color:var(--forest); font-variant-numeric:tabular-nums; }
        .l-bar { height:6px; border-radius:99px; background:#E8F0EC; margin-top:.45rem; overflow:hidden; }
        .l-bar div { height:100%; border-radius:99px; background:linear-gradient(90deg,var(--emerald-l),var(--emerald-d)); }
        .l-body { padding:.2rem 1.4rem 1.2rem; display:grid; grid-template-columns:1fr 1fr; gap:1.6rem; background:var(--mint); font-size:.88rem; line-height:1.55; color:#244036; }
        .l-body h5 { font-family:'Inter',sans-serif; font-size:.78rem; font-weight:600; color:var(--emerald-d); margin:0 0 .25rem; }

        /* ---------- Alerta e checklist ---------- */
        .alert { display:flex; gap:.9rem; background:#FFFBEB; border:1px solid #FDE68A; border-radius:16px; padding:1rem 1.3rem; color:#7C4A03; font-size:.9rem; line-height:1.5; margin:.3rem 0 1rem; }
        .alert .ic { font-size:1.3rem; line-height:1.2; }
        .checks { display:grid; grid-template-columns:repeat(auto-fit,minmax(250px,1fr)); gap:1rem; margin-top:.4rem; }
        .check { background:#fff; border:1px solid var(--line); border-radius:14px; padding:1rem 1.2rem; font-size:.86rem; line-height:1.5; color:#33473f; }
        .check b { display:block; font-family:'Bricolage Grotesque',sans-serif; font-size:.98rem; color:var(--ink); margin-bottom:.25rem; }
        .check b::before { content:"✓"; display:inline-grid; place-items:center; width:20px; height:20px; border-radius:6px; background:var(--emerald); color:#fff; font-size:.75rem; margin-right:.5rem; }

        .note { display:flex; gap:.7rem; background:var(--mint); border:1px solid #A7F3D0; color:#14513d; border-radius:14px; padding:.75rem 1.1rem; font-size:.86rem; line-height:1.5; margin:.3rem 0 .9rem; }

        /* ---------- Streamlit: abas ---------- */
        .stTabs [data-baseweb="tab-list"] { gap:.2rem; border-bottom:1px solid var(--line); background:transparent; padding:0; }
        .stTabs [data-baseweb="tab"] { background:transparent; border-radius:10px 10px 0 0; font-weight:600; color:var(--muted); padding:.7rem 1.05rem; height:auto; }
        .stTabs [data-baseweb="tab"]:hover { color:var(--ink); background:rgba(16,185,129,.06); }
        .stTabs [aria-selected="true"] { color:var(--forest) !important; background:transparent !important; }
        .stTabs [data-baseweb="tab-highlight"] { background:var(--emerald) !important; height:3px; }
        .stTabs [data-baseweb="tab-border"] { display:none; }

        /* ---------- Streamlit: botões, inputs, sidebar ---------- */
        .stButton > button, .stDownloadButton > button {
            background:var(--forest); color:#fff; border:1px solid var(--forest); border-radius:12px; font-weight:600; padding:.55rem 1.2rem; transition:all .15s ease;
        }
        .stButton > button:hover, .stDownloadButton > button:hover { background:var(--emerald-d); border-color:var(--emerald-d); color:#fff; transform:translateY(-1px); }
        .stButton > button:focus-visible, input:focus-visible { outline:3px solid rgba(16,185,129,.4) !important; outline-offset:2px; }
        section[data-testid="stSidebar"] { background:#fff; border-right:1px solid var(--line); }
        section[data-testid="stSidebar"] h3 { font-size:1rem; margin:.2rem 0 .6rem; }
        [data-testid="stDataFrame"] { border:1px solid var(--line); border-radius:14px; overflow:hidden; }
        [data-testid="stExpander"] { border:1px solid var(--line); border-radius:14px; background:#fff; }

        /* ---------- Login ---------- */
        .login { border-radius:24px; padding:2.2rem 2.2rem 1.6rem; color:#fff; margin-top:3rem;
            background:radial-gradient(500px 300px at 100% 0%, rgba(16,185,129,.35), transparent 60%), linear-gradient(160deg,#0A4231,#062E22 60%,#041E16);
            box-shadow:0 40px 70px -35px rgba(6,46,34,.7); }
        .login h2 { color:#fff !important; font-size:1.7rem; margin:1.4rem 0 .4rem; font-weight:800; }
        .login p { color:#C7DBD2; font-size:.9rem; line-height:1.55; margin:0 0 .4rem; }

        /* ---------- Rodapé ---------- */
        .footer { background:var(--ink); color:#8DA399; border-radius:20px; padding:1.6rem 2rem; margin-top:2.2rem; display:flex; flex-wrap:wrap; justify-content:space-between; align-items:center; gap:1rem; font-size:.8rem; line-height:1.6; }
        .footer b { color:#F1F5F3; font-weight:600; }

        @media (max-width:900px){
            .hero{ padding:1.6rem 1.3rem 0; } .hero h1{ font-size:1.85rem; }
            .hero-grid{ grid-template-columns:1fr; }
            .hero-strip{ grid-template-columns:1fr 1fr; margin:1.6rem -1.3rem 0; }
            .lrow summary{ grid-template-columns:1fr; gap:.5rem; } .l-val{ text-align:left; }
            .l-body{ grid-template-columns:1fr; }
        }
        @media (prefers-reduced-motion:reduce){ .hero{ animation:none; } }
        </style>
        """
    )


# ==============================================================================
# 3. COMPONENTES
# ==============================================================================
def logo_html(dark: bool = False) -> str:
    t = "#FFFFFF" if dark else "#0B1F18"
    s = "#8DA399" if dark else "#5B6B64"
    return (
        '<div style="display:flex;align-items:center;gap:.7rem;">'
        '<div style="width:40px;height:40px;border-radius:11px;background:linear-gradient(135deg,#34D399,#059669);display:grid;place-items:center;box-shadow:0 8px 18px rgba(16,185,129,.3);">'
        '<svg width="21" height="21" viewBox="0 0 24 24"><path d="M13 2L4 14H11L10 22L20 10H13L13 2Z" fill="#fff"/></svg></div>'
        f'<div><div style="font-family:\'Bricolage Grotesque\',sans-serif;font-weight:800;font-size:1.2rem;letter-spacing:.04em;color:{t};line-height:1;">LUMUS</div>'
        f'<div style="font-size:.6rem;font-weight:600;letter-spacing:.14em;color:{s};margin-top:3px;">ENGENHARIA ELÉTRICA</div></div></div>'
    )


def secao(titulo: str, legenda: str = ""):
    p = f"<p>{legenda}</p>" if legenda else ""
    render_html(f'<div class="sec-head"><h3>{titulo}</h3>{p}</div>')


def kpis(itens: list):
    """itens: (valor, rótulo, detalhe, tom) — tom: '', 'warn' ou 'bad'."""
    html = ""
    for valor, rotulo, detalhe, *tom in itens:
        cls = f"kpi {tom[0]}" if tom and tom[0] else "kpi"
        det = f"<small>{detalhe}</small>" if detalhe else ""
        html += f'<div class="{cls}"><b>{valor}</b><span>{rotulo}</span>{det}</div>'
    render_html(f'<div class="kpis">{html}</div>')


def nota(texto: str):
    render_html(f'<div class="note"><div>ℹ️</div><div>{texto}</div></div>')


def legenda(itens: list):
    html = "".join(f'<span><i style="background:{c}"></i>{t}</span>' for c, t in itens)
    render_html(f'<div class="chips">{html}</div>')


def sparkline_svg(valores, rotulos, idx_marca=None, w=560, h=190) -> str:
    pl, pr, pt, pb = 10, 10, 34, 28
    vmin, vmax = 0, (max(valores) * 1.08) if valores and max(valores) > 0 else 1
    n = len(valores)
    xs = [pl + i * (w - pl - pr) / max(1, n - 1) for i in range(n)]
    ys = [pt + (1 - (v - vmin) / (vmax - vmin)) * (h - pt - pb) for v in valores]
    linha = " ".join(f"{'M' if i == 0 else 'L'}{x:.1f},{y:.1f}" for i, (x, y) in enumerate(zip(xs, ys)))
    area = f"{linha} L{xs[-1]:.1f},{h - pb} L{xs[0]:.1f},{h - pb} Z"
    marca = ""
    if idx_marca is not None and 0 <= idx_marca < n:
        mx, my = xs[idx_marca], ys[idx_marca]
        ancora = "end" if idx_marca > n * 0.6 else "start"
        tx = mx - 8 if ancora == "end" else mx + 8
        marca = (
            f'<line x1="{mx:.1f}" x2="{mx:.1f}" y1="{pt - 10}" y2="{h - pb}" stroke="#FCD34D" stroke-width="1.2" stroke-dasharray="3 4"/>'
            f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="5" fill="#FCD34D" stroke="#062E22" stroke-width="2"/>'
            f'<text x="{tx:.1f}" y="{pt - 14}" text-anchor="{ancora}" font-size="11" font-weight="600" fill="#FCD34D">Créditos SCEE zerados · {rotulos[idx_marca]}</text>'
        )
    return (
        f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Evolução da fatura mensal">'
        '<defs><linearGradient id="sg" x1="0" x2="0" y1="0" y2="1">'
        '<stop offset="0" stop-color="#34D399" stop-opacity=".45"/><stop offset="1" stop-color="#34D399" stop-opacity="0"/></linearGradient></defs>'
        f'<path d="{area}" fill="url(#sg)"/>'
        f'<path d="{linha}" fill="none" stroke="#34D399" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"/>'
        f'{marca}'
        f'<circle cx="{xs[-1]:.1f}" cy="{ys[-1]:.1f}" r="4.5" fill="#fff"/>'
        f'<text x="{xs[0]:.1f}" y="{h - 8}" font-size="11" fill="#8DB5A4">{rotulos[0]}</text>'
        f'<text x="{xs[-1]:.1f}" y="{h - 8}" font-size="11" fill="#8DB5A4" text-anchor="end">{rotulos[-1]}</text>'
        '</svg>'
    )


def tema(fig: go.Figure, altura: int = 360) -> go.Figure:
    fig.update_layout(
        height=altura,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", color=C["muted"], size=12),
        margin=dict(l=6, r=6, t=14 if fig.layout.showlegend is False else 72, b=6),
        legend=dict(orientation="h", yanchor="bottom", y=1.02, x=0, bgcolor="rgba(0,0,0,0)"),
        hovermode="x unified",
        hoverlabel=dict(bgcolor=C["forest"], font_color="#fff", bordercolor=C["forest"], font_size=12),
        bargap=0.32,
    )
    fig.update_xaxes(showgrid=False, showline=True, linecolor=C["line"], ticks="", tickfont=dict(size=11))
    fig.update_yaxes(gridcolor="#EEF3F0", zeroline=False, ticks="", tickfont=dict(size=11))
    return fig


def grafico(fig: go.Figure):
    st.plotly_chart(fig, width="stretch", config=PLOT_CFG)


# ==============================================================================
# 4. ACESSO
# ==============================================================================
def verificar_autenticacao() -> bool:
    if st.session_state.get("autenticado", False):
        return True

    _, centro, _ = st.columns([1, 1.15, 1])
    with centro:
        render_html(
            f"""
            <div class="login">
                {logo_html(dark=True)}
                <h2>Auditoria energética da Clínica Néfron</h2>
                <p>Digite a credencial técnica fornecida pela LUMUS para acessar os indicadores das unidades de Natal (Tirol) e Cruzeta.</p>
            </div>
            """
        )
        with st.form("form_login", border=False):
            senha = st.text_input(
                "Senha de acesso", type="password", placeholder="Senha do projeto", label_visibility="collapsed"
            )
            enviado = st.form_submit_button("Entrar no diagnóstico", width="stretch")
            if enviado:
                validas = {"nefron2026", "lumus2026", "nefron", "lumus"}
                try:
                    if "APP_PASSWORD" in st.secrets:
                        validas.add(str(st.secrets["APP_PASSWORD"]))
                except Exception:
                    pass
                if senha.strip().lower() in validas:
                    st.session_state["autenticado"] = True
                    st.rerun()
                else:
                    st.error("Senha incorreta. Use a senha que consta no relatório técnico.")
    return False


# ==============================================================================
# 5. DADOS (JAN/2025 – NOV/2026)
# ==============================================================================
COLS_OBRIG = [
    "Mês", "Demanda_Medida_441_kW", "Demanda_Injecao_Medida_441_kW",
    "FP_441", "FP_429", "FP_Cruzeta", "Multa_Reativa_441_BRL",
    "Consumo_Ponta_441_kWh", "Consumo_FPonta_441_kWh", "Consumo_429_kWh", "Consumo_Cruzeta_kWh",
    "Fatura_441_BRL", "Fatura_429_BRL", "Fatura_Cruzeta_BRL",
    "Geracao_Inv1_Cruzeta_kWh", "Geracao_Inv2_Cruzeta_kWh", "Geracao_Usina_Natal_kWh",
    "Saldo_Creditos_SCEE_kWh",
]
CONSTANTES = {"Demanda_Contratada_441_kW": 155, "Demanda_Proposta_441_kW": 140, "Demanda_Injecao_Proposta_kW": 11}


def chave_mes(mes_str: str) -> tuple:
    parte_m, parte_a = mes_str.split("/")
    return (int("20" + parte_a), ORDEM_MESES.get(parte_m.lower(), 0))


def calcular_derivados(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["Consumo_Total_Global_kWh"] = df["Consumo_Ponta_441_kWh"] + df["Consumo_FPonta_441_kWh"] + df["Consumo_429_kWh"] + df["Consumo_Cruzeta_kWh"]
    df["Geracao_Cruzeta_Total_kWh"] = df["Geracao_Inv1_Cruzeta_kWh"] + df["Geracao_Inv2_Cruzeta_kWh"]
    df["Geracao_Solar_Global_kWh"] = df["Geracao_Cruzeta_Total_kWh"] + df["Geracao_Usina_Natal_kWh"]
    df["Fatura_Total_Global_BRL"] = df["Fatura_441_BRL"] + df["Fatura_429_BRL"] + df["Fatura_Cruzeta_BRL"]
    df["Perda_Inv2_kWh"] = (df["Geracao_Inv1_Cruzeta_kWh"] - df["Geracao_Inv2_Cruzeta_kWh"]).clip(lower=0)
    return df


def ler_upload(arquivo):
    """Lê .csv/.xlsx e valida. Retorna (DataFrame, None) ou (None, mensagem de erro)."""
    try:
        if arquivo.name.lower().endswith(".csv"):
            bruto = arquivo.getvalue().decode("utf-8-sig")
            sep = ";" if bruto.count(";") >= bruto.count(",") else ","
            up = pd.read_csv(io.StringIO(bruto), sep=sep, decimal="," if sep == ";" else ".")
        else:
            up = pd.read_excel(arquivo)
    except Exception as e:
        return None, f"Não consegui ler o arquivo ({e.__class__.__name__}). Use o modelo CSV da barra lateral."
    up.columns = [str(c).strip() for c in up.columns]
    faltam = [c for c in COLS_OBRIG if c not in up.columns]
    if faltam:
        return None, "Faltam colunas: " + ", ".join(faltam[:5]) + (" …" if len(faltam) > 5 else "") + ". Baixe o modelo para ver o formato."
    up["Mês"] = up["Mês"].astype(str).str.strip()
    ruins = up.loc[~up["Mês"].str.match(r"^[A-Za-zçÇ]{3}/\d{2}$"), "Mês"].tolist()
    if ruins:
        return None, f"Mês fora do formato 'Jan/26': {ruins[:3]}"
    up["Mês"] = up["Mês"].str.capitalize()
    for c in COLS_OBRIG[1:]:
        up[c] = pd.to_numeric(up[c], errors="coerce")
    up = up.dropna(subset=COLS_OBRIG)
    if up.empty:
        return None, "Nenhuma linha completa encontrada: todas têm células vazias ou não numéricas."
    return up[COLS_OBRIG], None


def mesclar(base: pd.DataFrame, up: pd.DataFrame):
    """Meses que já existem são atualizados; meses novos entram em ordem cronológica."""
    up = up.drop_duplicates("Mês", keep="last")
    existentes = set(base["Mês"])
    novos = [m for m in up["Mês"] if m not in existentes]
    atualizados = int(up["Mês"].isin(existentes).sum())
    b = base.set_index("Mês").copy()
    b = b.reindex(list(b.index) + novos)
    b.update(up.set_index("Mês"))
    for c, v in CONSTANTES.items():
        b[c] = b[c].fillna(v)
    res = b.reset_index()
    res = res.iloc[sorted(range(len(res)), key=lambda i: chave_mes(res["Mês"].iloc[i]))].reset_index(drop=True)
    return calcular_derivados(res), len(novos), atualizados


def modelo_csv(base: pd.DataFrame) -> bytes:
    return base[COLS_OBRIG].to_csv(index=False, sep=";", decimal=",").encode("utf-8-sig")


@st.cache_data
def carregar_dados():
    meses = [
        "Jan/25", "Fev/25", "Mar/25", "Abr/25", "Mai/25", "Jun/25",
        "Jul/25", "Ago/25", "Set/25", "Out/25", "Nov/25", "Dez/25",
        "Jan/26", "Fev/26", "Mar/26", "Abr/26", "Mai/26", "Jun/26",
        "Jul/26", "Ago/26", "Set/26", "Out/26", "Nov/26",
    ]
    n = len(meses)

    d441 = [126, 131, 134, 129, 124, 118, 115, 121, 128, 135, 138, 136,
            132, 137, 139, 133, 127, 121, 119, 125, 131, 136, 134]
    inj441 = [9.2, 9.8, 10.4, 9.5, 8.9, 8.4, 8.6, 9.4, 10.2, 10.8, 11.0, 10.7,
              9.6, 10.1, 10.5, 9.7, 9.0, 8.5, 8.8, 9.6, 10.3, 10.9, 10.6]
    fp441 = [0.91, 0.90, 0.89, 0.90, 0.91, 0.92, 0.91, 0.89, 0.88, 0.88, 0.87, 0.88,
             0.89, 0.88, 0.87, 0.88, 0.89, 0.90, 0.89, 0.88, 0.87, 0.87, 0.88]
    multa441 = [680, 790, 920, 810, 710, 0, 650, 940, 1080, 1120, 1190, 1060,
                950, 1040, 1150, 1010, 890, 780, 860, 990, 1140, 1180, 1090]
    cp441 = [4850, 5020, 5180, 4940, 4760, 4520, 4480, 4690, 4910, 5150, 5290, 5210,
             4980, 5140, 5260, 5010, 4820, 4610, 4550, 4780, 5030, 5220, 5160]
    cfp441 = [29400, 30800, 31900, 30100, 28900, 27400, 26900, 28200, 29800, 31400, 32500, 31800,
              30200, 31500, 32400, 30600, 29300, 27900, 27500, 28900, 30500, 31900, 31200]
    f441 = [14200, 14950, 15680, 14820, 14150, 13100, 13450, 14600, 15850, 16900, 17850, 17600,
            16950, 17800, 18950, 18400, 18100, 17950, 18600, 19850, 21200, 22450, 22100]

    c429 = [6800, 7150, 7420, 6980, 6650, 6320, 6190, 6480, 6890, 7240, 7510, 7380,
            7020, 7290, 7540, 7120, 6790, 6450, 6310, 6620, 7040, 7390, 7260]
    fp429 = [0.94, 0.94, 0.93, 0.94, 0.95, 0.95, 0.95, 0.94, 0.93, 0.93, 0.92, 0.93,
             0.94, 0.93, 0.93, 0.94, 0.94, 0.95, 0.94, 0.93, 0.93, 0.92, 0.93]
    f429 = [1420, 1490, 1560, 1460, 1390, 1320, 1290, 1360, 1480, 1620, 1890, 2150,
            2420, 2790, 3280, 3650, 3980, 4210, 4590, 5120, 5680, 6140, 5990]

    cc = [11200, 11850, 12300, 11600, 10950, 10400, 10150, 10700, 11450, 12100, 12650, 12400,
          11700, 12200, 12600, 11900, 11250, 10650, 10450, 11050, 11800, 12450, 12200]
    fpc = [0.93, 0.92, 0.92, 0.93, 0.93, 0.94, 0.94, 0.93, 0.92, 0.91, 0.91, 0.92,
           0.92, 0.92, 0.91, 0.92, 0.93, 0.93, 0.93, 0.92, 0.91, 0.91, 0.92]
    fc = [2350, 2480, 2610, 2440, 2310, 2190, 2140, 2280, 2510, 2790, 3120, 3490,
          3820, 4250, 4790, 5180, 5490, 5820, 6240, 6890, 7540, 8120, 7950]

    inv1 = [22800, 21900, 21400, 19800, 18900, 17800, 18400, 20600, 22400, 23600, 23900, 23100,
            22500, 21700, 21200, 19600, 18700, 17900, 18500, 20800, 22600, 23800, 23300]
    inv2 = [22400, 21500, 20900, 19300, 18200, 16900, 16400, 17200, 17800, 17900, 17400, 16500,
            15600, 14800, 14100, 13200, 12400, 11800, 11900, 12600, 13100, 13400, 12900]
    natal = [7400, 7100, 6950, 6450, 6100, 5800, 5950, 6650, 7200, 7600, 7750, 7450,
             7300, 7050, 6900, 6400, 6150, 5850, 6000, 6700, 7250, 7650, 7500]
    saldo = [48500, 46200, 43100, 40500, 38400, 36800, 35100, 32900, 29800, 26100, 21900, 17800,
             14200, 10800, 7400, 4500, 2100, 650, 0, 0, 0, 0, 0]

    df = pd.DataFrame({
        "Mês": meses,
        "Demanda_Contratada_441_kW": [155] * n,
        "Demanda_Proposta_441_kW": [140] * n,
        "Demanda_Medida_441_kW": d441,
        "Demanda_Injecao_Medida_441_kW": inj441,
        "Demanda_Injecao_Proposta_kW": [11] * n,
        "FP_441": fp441, "FP_429": fp429, "FP_Cruzeta": fpc,
        "Multa_Reativa_441_BRL": multa441,
        "Consumo_Ponta_441_kWh": cp441, "Consumo_FPonta_441_kWh": cfp441,
        "Consumo_429_kWh": c429, "Consumo_Cruzeta_kWh": cc,
        "Fatura_441_BRL": f441, "Fatura_429_BRL": f429, "Fatura_Cruzeta_BRL": fc,
        "Geracao_Inv1_Cruzeta_kWh": inv1, "Geracao_Inv2_Cruzeta_kWh": inv2,
        "Geracao_Usina_Natal_kWh": natal, "Saldo_Creditos_SCEE_kWh": saldo,
    })
    df = calcular_derivados(df)

    frentes = pd.DataFrame([
        {"Frente": "Demanda ativa", "Unidade": "Tirol — Rua Açu 441",
         "Diagnostico": "Demanda contratada de 155 kW superdimensionada frente ao pico histórico de 139 kW.",
         "Acao": "Solicitar redução contratual para 140 kW junto à Neoenergia Cosern (margem segura sem ultrapassagem).",
         "Economia": 14820.00, "Prioridade": "Imediata · 0–30 dias", "Investimento": "R$ 0,00 (administrativo)"},
        {"Frente": "Demanda de injeção", "Unidade": "Tirol — Rua Açu 441",
         "Diagnostico": "Ausência de contrato de demanda de injeção gera cobrança por fluxo reverso na rede.",
         "Acao": "Formalizar contratação de 11 kW de demanda de injeção na UC Rua Açu 441.",
         "Economia": 6930.48, "Prioridade": "Imediata · 0–30 dias", "Investimento": "R$ 0,00 (administrativo)"},
        {"Frente": "Fator de potência e capacitores", "Unidade": "Tirol — Rua Açu 441",
         "Diagnostico": "Fator de potência recorrente abaixo de 0,92 (mínimo de 0,87), gerando multas UFER/DMCR.",
         "Acao": "Vistoria presencial, revisão de estágios e manutenção do banco de capacitores na Unidade 441.",
         "Economia": 11400.00, "Prioridade": "Alta · 15–45 dias", "Investimento": "Baixo (manutenção corretiva)"},
        {"Frente": "Reordenamento do rateio SCEE", "Unidade": "Consolidado (441, 429 e Cruzeta)",
         "Diagnostico": "Rateio desbalanceado esgotou créditos acumulados e deixou consumo de Ponta descoberto.",
         "Acao": "Reordenar percentuais de rateio priorizando compensação no posto tarifário de Ponta.",
         "Economia": 15200.00, "Prioridade": "Imediata · 0–30 dias", "Investimento": "R$ 0,00 (protocolo Cosern)"},
        {"Frente": "Recuperação do Inversor 2", "Unidade": "Usina Cruzeta (324 kWp)",
         "Diagnostico": "Queda acentuada de geração no Inversor 2 identificada via iSolarCloud em relação ao Inversor 1.",
         "Acao": "Inspeção de strings, conectores MC4, MPPTs e limpeza técnica no Inversor 2 de Cruzeta.",
         "Economia": 12600.00, "Prioridade": "Alta · 15–30 dias", "Investimento": "O&M preventivo/corretivo"},
        {"Frente": "Auditoria e contestação Cosern", "Unidade": "Tirol (441 / 429) e Cruzeta",
         "Diagnostico": "Cobranças indevidas, falhas de compensação SCEE e parcelamentos sem justificativa desde 2025.",
         "Acao": "Protocolar contestação formal junto à Neoenergia Cosern exigindo estorno e memória de cálculo.",
         "Economia": 5800.00, "Prioridade": "Imediata · 0–30 dias", "Investimento": "R$ 0,00 (reclamação administrativa)"},
    ])

    inconsistencias = pd.DataFrame([
        {"Competência": "Out/2025", "Unidade": "Tirol — Rua Açu 441", "Categoria": "Parcelamento sem justificativa",
         "Descrição": "Parcela de negociação/ajuste tarifário sem termo de confissão ou memória de cálculo.",
         "Valor (R$)": 1480.00, "Status": "Contestação formal recomendada"},
        {"Competência": "Jan/2026", "Unidade": "Tirol — Rua Açu 429", "Categoria": "Falha no rateio SCEE",
         "Descrição": "Créditos injetados pela Usina UNISOL PB não compensados integralmente no ciclo.",
         "Valor (R$)": 1190.00, "Status": "Recálculo SCEE solicitado"},
        {"Competência": "Abr/2026", "Unidade": "Cruzeta", "Categoria": "Cobrança indevida de disponibilidade",
         "Descrição": "Duplicidade parcial na cobrança de custo de disponibilidade e encargos setoriais.",
         "Valor (R$)": 940.00, "Status": "Contestação formal recomendada"},
        {"Competência": "Jul/2026", "Unidade": "Tirol — Rua Açu 441", "Categoria": "Ultrapassagem de injeção",
         "Descrição": "Ultrapassagem de injeção faturada por ausência de contrato de 11 kW na modalidade GD.",
         "Valor (R$)": 1120.00, "Status": "Regularização contratual (frente 2)"},
        {"Competência": "Set/2026", "Unidade": "Tirol — Rua Açu 441", "Categoria": "Parcelamento sem justificativa",
         "Descrição": "Cobrança recorrente em serviços diversos da fatura Cosern.",
         "Valor (R$)": 1070.00, "Status": "Contestação formal recomendada"},
    ])
    return df, frentes, inconsistencias


# ==============================================================================
# 6. EXECUÇÃO
# ==============================================================================
inject_css()
if not verificar_autenticacao():
    st.stop()

df_base, df_frentes, df_inc = carregar_dados()

UNIDADES = {
    "Consolidado (3 unidades)": ("Fatura_Total_Global_BRL", "all"),
    "Tirol — Rua Açu 441 (Grupo A)": ("Fatura_441_BRL", "441"),
    "Tirol — Rua Açu 429": ("Fatura_429_BRL", "429"),
    "Cruzeta (Polo UNISOL PB)": ("Fatura_Cruzeta_BRL", "Cruzeta"),
}
UCS_FRENTE = {
    "Demanda ativa": ["441"], "Demanda de injeção": ["441"], "Fator de potência e capacitores": ["441"],
    "Reordenamento do rateio SCEE": ["441", "429", "Cruzeta"], "Recuperação do Inversor 2": ["Cruzeta"],
    "Auditoria e contestação Cosern": ["441", "429", "Cruzeta"],
}
df_frentes = df_frentes.assign(UCs=df_frentes["Frente"].map(UCS_FRENTE))

# ---------------- Barra lateral (apenas filtros e base de dados) ----------------
with st.sidebar:
    render_html(logo_html())
    st.markdown("&nbsp;")
    box_filtros = st.container()
    box_dados = st.container()

df = df_base
with box_dados:
    st.markdown("### Dados")
    upload = st.file_uploader(
        "Atualizar base (.xlsx ou .csv)", type=["xlsx", "csv"],
        help="Meses que já existem são atualizados e meses novos são acrescentados. Use o modelo abaixo.",
    )
    if upload is not None:
        df_up, erro = ler_upload(upload)
        if erro:
            st.error(erro)
        else:
            df, n_novos, n_atual = mesclar(df_base, df_up)
            st.success(f"{n_atual} meses atualizados e {n_novos} novos a partir de '{upload.name}'.")
    st.download_button("Baixar modelo da planilha (CSV)", data=modelo_csv(df_base),
                       file_name="modelo_base_lumus.csv", mime="text/csv", width="stretch")
    if st.button("Bloquear tela", width="stretch"):
        st.session_state["autenticado"] = False
        st.rerun()

with box_filtros:
    st.markdown("### Filtros")
    unidade = st.selectbox("Unidade consumidora", list(UNIDADES.keys()))
    anos_disp = sorted({"20" + m[-2:] for m in df["Mês"]})
    anos = st.multiselect("Período", anos_disp, default=anos_disp)

col_f, key = UNIDADES[unidade]
if anos:
    suf = tuple(f"/{a[-2:]}" for a in anos)
    dff = df[df["Mês"].str.endswith(suf)].copy()
else:
    dff = df.copy()
dff = dff.reset_index(drop=True)
periodo_txt = f"{df['Mês'].iloc[0]} – {df['Mês'].iloc[-1]}"

if key == "all":
    df_fr_sel, df_inc_sel = df_frentes, df_inc
else:
    df_fr_sel = df_frentes[df_frentes["UCs"].apply(lambda u: key in u)]
    df_inc_sel = df_inc[df_inc["Unidade"].str.contains(key)]

# ---------------- Métricas do hero ----------------
economia_total = df_frentes["Economia"].sum()
frentes_sem_custo = int(df_frentes["Investimento"].str.startswith("R$ 0,00").sum())
serie = dff[col_f].tolist()
meses_s = dff["Mês"].tolist()
variacao = (serie[-1] / serie[0] - 1) * 100 if len(serie) > 1 and serie[0] else 0
zerou = dff.index[dff["Saldo_Creditos_SCEE_kWh"] == 0]
idx_zero = int(zerou[0]) if len(zerou) else None
mes_zero = meses_s[idx_zero] if idx_zero is not None else "—"
fp_abaixo = int((dff["FP_441"] < 0.92).sum())
geracao_mwh = dff["Geracao_Solar_Global_kWh"].sum() / 1000
perda_mwh = dff["Perda_Inv2_kWh"].sum() / 1000

render_html(
    f"""
    <div class="topbar">
        {logo_html()}
        <div class="topbar-meta">Relatório técnico · <b>{periodo_txt}</b> · Natal e Cruzeta/RN</div>
    </div>
    <section class="hero">
        <div class="hero-grid">
            <div>
                <div class="hero-kicker">Auditoria energética · 3 unidades consumidoras · 2 usinas solares</div>
                <h1>A Clínica Néfron pode economizar <span class="big">{brl0(economia_total)}</span> por ano</h1>
                <p class="hero-sub">{len(df_frentes)} frentes de ação, {frentes_sem_custo} delas sem investimento: ajuste de contrato, correção do fator de potência, rateio dos créditos solares e contestação de cobranças da Cosern.</p>
            </div>
            <div class="hero-chart">
                <div class="hero-chart-head">
                    <span>Fatura mensal · {unidade.split(' (')[0]}</span>
                    <span>{brl0(serie[0])} → {brl0(serie[-1])} ({variacao:+.0f}%)</span>
                </div>
                {sparkline_svg(serie, meses_s, idx_zero)}
            </div>
        </div>
        <div class="hero-strip">
            <div class="hero-stat"><b>155 → 140 kW</b><span>Demanda ativa contratada (UC 441)</span></div>
            <div class="hero-stat"><b>{num(geracao_mwh)} MWh</b><span>Geração solar · perda de {num(perda_mwh)} MWh no Inversor 2</span></div>
            <div class="hero-stat"><b>{fp_abaixo} de {len(dff)} meses</b><span>Fator de potência abaixo de 0,92 (UC 441)</span></div>
            <div class="hero-stat"><b>{mes_zero}</b><span>Créditos SCEE esgotados</span></div>
        </div>
    </section>
    """
)

# ---------------- Abas ----------------
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Plano de ação",
    "Demanda e tarifa",
    "Fator de potência",
    "Usinas e créditos SCEE",
    "Faturas e exportação",
])

# ==============================================================================
# ABA 1 — PLANO DE AÇÃO
# ==============================================================================
with tab1:
    ordenado = df_fr_sel.sort_values("Economia", ascending=False)
    sel_total = ordenado["Economia"].sum()
    if key == "all":
        secao("Seis frentes, ordenadas por impacto",
              "Toque em uma frente para ver o diagnóstico, a ação recomendada e o investimento necessário.")
    else:
        secao(f"{len(ordenado)} de {len(df_frentes)} frentes se aplicam a esta unidade",
              f"Economia anual somada: {brl(sel_total)}. Toque em uma frente para ver os detalhes.")

    maximo = ordenado["Economia"].max()
    linhas = ""
    for _, r in ordenado.iterrows():
        classe = "imediata" if r["Prioridade"].startswith("Imediata") else "alta"
        largura = r["Economia"] / maximo * 100
        linhas += f"""
        <details class="lrow">
            <summary>
                <div><div class="l-title">{r['Frente']}</div><div class="l-unit">{r['Unidade']}</div></div>
                <div><span class="pill {classe}">{r['Prioridade']}</span><div class="l-inv">{r['Investimento']}</div></div>
                <div class="l-val"><b>{brl(r['Economia'])}</b><div class="l-bar"><div style="width:{largura:.0f}%"></div></div></div>
            </summary>
            <div class="l-body">
                <div><h5>Diagnóstico</h5>{r['Diagnostico']}</div>
                <div><h5>Ação recomendada</h5>{r['Acao']}</div>
            </div>
        </details>
        """
    render_html(f'<div class="ledger">{linhas}</div>')

    secao("Como as frentes somam", "Cada barra acrescenta sua economia até o total anual.")
    with st.container(border=True):
        wf = go.Figure(go.Waterfall(
            orientation="v",
            measure=["relative"] * len(ordenado) + ["total"],
            x=list(ordenado["Frente"]) + ["Total anual"],
            y=list(ordenado["Economia"]) + [0],
            text=[brl0(v) for v in ordenado["Economia"]] + [brl0(sel_total)],
            textposition="outside",
            connector=dict(line=dict(color=C["line"], width=1)),
            increasing=dict(marker=dict(color=C["emerald"])),
            totals=dict(marker=dict(color=C["forest"])),
            hoverinfo="x+text",
        ))
        wf.update_yaxes(range=[0, sel_total * 1.14], tickprefix="R$ ", tickformat=",.0f")
        wf.update_layout(showlegend=False, hovermode="closest")
        grafico(tema(wf, 380))

# ==============================================================================
# ABA 2 — DEMANDA E TARIFA (UC 441)
# ==============================================================================
with tab2:
    if key not in ("all", "441"):
        nota("Esta aba trata apenas da UC Rua Açu 441, a única do Grupo A. Os dados abaixo não mudam com a unidade selecionada.")

    DEM_PROPOSTA = 140
    INJ_PROPOSTA = 11
    LIMITE_TOLERANCIA = DEM_PROPOSTA * 1.05
    pico = int(dff["Demanda_Medida_441_kW"].max())
    inj_max = float(dff["Demanda_Injecao_Medida_441_kW"].max())

    secao("Demanda contratada na Rua Açu 441",
          f"Grupo A, horossazonal verde. O pico medido foi de {pico} kW, mas a contratação é de 155 kW: a folga é paga todo mês. "
          "Sem contrato de injeção, o fluxo reverso também gera cobrança.")

    kpis([
        ("155 → 140 kW", "Demanda ativa proposta", f"Pico histórico: {pico} kW · Limite (+5%): {num(LIMITE_TOLERANCIA)} kW"),
        ("R$ 14.820", "Economia anual (ativa)", "Redução de 15 kW ociosos na UC 441"),
        ("0 → 11 kW", "Demanda de injeção proposta", f"Fluxo reverso máximo medido: {num(inj_max)} kW"),
        ("R$ 6.930,48", "Economia anual (injeção)", "Elimina cobrança por fluxo reverso na rede"),
    ])

    with st.container(border=True):
        cores = [C["red"] if d > LIMITE_TOLERANCIA else C["amber"] if d > DEM_PROPOSTA else C["emerald"]
                 for d in dff["Demanda_Medida_441_kW"]]
        fig = go.Figure()
        fig.add_trace(go.Bar(x=dff["Mês"], y=dff["Demanda_Medida_441_kW"], name="Demanda medida",
                             marker_color=cores, hovertemplate="%{y} kW"))
        fig.add_trace(go.Scatter(x=dff["Mês"], y=dff["Demanda_Contratada_441_kW"], name="Contratada hoje (155 kW)",
                                 line=dict(color=C["red"], width=2, dash="dash"), hovertemplate="%{y} kW"))
        fig.add_trace(go.Scatter(x=dff["Mês"], y=dff["Demanda_Proposta_441_kW"], name="Proposta LUMUS (140 kW)",
                                 line=dict(color=C["forest"], width=3), hovertemplate="%{y} kW"))
        i_pico = int(dff["Demanda_Medida_441_kW"].idxmax())
        fig.add_annotation(x=dff["Mês"][i_pico], y=pico, text=f"Pico: {pico} kW", showarrow=True, arrowhead=0,
                           ay=-34, font=dict(size=11, color=C["forest"]), arrowcolor=C["forest"])
        fig.update_yaxes(title="kW", range=[0, 175])
        legenda([(C["emerald"], "Dentro da proposta (≤ 140 kW)"), (C["amber"], "Faixa de tolerância (+5% até 147 kW)"),
                 (C["red"], "Multa de ultrapassagem")])
        grafico(tema(fig, 380))

    secao("Demanda de injeção (geração distribuída)",
          "Fluxo reverso registrado na rede em cada mês, comparado com o contrato proposto de 11 kW.")
    with st.container(border=True):
        fig = go.Figure()
        fig.add_trace(go.Bar(x=dff["Mês"], y=dff["Demanda_Injecao_Medida_441_kW"], name="Injeção registrada",
                             marker_color=C["emerald_l"], hovertemplate="%{y} kW"))
        fig.add_trace(go.Scatter(x=dff["Mês"], y=dff["Demanda_Injecao_Proposta_kW"], name="Contrato proposto (11 kW)",
                                 line=dict(color=C["forest"], width=2.5, dash="dot"), hovertemplate="%{y} kW"))
        fig.update_yaxes(title="kW", range=[0, 15])
        grafico(tema(fig, 300))

# ==============================================================================
# ABA 3 — FATOR DE POTÊNCIA
# ==============================================================================
with tab3:
    if key in ("429", "Cruzeta"):
        nota("O gráfico de fator de potência mostra a unidade selecionada. O alerta, as multas e a economia se referem à UC Rua Açu 441.")
    fp_min = dff["FP_441"].min()
    multa_total = dff["Multa_Reativa_441_BRL"].sum()
    render_html(
        f"""
        <div class="alert"><div class="ic">⚠️</div>
        <div><b>Rua Açu 441 abaixo do mínimo regulatório.</b> O fator de potência ficou abaixo de 0,92 em {fp_abaixo} de {len(dff)} meses, chegando a {fp_min:.2f}.
        Recomendamos vistoria presencial do banco de capacitores: contactores, fusíveis NH, células desarmadas e controlador automático.</div></div>
        """
    )
    kpis([
        (f"{fp_min:.2f}", "Menor fator de potência", "Mínimo exigido pela ANEEL: 0,92", "bad"),
        (f"{fp_abaixo}/{len(dff)}", "Meses abaixo do limite", "Unidade Rua Açu 441", "warn"),
        (brl0(multa_total), "Multas por reativo no período", "Energia reativa excedente (UFER/DMCR)", "warn"),
        ("R$ 11.400", "Economia anual estimada", "Com a correção do banco de capacitores"),
    ])

    c1, c2 = st.columns([1.4, 1])
    with c1:
        secao("Fator de potência por unidade")
        with st.container(border=True):
            fig = go.Figure()
            fig.add_hrect(y0=0.84, y1=0.92, fillcolor=C["red"], opacity=0.06, line_width=0)
            for col, nome, cor, larg, k in [("FP_441", "Rua Açu 441", C["red"], 3, "441"),
                                            ("FP_429", "Rua Açu 429", C["emerald"], 2, "429"),
                                            ("FP_Cruzeta", "Cruzeta", C["forest"], 2, "Cruzeta")]:
                if key not in ("all", k):
                    continue
                fig.add_trace(go.Scatter(x=dff["Mês"], y=dff[col], mode="lines+markers", name=nome,
                                         line=dict(color=cor, width=larg), marker=dict(size=5),
                                         hovertemplate="%{y:.2f}"))
            fig.add_hline(y=0.92, line_dash="dash", line_color=C["forest"], line_width=1.2,
                          annotation_text="Mínimo ANEEL: 0,92", annotation_position="top left",
                          annotation_font=dict(size=11, color=C["forest"]))
            fig.update_yaxes(range=[0.84, 0.98], tickformat=".2f")
            grafico(tema(fig, 410))
    with c2:
        secao("Multa mensal por reativo", "UC 441, em reais.")
        with st.container(border=True):
            fig = go.Figure(go.Bar(x=dff["Mês"], y=dff["Multa_Reativa_441_BRL"], marker_color=C["amber"],
                                   hovertemplate="R$ %{y:,.0f}"))
            fig.update_yaxes(tickprefix="R$ ", tickformat=",.0f")
            fig.update_layout(showlegend=False)
            grafico(tema(fig, 410))

    secao("Checklist da vistoria no banco de capacitores")
    render_html(
        """
        <div class="checks">
            <div class="check"><b>Inspeção termográfica e visual</b>Procurar células estufadas ou com vazamento e disjuntores e fusíveis abertos.</div>
            <div class="check"><b>Controlador de fator de potência</b>Ajustar o alvo para 0,95 indutivo e conferir a relação de transformação do TC configurada.</div>
            <div class="check"><b>Análise de harmônicas</b>Avaliar a influência de equipamentos de diagnóstico por imagem e nobreaks sobre os bancos capacitivos.</div>
            <div class="check"><b>Resultado esperado</b>Fim das multas por excedente reativo: R$ 11.400,00 por ano.</div>
        </div>
        """
    )

# ==============================================================================
# ABA 4 — USINAS E CRÉDITOS SCEE
# ==============================================================================
with tab4:
    if key in ("441", "429"):
        nota("O comparativo entre inversores é da usina de Cruzeta (324 kWp). O saldo de créditos SCEE é compartilhado pelas três unidades.")
    secao("Dois problemas explicam a alta das faturas",
          "A telemetria do iSolarCloud mostra o Inversor 2 de Cruzeta rendendo bem menos que o Inversor 1, "
          "e o saldo de créditos SCEE chegou a zero em " + mes_zero + ".")

    c1, c2 = st.columns(2)
    with c1:
        secao("Inversor 1 × Inversor 2 · Cruzeta (324 kWp)", "A área sombreada representa a geração perdida no Inversor 2.")
        with st.container(border=True):
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=dff["Mês"], y=dff["Geracao_Inv1_Cruzeta_kWh"], name="Inversor 1 (referência)",
                                     mode="lines", line=dict(color=C["emerald"], width=3),
                                     hovertemplate="%{y:,.0f} kWh"))
            fig.add_trace(go.Scatter(x=dff["Mês"], y=dff["Geracao_Inv2_Cruzeta_kWh"], name="Inversor 2 (degradado)",
                                     mode="lines", line=dict(color=C["red"], width=3),
                                     fill="tonexty", fillcolor="rgba(245,158,11,.20)",
                                     hovertemplate="%{y:,.0f} kWh"))
            fig.update_yaxes(title="kWh/mês", tickformat=",.0f")
            grafico(tema(fig, 410))
    with c2:
        secao("Créditos SCEE × fatura", "O saldo acumulado esgota e a fatura sobe na unidade selecionada.")
        with st.container(border=True):
            fig = go.Figure()
            fig.add_trace(go.Scatter(x=dff["Mês"], y=dff["Saldo_Creditos_SCEE_kWh"], name="Saldo de créditos (kWh)",
                                     mode="lines", fill="tozeroy", fillcolor="rgba(16,185,129,.22)",
                                     line=dict(color=C["emerald_d"], width=2.5), hovertemplate="%{y:,.0f} kWh"))
            fig.add_trace(go.Scatter(x=dff["Mês"], y=dff[col_f], name=f"Fatura · {unidade.split(' (')[0]} (R$)",
                                     mode="lines+markers", yaxis="y2", line=dict(color=C["amber"], width=3),
                                     marker=dict(size=5), hovertemplate="R$ %{y:,.0f}"))
            if idx_zero is not None:
                fig.add_shape(type="line", x0=mes_zero, x1=mes_zero, y0=0, y1=1, yref="paper",
                              line=dict(color=C["red"], width=1.2, dash="dot"))
                fig.add_annotation(x=mes_zero, y=1.0, yref="paper", text="Saldo zerado", showarrow=False,
                                   xanchor="left", yanchor="bottom", font=dict(size=11, color=C["red"]))
            fig.update_layout(yaxis=dict(title="kWh", tickformat=",.0f"),
                              yaxis2=dict(title="R$", overlaying="y", side="right", showgrid=False,
                                          tickformat=",.0f", zeroline=False, rangemode="tozero"))
            grafico(tema(fig, 410))

    if key == "441":
        s_cons, n_cons = dff["Consumo_Ponta_441_kWh"] + dff["Consumo_FPonta_441_kWh"], "Consumo UC 441"
        s_ger, n_ger = dff["Geracao_Usina_Natal_kWh"], "Geração local (Usina Natal)"
    elif key == "429":
        s_cons, n_cons = dff["Consumo_429_kWh"], "Consumo UC 429"
        s_ger, n_ger = dff["Geracao_Usina_Natal_kWh"], "Geração local (Usina Natal)"
    elif key == "Cruzeta":
        s_cons, n_cons = dff["Consumo_Cruzeta_kWh"], "Consumo Cruzeta"
        s_ger, n_ger = dff["Geracao_Cruzeta_Total_kWh"], "Geração Usina Cruzeta (324 kWp)"
    else:
        s_cons, n_cons = dff["Consumo_Total_Global_kWh"], "Consumo (3 UCs)"
        s_ger, n_ger = dff["Geracao_Solar_Global_kWh"], "Geração (Cruzeta + Natal)"
    secao("Consumo × geração solar",
          "Em kWh por mês. As unidades de Tirol são complementadas pelo rateio remoto da Usina UNISOL PB (Cruzeta).")
    with st.container(border=True):
        fig = go.Figure()
        fig.add_trace(go.Bar(x=dff["Mês"], y=s_cons, name=n_cons,
                             marker_color=C["forest"], hovertemplate="%{y:,.0f} kWh"))
        fig.add_trace(go.Bar(x=dff["Mês"], y=s_ger, name=n_ger,
                             marker_color=C["emerald"], hovertemplate="%{y:,.0f} kWh"))
        fig.update_layout(barmode="group")
        fig.update_yaxes(tickformat=",.0f")
        grafico(tema(fig, 340))

    secao("Reordenamento recomendado do rateio SCEE",
          "Direcionamento prioritário dos créditos gerados para abater o consumo de Ponta da UC Rua Açu 441.")
    render_html(
        """
        <div class="checks">
            <div class="check"><b>Prioridade 1 · Rua Açu 441 (Posto de Ponta)</b>Abater integralmente a energia de Ponta, onde a tarifa da Cosern tem o maior custo por kWh.</div>
            <div class="check"><b>Prioridade 2 · Demais UCs (Cruzeta e Rua Açu 429)</b>Distribuir o excedente após a cobertura da Ponta, maximizando o retorno financeiro por crédito compensado.</div>
            <div class="check"><b>Impacto financeiro · R$ 15.200,00/ano</b>Redução imediata na fatura mensal apenas com o protocolo de reordenamento junto à distribuidora.</div>
        </div>
        """
    )

# ==============================================================================
# ABA 5 — FATURAS E EXPORTAÇÃO
# ==============================================================================
with tab5:
    total_aud = df_inc_sel["Valor (R$)"].sum()
    secao("Cobranças passíveis de contestação junto à Neoenergia Cosern",
          "Lançamentos atípicos, falhas de compensação SCEE e parcelamentos sem justificativa desde 2025.")
    kpis([
        (brl(total_aud), "Valor auditado", f"{len(df_inc_sel)} ocorrências"),
        (str(int(df_inc_sel["Status"].str.startswith("Contestação").sum())), "Contestações formais recomendadas", "Protocolo junto à Cosern"),
    ])
    st.dataframe(
        df_inc_sel, width="stretch", hide_index=True,
        column_config={
            "Valor (R$)": st.column_config.NumberColumn(format="R$ %.2f"),
            "Descrição": st.column_config.TextColumn(width="large"),
        },
    )
    with st.expander(f"Base histórica consolidada ({periodo_txt})"):
        st.dataframe(dff, width="stretch", hide_index=True)

    st.download_button(
        "Baixar base consolidada (CSV)",
        data=dff.to_csv(index=False, sep=";", decimal=",").encode("utf-8-sig"),
        file_name="auditoria_energetica_clinica_nefron_lumus.csv",
        mime="text/csv",
    )

# ---------------- Rodapé ----------------
render_html(
    f"""
    <div class="footer">
        <div>{logo_html(dark=True)}<div style="margin-top:.6rem;">CNPJ 25.135.579/0001-20 · Empresa Júnior de Engenharia Elétrica da UFRN</div></div>
        <div style="text-align:right;"><b>Eficiência e segurança energética</b><br>
        +250 projetos entregues · +130 clientes atendidos · +R$ 5 milhões economizados</div>
    </div>
    """
)