import streamlit as st

# Layout físico da roleta
ROULETA_FISICA = [0, 32, 15, 19, 4, 21, 2, 25, 17, 34, 6, 27, 13, 36, 11, 30, 8, 23, 10, 5, 24, 16, 33, 1, 20, 14, 31, 9, 22, 18, 29, 7, 28, 12, 35, 3, 26]

# Tabela de puxadas do seu PDF
TABELA = {0:[10,20,30], 1:[17], 2:[22], 3:[33], 4:[22], 5:[25,15,35], 6:[20], 7:[17], 8:[0,20], 9:[19], 10:[0], 11:[0,20], 12:[33,15], 13:[20], 14:[17], 15:[9,35], 16:[3], 17:[20,7], 18:[2], 19:[9], 20:[17], 21:[22], 22:[2], 23:[0], 24:[35,15,25], 25:[20,22], 26:[10], 27:[20], 28:[17], 29:[17], 30:[0,20], 31:[19], 32:[10], 33:[3], 34:[20], 35:[33,15], 36:[20]}

def get_vizinhos(n, qtd):
    idx = ROULETA_FISICA.index(n)
    return [ROULETA_FISICA[(idx + i) % 37] for i in range(-qtd, qtd + 1)]

st.title("🎰 LEO BET IA")
modo = st.sidebar.selectbox("MODO", ["HARD", "SEGURO"])
banca = st.sidebar.number_input("BANCA R$", value=100.0)

n1 = st.number_input("Último Número", min_value=0, max_value=36)
n2 = st.number_input("Penúltimo Número", min_value=0, max_value=36)

if st.button("ANALISAR"):
    if n1 in [5, 24] or n2 in [5, 24]:
        st.error("🔥 GATILHO 5/24 ATIVADO")
        alvos, v_qtd = [25, 15, 35], 1
    elif (n1 == 0 and n2 == 10) or (n1 == 10 and n2 == 0):
        st.warning("💎 PAR EXCLUSIVO 0-10")
        alvos, v_qtd = [0, 10], (1 if modo == "HARD" else 3)
    else:
        alvos, v_qtd = TABELA.get(n1, []), (1 if modo == "HARD" else 3)
    
    for a in alvos:
        st.success(f"ENTRADA: {a} e vizinhos {get_vizinhos(a, v_qtd)}")
