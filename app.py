<<<<<<< HEAD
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
=======
import os
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# ==============================================================================
# CONFIGURAÇÃO DA PÁGINA & IDENTIDADE VISUAL
# ==============================================================================
st.set_page_config(
    page_title="Clínica Néfron | Auditoria Energética & Otimização Tarifária",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

CUSTOM_CSS = """
<style>
    .main-header {
        background: linear-gradient(135deg, #0B2545 0%, #134074 100%);
        padding: 1.6rem 2rem;
        border-radius: 14px;
        color: #FFFFFF;
        margin-bottom: 1.4rem;
        box-shadow: 0 4px 16px rgba(11, 37, 69, 0.18);
    }
    .main-header h1 {
        margin: 0;
        font-size: 1.8rem;
        font-weight: 700;
        letter-spacing: -0.3px;
    }
    .main-header p {
        margin: 0.45rem 0 0 0;
        color: #DCE8F2;
        font-size: 0.96rem;
    }
    .kpi-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-left: 5px solid #134074;
        border-radius: 10px;
        padding: 1.05rem 1.15rem;
        box-shadow: 0 2px 6px rgba(0, 0, 0, 0.04);
        height: 100%;
    }
    .kpi-card.green { border-left-color: #16A34A; }
    .kpi-card.amber { border-left-color: #D97706; }
    .kpi-card.red   { border-left-color: #DC2626; }
    .kpi-title {
        font-size: 0.79rem;
        font-weight: 700;
        color: #64748B;
        text-transform: uppercase;
        letter-spacing: 0.4px;
    }
    .kpi-value {
        font-size: 1.58rem;
        font-weight: 800;
        color: #0F172A;
        margin: 0.25rem 0;
    }
    .kpi-sub {
        font-size: 0.81rem;
        color: #475569;
    }
    .step-box {
        background: #F8FAFC;
        border: 1px solid #CBD5E1;
        border-radius: 10px;
        padding: 1.15rem;
        margin-bottom: 0.95rem;
    }
    .badge-crit {
        background: #FEE2E2;
        color: #991B1B;
        padding: 2px 10px;
        border-radius: 999px;
        font-size: 0.76rem;
        font-weight: 700;
    }
    .badge-alta {
        background: #FEF3C7;
        color: #92400E;
        padding: 2px 10px;
        border-radius: 999px;
        font-size: 0.76rem;
        font-weight: 700;
    }
    .badge-med {
        background: #DBEAFE;
        color: #1E40AF;
        padding: 2px 10px;
        border-radius: 999px;
        font-size: 0.76rem;
        font-weight: 700;
    }
</style>
"""
st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

# ==============================================================================
# CONTROLE DE ACESSO DO CLIENTE
# ==============================================================================
SENHA_ACESSO = os.getenv("SENHA_CLIENTE", "nefron2026")

def verificar_acesso():
    if "autenticado" not in st.session_state:
        st.session_state.autenticado = False

    if not st.session_state.autenticado:
        col1, col2, col3 = st.columns([1, 1.4, 1])
        with col2:
            st.markdown(
                """
                <div class="main-header" style="text-align:center; margin-top: 2rem;">
                    <h1>⚡ Clínica Néfron</h1>
                    <p>Painel Executivo de Auditoria Energética & Otimização Tarifária</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.info("Insira a senha de acesso fornecida pela equipe de Engenharia para visualizar os dados da clínica.")
            senha = st.text_input("Senha de Acesso", type="password", placeholder="Digite a senha...")
            if st.button("Acessar Dashboard", use_container_width=True, type="primary"):
                if senha == SENHA_ACESSO:
                    st.session_state.autenticado = True
                    st.rerun()
                else:
                    st.error("Senha incorreta. Verifique com o responsável técnico.")
        st.stop()

verificar_acesso()

# ==============================================================================
# BASE DE DADOS CONSOLIDADA (22 MESES: JAN/2025 A OUT/2026)
# ==============================================================================
df_inventario = pd.DataFrame([
    {
        "Unidade / Ativo": "UC 1 — Sede Natal (Rua Açu, 441)",
        "Código / UC / SN": "2428016 / 688.713.032-05",
        "Enquadramento": "Grupo A4 Verde",
        "Potência / Demanda": "Carga: 155 kW | Injeção: 0 kW",
        "Consumo / Geração (12m)": "498.053,51 kWh (Rede) / 536.004,31 kWh (Real)",
        "Faturamento 12m (R$)": 245747.46,
        "Papel no Sistema (SCEE)": "Consumidora Beneficiária (G1) + Microgeradora Local (G2)",
    },
    {
        "Unidade / Ativo": "UC 2 — Usina Cruzeta (RO RN 288)",
        "Código / UC / SN": "7020562506 / 2.066.486.032-90",
        "Enquadramento": "Grupo A4 Verde (MMGD)",
        "Potência / Demanda": "Injeção: 220 kW | Carga: 0,33 kW",
        "Consumo / Geração (12m)": "427.490,15 kWh injetados na rede",
        "Faturamento 12m (R$)": 54803.47,
        "Papel no Sistema (SCEE)": "Usina Remota Geradora (324 kWp — 2 Inversores 110 kW)",
    },
    {
        "Unidade / Ativo": "UC 3 — Anexo Natal (Rua Açu, 429)",
        "Código / UC / SN": "1792016 / 688.701.032-30",
        "Enquadramento": "Grupo B3 Convencional",
        "Potência / Demanda": "Baixa Tensão Trifásica (Monômia)",
        "Consumo / Geração (12m)": "48.058,60 kWh (100% comprado na rede)",
        "Faturamento 12m (R$)": 55360.02,
        "Papel no Sistema (SCEE)": "Consumidora sem créditos SCEE (Tarifa cheia ~R$ 1,03/kWh)",
    },
    {
        "Unidade / Ativo": "Usina 1 — Cruzeta (324 kWp)",
        "Código / UC / SN": "SN A20C2205856 / A20C2205870",
        "Enquadramento": "iSolarCloud (Remota)",
        "Potência / Demanda": "324,00 kWp CC / 220 kW CA",
        "Consumo / Geração (12m)": "481.388,9 kWh (2025) | 369.113,6 kWh (2026 YTD)",
        "Faturamento 12m (R$)": 0.00,
        "Papel no Sistema (SCEE)": "Queda de 20,2% (-41.385 kWh) no Inversor 2 em 2026",
    },
    {
        "Unidade / Ativo": "Usina 2 — Natal Telhado (26,88 kWp)",
        "Código / UC / SN": "Unisol PB Nefron Natal",
        "Enquadramento": "iSolarCloud (Local)",
        "Potência / Demanda": "26,88 kWp CC (atrás medidor UC 1)",
        "Consumo / Geração (12m)": "39.226,0 kWh (2025) | 38.663,6 kWh (12m)",
        "Faturamento 12m (R$)": 0.00,
        "Papel no Sistema (SCEE)": "98,2% autoconsumo simultâneo (37.950,8 kWh) + 712,8 kWh G2",
    },
])

# Dados mensais reais extraídos das 3 abas de UCs (Jan/2025 a Out/2026)
meses = [
    "01/2025", "02/2025", "03/2025", "04/2025", "05/2025", "06/2025",
    "07/2025", "08/2025", "09/2025", "10/2025", "11/2025", "12/2025",
    "01/2026", "02/2026", "03/2026", "04/2026", "05/2026", "06/2026",
    "07/2026", "08/2026", "09/2026", "10/2026"
]

df_mensal = pd.DataFrame({
    "Mes": meses,
    # UC 1 - Sede Natal (Rua Açu, 441)
    "UC1_Ponta_kWh": [4439.02, 3991.82, 3980.74, 4079.38, 4164.19, 3947.04, 4199.33, 4007.23, 4255.42, 4754.66, 4033.58, 4510.58,
                      4602.82, 4347.79, 5117.33, 4830.12, 4787.50, 5108.90, 5155.56, 5225.18, 5718.17, 5639.18],
    "UC1_ForaPonta_kWh": [34898.40, 31269.60, 33681.60, 35085.60, 34416.00, 32724.00, 31917.60, 31903.20, 32882.40, 36388.80, 35222.40, 39168.00,
                          36540.00, 33717.60, 36756.00, 34063.20, 35704.80, 35244.00, 35704.80, 37389.60, 37944.00, 41522.40],
    "UC1_Compensada_kWh": [39337.42, 35261.42, 37662.34, 39164.98, 38580.19, 36671.04, 36116.93, 35910.43, 37137.82, 41143.46, 39255.98, 43678.58,
                           41142.82, 38065.39, 41873.33, 36700.93, 35407.26, 32786.15, 29207.55, 32564.46, 32761.26, 34278.66],
    "UC1_Saldo_SCEE_kWh": [36874.80, 38354.90, 36445.00, 33601.70, 28728.00, 23276.10, 22493.40, 25241.10, 0.00, 26020.80, 27047.24, 20086.98,
                           14800.65, 8099.59, 2857.18, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00],
    "UC1_Demanda_Medida_kW": [124.13, 130.18, 106.27, 128.16, 130.18, 120.96, 115.20, 116.35, 121.82, 130.18, 117.50, 133.63,
                              126.43, 123.55, 137.66, 147.17, 129.60, 128.16, 126.43, 128.74, 134.21, 140.83],
    "UC1_Custo_Dem_Ociosa_BRL": [1039.40, 820.08, 1608.91, 867.54, 748.95, 1046.40, 1220.20, 1175.04, 1017.57, 757.22, 1161.19, 651.20,
                                 870.61, 962.05, 528.23, 250.84, 864.95, 913.99, 975.50, 905.41, 705.56, 481.51],
    "UC1_Ultrap_Injecao_kW": [8.35, 8.35, 0.00, 8.06, 7.78, 7.49, 5.18, 13.25, 11.23, 9.22, 5.47, 9.79,
                              8.06, 0.00, 10.94, 10.08, 10.37, 5.47, 6.91, 11.52, 9.79, 8.35],
    "UC1_Multa_Injecao_BRL": [320.06, 314.08, 0.00, 315.97, 312.13, 306.13, 211.15, 535.60, 457.91, 374.00, 225.20, 396.66,
                              326.57, 0.00, 443.12, 417.48, 429.27, 226.43, 286.81, 482.84, 403.89, 344.92],
    "UC1_Reativo_Exc_kVARh": [1080.0, 993.6, 1116.0, 986.4, 1087.2, 986.4, 1173.6, 1072.8, 1195.2, 1152.0, 972.0, 979.2,
                              1029.6, 979.2, 1058.4, 1195.2, 1022.4, 950.4, 1123.2, 964.8, 835.2, 1087.2],
    "UC1_Fatura_BRL": [0.00, 0.00, 0.00, 0.00, 6416.19, 0.00, 0.00, 4151.70, 6642.48, 6572.28, 6913.79, 10920.81,
                       10864.61, 17029.36, 16503.82, 16034.60, 23987.82, 26526.75, 28614.58, 28332.80, 29663.66, 30354.86],
    # UC 2 - Usina Cruzeta (324 kWp)
    "UC2_Injecao_Cruzeta_kWh": [39385.40, 39178.00, 38186.00, 38885.90, 36367.00, 33744.60, 38057.50, 41195.80, 40598.10, 44131.20, 42798.60, 39570.80,
                                38777.15, 34105.50, 39891.62, 35544.68, 35396.40, 32767.80, 29195.40, 32510.40, 32728.80, 34203.00],
    "UC2_Dem_Injetada_kW": [213.72, 215.90, 215.59, 215.90, 215.59, 207.79, 208.41, 208.41, 208.10, 209.04, 212.80, 213.12,
                            214.40, 212.48, 215.36, 215.68, 215.04, 214.40, 157.12, 158.40, 160.32, 158.72],
    "UC2_Fatura_BRL": [4257.79, 4178.22, 4279.51, 4352.64, 4450.47, 4537.24, 4521.71, 4483.93, 4523.16, 4499.63, 4567.67, 4515.29,
                       4494.92, 4512.21, 4493.62, 4595.59, 4596.19, 4599.35, 4608.04, 4653.62, 4580.57, 4586.40],
    # UC 3 - Anexo Natal (Rua Açu, 429 - B3)
    "UC3_Consumo_kWh": [3889.26, 3610.05, 3622.35, 3655.56, 3248.43, 3188.16, 2933.55, 2811.78, 2901.57, 3198.00, 3525.18, 3965.52,
                        3901.56, 4170.93, 4824.06, 4766.25, 3902.79, 4123.00, 3605.13, 3517.80, 3719.52, 4036.86],
    "UC3_Parcelamentos_BRL": [1.90, 0.00, 95.35, 78.49, 96.30, 81.84, 84.99, 77.77, 78.15, 0.00, 0.00, 0.00,
                              0.00, 90.82, 4.57, 0.00, 0.00, 0.00, 4013.07, 1345.56, 1345.56, 0.00],
    "UC3_Fatura_BRL": [4103.74, 3927.12, 4056.53, 4073.37, 3726.95, 3724.95, 3527.26, 3473.68, 3595.09, 3782.44, 4163.75, 4570.27,
                       4331.11, 4672.06, 5382.24, 5335.02, 4621.73, 0.00, 6398.98, 5529.83, 5707.28, 4647.75],
    # Usina Local Natal (26,88 kWp)
    "Usina_Local_Natal_kWh": [3658.0, 3347.0, 3315.0, 3013.0, 2806.0, 2532.5, 2635.2, 3032.2, 3415.2, 3886.9, 3813.8, 3770.2,
                              3574.4, 3120.4, 3671.2, 2708.0, 2676.6, 2473.5, 2464.7, 3103.9, 3357.0, 3929.9],
})

df_mensal["UC1_Consumo_Rede_kWh"] = df_mensal["UC1_Ponta_kWh"] + df_mensal["UC1_ForaPonta_kWh"]
df_mensal["Faturamento_Global_BRL"] = (
    df_mensal["UC1_Fatura_BRL"] + df_mensal["UC2_Fatura_BRL"] + df_mensal["UC3_Fatura_BRL"]
)

df_plano_estrategico = pd.DataFrame([
    {
        "Prioridade": "1 — CRÍTICA",
        "Frente de Otimização": "Recuperação do Inversor 2 (Usina Cruzeta 324 kWp)",
        "O Que Foi Visto (Diagnóstico)": "Inv. 2 (SN A20C2205870) gerou 163.864 kWh vs 205.250 kWh do Inv. 1 em 2026 (-41.385 kWh); demanda injetada caiu de ~215 kW para ~158 kW desde jul/2026.",
        "Como Vamos Mudar (Ação)": "Inspeção em campo (strings, MPPT, proteções CC/CA e limpeza) no Inversor 2 para restaurar ~5.000 kWh/mês de injeção.",
        "Economia Mensal (R$)": 2653.00,
        "Economia Anual (R$)": 2653.00 * 12,
        "Tipo de Ganho": "Recuperação de Créditos SCEE (sem CAPEX)",
    },
    {
        "Prioridade": "2 — ALTA",
        "Frente de Otimização": "Arbitragem de Rateio SCEE (Incluir UC B3 — Rua Açu, 429)",
        "O Que Foi Visto (Diagnóstico)": "UC 429 paga R$ 1,03/kWh (B3) sem créditos, enquanto UC 441 abate kWh Fora Ponta a R$ 0,53/kWh (A4 Verde) — ganho líquido de +R$ 0,50/kWh.",
        "Como Vamos Mudar (Ação)": "Alterar lista de rateio junto à Cosern destinando ~10% a 11% (~3.800 kWh/mês) de Cruzeta à UC 688.701.032-30 (Rua Açu 429) e priorizar Ponta na UC 441.",
        "Economia Mensal (R$)": 1892.00,
        "Economia Anual (R$)": 1892.00 * 12,
        "Tipo de Ganho": "Arbitragem Tarifária B3 vs. A4 FP (Custo Zero)",
    },
    {
        "Prioridade": "3 — ALTA",
        "Frente de Otimização": "Redução da Demanda Contratada de Carga (UC 1 — Rua Açu, 441)",
        "O Que Foi Visto (Diagnóstico)": "Contratados 155 kW; média medida 128,8 kW; pico máximo de 147,17 kW (abr/26). Margem ociosa custou R$ 9.271,04 nos últimos 12m.",
        "Como Vamos Mudar (Ação)": "Protocolar redução contratual de 155 kW para 140 kW (tolerância regulatória de +5% cobre até 147 kW sem multa).",
        "Economia Mensal (R$)": 417.71,
        "Economia Anual (R$)": round(417.71 * 12, 2),
        "Tipo de Ganho": "Redução Direta de Custo Fixo (Custo Zero)",
    },
    {
        "Prioridade": "4 — ALTA",
        "Frente de Otimização": "Correção de Fator de Potência (Banco de Capacitores UC 1)",
        "O Que Foi Visto (Diagnóstico)": "Cobrança recorrente de 835 a 1.195 kVARh/mês de energia reativa excedente Fora Ponta (FP < 0,92), somando R$ 4.913,95 em 12m.",
        "Como Vamos Mudar (Ação)": "Manutenção/reparametrização ou instalação de banco automático de capacitores na subestação da Rua Açu 441.",
        "Economia Mensal (R$)": 409.50,
        "Economia Anual (R$)": round(409.50 * 12, 2),
        "Tipo de Ganho": "Eliminação de Multa Regulatória (Baixo CAPEX)",
    },
    {
        "Prioridade": "5 — MÉDIA",
        "Frente de Otimização": "Contratação de Demanda de Injeção (UC 1 — Rua Açu, 441)",
        "O Que Foi Visto (Diagnóstico)": "Contrato atual = 0 kW; picos locais da usina de 26,88 kWp geram 5,47 a 13,25 kW de ultrapassagem (R$ 3.983,19 em 12m).",
        "Como Vamos Mudar (Ação)": "Contratar 11 kW de Demanda de Injeção na UC 688.713.032-05 (reduz tarifa de R$ 41,31 para R$ 20,65/kW).",
        "Economia Mensal (R$)": 105.33,
        "Economia Anual (R$)": round(105.33 * 12, 2),
        "Tipo de Ganho": "Otimização Contratual (Custo Zero)",
    },
    {
        "Prioridade": "6 — MÉDIA",
        "Frente de Otimização": "Gestão de Vencimentos / Débito Automático & Auditoria (UC 3 / UC 1)",
        "O Que Foi Visto (Diagnóstico)": "Faturas da Rua Açu 429 acumularam multas (2%), juros (1% a.m.) e parcelamentos recorrentes (2025–2026), além de 09/2025 zerado na UC 441.",
        "Como Vamos Mudar (Ação)": "Consolidar faturas em débito automático / calendário único e contestar parcelamentos sem justificativa e créditos zerados de 2025.",
        "Economia Mensal (R$)": 85.00,
        "Economia Anual (R$)": 85.00 * 12,
        "Tipo de Ganho": "Controle Financeiro & Recuperação (Custo Zero)",
    },
])

# ==============================================================================
# BARRA LATERAL (PERFIL DE VISUALIZAÇÃO, FILTRO DE PERÍODO & EXPORTAÇÃO)
# ==============================================================================
with st.sidebar:
    st.markdown("### ⚡ Clínica Néfron")
    st.caption("Auditoria Tarifária & Balanço Energético")
    st.divider()

    modo_visao = st.radio(
        "Perfil de Acesso",
        ["Visão Executiva (Cliente)", "Visão Técnica Completa (Engenharia)"],
        index=0,
    )

    periodo_selecionado = st.radio(
        "Janela Temporal",
        ["Últimos 12 Meses (Nov/2025 – Out/2026)", "Série Completa (Jan/2025 – Out/2026)"],
        index=0,
    )

    st.divider()
    st.markdown("#### 📥 Exportar Dados para o Cliente")
    csv_plano = df_plano_estrategico.to_csv(index=False).encode("utf-8-sig")
    st.download_button(
        label="Baixar Plano de Ação (CSV)",
        data=csv_plano,
        file_name="clinica_nefron_plano_acao_6_frentes.csv",
        mime="text/csv",
        use_container_width=True,
    )

    if st.button("Sair / Bloquear Painel", use_container_width=True):
        st.session_state.autenticado = False
        st.rerun()

df_filtrado = df_mensal.tail(12).copy() if "12 Meses" in periodo_selecionado else df_mensal.copy()

# ==============================================================================
# CABEÇALHO PRINCIPAL
# ==============================================================================
st.markdown(
    """
    <div class="main-header">
        <h1>⚡ Auditoria Tarifária & Balanço Energético — Clínica Néfron</h1>
        <p>Cruzamento Integral: 3 Unidades Consumidoras (Neoenergia Cosern) × 2 Usinas Fotovoltaicas (iSolarCloud) • Cruzeta (324 kWp) & Natal (Rua Açu, 441 e 429)</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# KPIs PRINCIPAIS NO TOPO
# ==============================================================================
k1, k2, k3, k4 = st.columns(4)

with k1:
    st.markdown(
        """
        <div class="kpi-card">
            <div class="kpi-title">Gasto Atual (Últimos 12m)</div>
            <div class="kpi-value">R$ 355.910,95</div>
            <div class="kpi-sub">Média de R$ 29.659,25/mês nas 3 UCs</div>
>>>>>>> 21e946bdd0feff946b126f566a5980016a4cbba5
        </div>
        """,
        unsafe_allow_html=True,
    )
<<<<<<< HEAD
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
=======

with k2:
    st.markdown(
        """
        <div class="kpi-card green">
            <div class="kpi-title">Economia & Recuperação Est.</div>
            <div class="kpi-value">R$ 66.750/ano</div>
            <div class="kpi-sub">R$ 5.562,54/mês (~23,3% de redução no gasto)</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with k3:
    st.markdown(
        """
        <div class="kpi-card red">
            <div class="kpi-title">Alerta Crítico: Inversor 2</div>
            <div class="kpi-value">-41.385 kWh</div>
            <div class="kpi-sub">Queda de 20,2% em Cruzeta desde Jul/2026</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

with k4:
    st.markdown(
        """
        <div class="kpi-card amber">
            <div class="kpi-title">Arbitragem B3 (Rua Açu 429)</div>
            <div class="kpi-value">+R$ 0,50/kWh</div>
            <div class="kpi-sub">R$ 1,03/kWh (B3) vs R$ 0,53/kWh (A4 FP)</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.write("")

# ==============================================================================
# ABAS DO DASHBOARD
# ==============================================================================
tab1, tab2, tab3, tab4 = st.tabs([
    "1️⃣ Tudo Que Foi Visto (Diagnóstico & Gráficos)",
    "2️⃣ O Que Deve Mudar (6 Frentes + Simulador)",
    "3️⃣ Como Vamos Mudar (Plano de Execução)",
    "4️⃣ Auditoria Retroativa & Pendências Cosern",
])

# ------------------------------------------------------------------------------
# ABA 1: TUDO QUE FOI VISTO
# ------------------------------------------------------------------------------
with tab1:
    st.subheader("Inventário Consolidado dos Ativos Elétricos (3 UCs + 2 Usinas)")
    st.dataframe(df_inventario, use_container_width=True, hide_index=True)

    c_left, c_right = st.columns(2)

    with c_left:
        st.subheader("Faturamento Mensal por Unidade Consumidora (R$)")
        fig_fat = go.Figure()
        fig_fat.add_trace(go.Bar(
            x=df_filtrado["Mes"], y=df_filtrado["UC1_Fatura_BRL"],
            name="UC 1 — Sede Natal (Rua Açu, 441)", marker_color="#134074"
        ))
        fig_fat.add_trace(go.Bar(
            x=df_filtrado["Mes"], y=df_filtrado["UC2_Fatura_BRL"],
            name="UC 2 — Usina Cruzeta (324 kWp)", marker_color="#10B981"
        ))
        fig_fat.add_trace(go.Bar(
            x=df_filtrado["Mes"], y=df_filtrado["UC3_Fatura_BRL"],
            name="UC 3 — Anexo Natal (Rua Açu, 429)", marker_color="#F59E0B"
        ))
        fig_fat.update_layout(
            barmode="stack",
            height=400,
            margin=dict(l=20, r=20, t=30, b=20),
            yaxis_title="Fatura Mensal (R$)",
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        )
        st.plotly_chart(fig_fat, use_container_width=True)
        st.caption(
            "A fatura da Sede Natal (UC 1) saltou de zero/baixo em 2025 para R$ 28.614,58 (Jul/26) e R$ 30.354,86 (Out/26) "
            "após o fim do saldo acumulado de créditos e a queda de geração em Cruzeta."
        )

    with c_right:
        st.subheader("Esgotamento do Saldo SCEE × Consumo & Geração (kWh)")
        fig_bal = go.Figure()
        fig_bal.add_trace(go.Bar(
            x=df_filtrado["Mes"], y=df_filtrado["UC1_Consumo_Rede_kWh"],
            name="Consumo Rede UC 441 (kWh)", marker_color="#3B82F6", opacity=0.85
        ))
        fig_bal.add_trace(go.Bar(
            x=df_filtrado["Mes"], y=df_filtrado["UC2_Injecao_Cruzeta_kWh"],
            name="Injeção Usina Cruzeta (kWh)", marker_color="#16A34A", opacity=0.85
        ))
        fig_bal.add_trace(go.Scatter(
            x=df_filtrado["Mes"], y=df_filtrado["UC1_Saldo_SCEE_kWh"],
            name="Saldo Acumulado SCEE (kWh)", mode="lines+markers",
            line=dict(color="#DC2626", width=3), yaxis="y2"
        ))
        fig_bal.update_layout(
            barmode="group",
            height=400,
            margin=dict(l=20, r=20, t=30, b=20),
            yaxis=dict(title="Energia Mensal (kWh)"),
            yaxis2=dict(title="Saldo Créditos (kWh)", overlaying="y", side="right", range=[0, 42000]),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        )
        st.plotly_chart(fig_bal, use_container_width=True)
        st.caption(
            "O saldo acumulado de créditos (que chegou a 38.354,9 kWh em Fev/25 e 20.086,98 kWh em Dez/25) zerou completamente em Abr/2026."
        )

    st.divider()
    c_bot1, c_bot2 = st.columns(2)

    with c_bot1:
        st.subheader("Queda de Potência na Usina Cruzeta (324 kWp — Inversor 2)")
        fig_cruz = go.Figure()
        fig_cruz.add_trace(go.Scatter(
            x=df_filtrado["Mes"], y=df_filtrado["UC2_Dem_Injetada_kW"],
            mode="lines+markers+text",
            text=[f"{v:.1f}" for v in df_filtrado["UC2_Dem_Injetada_kW"]],
            textposition="top center",
            name="Demanda Máx. Injetada (kW)",
            line=dict(color="#059669", width=3),
        ))
        fig_cruz.add_hline(y=220, line_dash="dash", line_color="#64748B", annotation_text="Contratada: 220 kW")
        fig_cruz.update_layout(
            height=350, margin=dict(l=20, r=20, t=30, b=20),
            yaxis=dict(range=[120, 240], title="Potência Injetada (kW)")
        )
        st.plotly_chart(fig_cruz, use_container_width=True)
        st.caption("De Jul/2026 em diante, a potência máxima caiu de ~215 kW para ~158 kW (-26%) devido à perda de desempenho do Inversor 2 (SN A20C2205870).")

    with c_bot2:
        st.subheader("Demanda Ativa Medida (kW) — Sede Natal (Rua Açu, 441)")
        fig_dem = go.Figure()
        fig_dem.add_trace(go.Scatter(
            x=df_filtrado["Mes"], y=df_filtrado["UC1_Demanda_Medida_kW"],
            mode="lines+markers",
            name="Demanda Medida FP (kW)",
            line=dict(color="#1E3A8A", width=3),
        ))
        fig_dem.add_hline(y=155, line_dash="dash", line_color="#DC2626", annotation_text="Atual: 155 kW")
        fig_dem.add_hline(y=147, line_dash="dot", line_color="#D97706", annotation_text="Limite Tolerância +5%: 147 kW")
        fig_dem.add_hline(y=140, line_dash="dash", line_color="#16A34A", annotation_text="Proposta: 140 kW")
        fig_dem.update_layout(
            height=350, margin=dict(l=20, r=20, t=30, b=20),
            yaxis=dict(range=[95, 168], title="Demanda (kW)")
        )
        st.plotly_chart(fig_dem, use_container_width=True)
        st.caption("Média medida de 128,8 kW e pico máximo isolado de 147,17 kW (Abr/26). A redução para 140 kW cobre até 147 kW com tolerância regulatória.")

    if modo_visao == "Visão Técnica Completa (Engenharia)":
        st.divider()
        st.subheader("🔬 Tabela Técnica Detalhada — Sede Natal (UC 1) & Anexo (UC 3)")
        st.dataframe(df_filtrado, use_container_width=True, hide_index=True)

# ------------------------------------------------------------------------------
# ABA 2: O QUE DEVE MUDAR (6 FRENTES + SIMULADOR)
# ------------------------------------------------------------------------------
with tab2:
    st.subheader("As 6 Mudanças Prioritárias & Impacto Financeiro Estimado")
    st.dataframe(df_plano_estrategico, use_container_width=True, hide_index=True)

    fig_rank = px.bar(
        df_plano_estrategico.sort_values("Economia Anual (R$)", ascending=True),
        x="Economia Anual (R$)",
        y="Frente de Otimização",
        orientation="h",
        text="Economia Anual (R$)",
        color="Prioridade",
        color_discrete_map={
            "1 — CRÍTICA": "#DC2626",
            "2 — ALTA": "#D97706",
            "3 — ALTA": "#F59E0B",
            "4 — ALTA": "#16A34A",
            "5 — MÉDIA": "#2563EB",
            "6 — MÉDIA": "#64748B",
        },
    )
    fig_rank.update_traces(texttemplate="R$ %{text:,.2f}/ano", textposition="outside")
    fig_rank.update_layout(
        title="Ranking de Impacto Financeiro por Frente de Mudança (R$/ano)",
        height=380,
        margin=dict(l=20, r=80, t=45, b=20),
        xaxis=dict(range=[0, 38000], title="Economia / Recuperação Anual Estimada (R$)"),
        yaxis_title="",
    )
    st.plotly_chart(fig_rank, use_container_width=True)

    st.divider()
    st.subheader("🎛️ Simulador Interativo de Resultados para a Diretoria")
    st.caption("Ative ou ajuste cada intervenção abaixo para visualizar a economia mensal e anual consolidada:")

    col_s1, col_s2, col_s3 = st.columns(3)
    with col_s1:
        sim_inv2 = st.checkbox("1. Recuperar Inversor 2 Cruzeta (+5.000 kWh/mês)", value=True)
        sim_rateio = st.checkbox("2. Arbitragem Rateio UC 429 (~10,5% Cruzeta)", value=True)
    with col_s2:
        sim_dem = st.slider("3. Nova Demanda Contratada UC 441 (kW)", 135, 155, 140, 1)
        sim_cap = st.checkbox("4. Corrigir Fator de Potência (Banco Capacitores)", value=True)
    with col_s3:
        sim_inj = st.checkbox("5. Contratar 11 kW de Demanda de Injeção", value=True)
        sim_deb = st.checkbox("6. Débito Automático / Gestão Vencimentos", value=True)

    val_inv2 = 2653.00 if sim_inv2 else 0.0
    val_rateio = 1892.00 if sim_rateio else 0.0
    val_dem = max(0.0, (155 - sim_dem) * (417.71 / 15.0))
    val_cap = 409.50 if sim_cap else 0.0
    val_inj = 105.33 if sim_inj else 0.0
    val_deb = 85.00 if sim_deb else 0.0

    total_sim_mes = val_inv2 + val_rateio + val_dem + val_cap + val_inj + val_deb
    total_sim_ano = total_sim_mes * 12
    reducao_pct = (total_sim_ano / 355910.95) * 100

    r1, r2, r3 = st.columns(3)
    r1.metric("Economia Mensal Simulada", f"R$ {total_sim_mes:,.2f}/mês")
    r2.metric("Economia Anual Simulada", f"R$ {total_sim_ano:,.2f}/ano")
    r3.metric("Redução sobre o Gasto Anual", f"{reducao_pct:.1f}%", f"Base atual: R$ 355.910,95/ano")

# ------------------------------------------------------------------------------
# ABA 3: COMO VAMOS MUDAR (PLANO DE EXECUÇÃO)
# ------------------------------------------------------------------------------
with tab3:
    st.subheader("Roteiro Prático de Implementação — Passo a Passo")

    col_p1, col_p2 = st.columns(2)
    with col_p1:
        st.markdown(
            """
            <div class="step-box">
                <span class="badge-crit">PRIORIDADE 1 • CRÍTICA (DIAS 1 A 10)</span>
                <h4>Manutenção em Campo — Inversor 2 (Usina Cruzeta 324 kWp)</h4>
                <ul>
                    <li><b>Alvo:</b> Inversor 2 (SN <code>A20C2205870</code>), que perdeu ~20,2% de geração anual (-41.385 kWh) e derrubou a potência da usina de ~215 kW para ~158 kW desde jul/2026.</li>
                    <li><b>Como executar:</b> Inspeção termográfica e elétrica das strings CC, entradas MPPT, disjuntores/DPS e limpeza dos módulos.</li>
                    <li><b>Retorno:</b> Recupera ~5.000 kWh/mês (~R$ 2.653/mês) sem investimento em novos painéis.</li>
                </ul>
            </div>
            <div class="step-box">
                <span class="badge-alta">PRIORIDADE 2 • ALTA (DIAS 1 A 15)</span>
                <h4>Reestruturação do Rateio SCEE (Incluir Rua Açu, 429)</h4>
                <ul>
                    <li><b>Alvo:</b> Transferir ~10% a 11% (~3.800 kWh/mês) dos créditos de Cruzeta para a UC <code>688.701.032-30</code> (Rua Açu, 429 — Grupo B3).</li>
                    <li><b>Por que funciona:</b> Cada kWh compensado na UC 429 economiza <b>R$ 1,03</b> (tarifa cheia B3), contra <b>R$ 0,53</b> no Fora Ponta da UC 441 (+R$ 0,50/kWh de ganho líquido).</li>
                    <li><b>Como executar:</b> Protocolo digital de alteração de lista de rateio na Neoenergia Cosern.</li>
                </ul>
            </div>
            <div class="step-box">
                <span class="badge-alta">PRIORIDADE 3 • ALTA (DIAS 1 A 15)</span>
                <h4>Revisão Contratual de Demanda (Rua Açu, 441)</h4>
                <ul>
                    <li><b>Alvo:</b> Reduzir Demanda Ativa de <b>155 kW → 140 kW</b> e contratar <b>11 kW de Demanda de Injeção</b> na UC <code>688.713.032-05</code>.</li>
                    <li><b>Segurança técnica:</b> Com 140 kW contratados, a tolerância de +5% protege até <b>147,00 kW</b> sem multa (média medida é 128,8 kW).</li>
                    <li><b>Como executar:</b> Solicitação de aditivo contratual junto ao atendimento corporativo da Cosern.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col_p2:
        st.markdown(
            """
            <div class="step-box">
                <span class="badge-alta">PRIORIDADE 4 • ALTA (DIAS 15 A 30)</span>
                <h4>Correção do Fator de Potência (Banco de Capacitores)</h4>
                <ul>
                    <li><b>Alvo:</b> Eliminar os 835 a 1.195 kVARh/mês de energia reativa excedente Fora de Ponta na subestação da <b>Rua Açu, 441</b> (R$ 4.913,95 em 12m).</li>
                    <li><b>Como executar:</b> Vistoria no controlador de fator de potência e células capacitivas existentes; reparametrização ou instalação de banco automático para manter FP ≥ <b>0,92</b>.</li>
                </ul>
            </div>
            <div class="step-box">
                <span class="badge-med">PRIORIDADE 5 • MÉDIA (DIAS 1 A 15)</span>
                <h4>Regularização da Demanda de Injeção Local (26,88 kWp)</h4>
                <ul>
                    <li><b>Alvo:</b> Contratar <b>11 kW de Demanda de Injeção</b> na UC 441 (hoje zerada).</li>
                    <li><b>Como executar:</b> Incluir no mesmo protocolo de revisão contratual da Cosern, reduzindo a tarifa cobrada sobre picos de injeção de R$ 41,31/kW para R$ 20,65/kW.</li>
                </ul>
            </div>
            <div class="step-box">
                <span class="badge-med">PRIORIDADE 6 • MÉDIA (DIAS 15 A 45)</span>
                <h4>Governança Financeira & Contestação Retroativa</h4>
                <ul>
                    <li><b>Débito Automático:</b> Unificar vencimentos e ativar débito automático nas 3 UCs (eliminando multas de 2% e juros de 1% a.m. recorrentes na Rua Açu, 429).</li>
                    <li><b>Auditoria Cosern:</b> Conferir comprovante da NF 160486431 (R$ 504,36), exigir memória de cálculo dos parcelamentos (R$ 4.013,07 em jul/26; R$ 1.345,56 em ago–set/26) e reclamar os créditos de 09/2025 zerados na UC 441.</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

# ------------------------------------------------------------------------------
# ABA 4: AUDITORIA RETROATIVA & PENDÊNCIAS COSERN
# ------------------------------------------------------------------------------
with tab4:
    st.subheader("Inconsistências Identificadas nas Faturas da Neoenergia Cosern (2025–2026)")

    a1, a2, a3 = st.columns(3)
    with a1:
        st.error("**1. Saldo SCEE Zerado em 09/2025 (UC 441)**")
        st.write(
            "Na série histórica da Sede Natal (Rua Açu, 441), o saldo acumulado caiu abruptamente de 25.241,1 kWh (08/2025) "
            "para **0,00 kWh em 09/2025**, retornando a 26.020,8 kWh em 10/2025 — exigindo auditoria de compensação junto à Cosern."
        )
    with a2:
        st.warning("**2. Parcelamentos & Encargos Recorrentes (UC 429)**")
        st.write(
            "Na unidade Rua Açu, 429, constam lançamentos de parcelamentos/encargos em diversos meses de 2025 e saltos "
            "em **07/2026 (R$ 4.013,07)**, **08/2026 (R$ 1.345,56)** e **09/2026 (R$ 1.345,56)** sem detalhamento contratual."
        )
    with a3:
        st.info("**3. Encargos NF 160486431 (R$ 504,36)**")
        st.write(
            "Lançamento de multa/juros referente à fatura de maio/2026. Necessário validar o comprovante de pagamento "
            "bancário para solicitar estorno imediato caso a quitação tenha ocorrido no vencimento."
        )

    st.divider()
    st.subheader("Histórico de Parcelamentos / Encargos Lançados na UC 3 (Rua Açu, 429)")
    df_parc = df_mensal[df_mensal["UC3_Parcelamentos_BRL"] > 0][["Mes", "UC3_Consumo_kWh", "UC3_Parcelamentos_BRL", "UC3_Fatura_BRL"]]
    fig_parc = px.bar(
        df_parc,
        x="Mes",
        y="UC3_Parcelamentos_BRL",
        text="UC3_Parcelamentos_BRL",
        color_discrete_sequence=["#D97706"],
    )
    fig_parc.update_traces(texttemplate="R$ %{text:,.2f}", textposition="outside")
    fig_parc.update_layout(
        height=330,
        margin=dict(l=20, r=20, t=30, b=20),
        xaxis_title="Mês/Ano",
        yaxis_title="Parcelamentos / Encargos (R$)",
        yaxis=dict(range=[0, 4700]),
    )
    st.plotly_chart(fig_parc, use_container_width=True)
>>>>>>> 21e946bdd0feff946b126f566a5980016a4cbba5
