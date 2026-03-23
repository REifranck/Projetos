import streamlit as st

# Configuração da página
st.set_page_config(page_title="Calculadora de Consumo de Energia", page_icon="⚡")

# Título
st.title("⚡ Calculadora de Consumo de Energia")
st.markdown("Calcule o consumo e custo dos seus aparelhos")

# Presets
st.subheader("Atalhos Rápidos")
presets = [
    {"name": "Ar Condicionado", "potencia": 1400, "horas": 8},
    {"name": "Geladeira", "potencia": 150, "horas": 24},
    {"name": "Chuveiro", "potencia": 5500, "horas": 0.5},
    {"name": "TV", "potencia": 100, "horas": 5},
    {"name": "Computador", "potencia": 300, "horas": 8},
    {"name": "Lâmpada LED", "potencia": 10, "horas": 8},
]

cols = st.columns(3)
for i, p in enumerate(presets):
    if cols[i % 3].button(p["name"]):
        st.session_state.aparelho = p["name"]
        st.session_state.potencia = p["potencia"]
        st.session_state.horas = p["horas"]

# Inputs
st.subheader("Dados do Aparelho")
aparelho = st.text_input("Nome do Aparelho", value=st.session_state.get("aparelho", ""), placeholder="Ex: Ar Condicionado")
potencia = st.number_input("Potência (watts)", min_value=0.0, value=st.session_state.get("potencia", 0.0), step=0.1)
horas = st.number_input("Horas/dia", min_value=0.0, max_value=24.0, value=st.session_state.get("horas", 0.0), step=0.5)
tarifa = st.number_input("Tarifa R$/kWh", min_value=0.0, value=0.75, step=0.01)

# Calcular
if st.button("Calcular Consumo"):
    if aparelho and potencia > 0 and horas >= 0 and horas <= 24 and tarifa >= 0:
        consumo_diario = (potencia * horas) / 1000
        consumo_mensal = consumo_diario * 30
        custo_mensal = consumo_mensal * tarifa
        custo_anual = custo_mensal * 12

        # Classificação
        if consumo_mensal <= 10:
            classificacao = "Baixo"
            cor = "🟢"
            pct = 0.2
        elif consumo_mensal <= 50:
            classificacao = "Moderado"
            cor = "🟡"
            pct = 0.45
        elif consumo_mensal <= 150:
            classificacao = "Alto"
            cor = "🟠"
            pct = 0.7
        else:
            classificacao = "Muito Alto"
            cor = "🔴"
            pct = 0.95

        # Resultados
        st.subheader(f"Resultado para {aparelho}")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Consumo Diário", f"{consumo_diario:.2f} kWh")
            st.metric("Custo Mensal", f"R$ {custo_mensal:.2f}")
        with col2:
            st.metric("Consumo Mensal", f"{consumo_mensal:.2f} kWh")
            st.metric("Custo Anual", f"R$ {custo_anual:.2f}")

        st.write(f"**Classificação de Consumo:** {cor} {classificacao}")
        st.progress(pct)
    else:
        st.error("Por favor, preencha todos os campos corretamente.")

st.markdown("---")
st.caption("Baseado em 30 dias/mês • Valores estimados")