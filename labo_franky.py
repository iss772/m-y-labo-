import streamlit as st
import matplotlib.pyplot as plt

# États possibles
emotions = ["Heureux", "Triste", "Curieux", "Fatigué", "Excité"]
actions = ["Se déplace", "Parle", "Étudie", "Se repose"]

# Historique pour le graphique
if 'emotion_history' not in st.session_state:
    st.session_state['emotion_history'] = []
if 'time_steps' not in st.session_state:
    st.session_state['time_steps'] = []

# Variables d'état
if 'emotion' not in st.session_state:
    st.session_state['emotion'] = 'Neutre'
if 'action' not in st.session_state:
    st.session_state['action'] = 'Inactif'
if 'step' not in st.session_state:
    st.session_state['step'] = 0
if 'powered' not in st.session_state:
    st.session_state['powered'] = False  # False = éteint

# Mapping couleur pour avatar et voyants
color_map = {
    "Heureux": "yellow",
    "Triste": "blue",
    "Curieux": "orange",
    "Fatigué": "gray",
    "Excité": "red",
    "Neutre": "white"
}

st.title("🛠️ Labo Virtuel de Franky")

# Bouton Allumer / Éteindre
if st.button("Allumer / Éteindre"):
    st.session_state['powered'] = not st.session_state['powered']

# Cercle tournant animé
powered_color = "green" if st.session_state['powered'] else "red"
st.markdown(f"""
<div style="
width:50px; height:50px; border-radius:50%; border:5px solid {powered_color}; 
margin:auto; animation: spin 1s linear infinite;">
</div>
<style>
@keyframes spin {{
  0% {{ transform: rotate(0deg); }}
  100% {{ transform: rotate(360deg); }}
}}
</style>
""", unsafe_allow_html=True)

# Avatar
st.markdown(
    f"<div style='width:150px; height:150px; background-color:{color_map[st.session_state['emotion']]}; border-radius:50%; margin:auto; border:3px solid black'></div>",
    unsafe_allow_html=True
)

st.subheader(f"Émotion actuelle : {st.session_state['emotion']}")
st.subheader(f"Action en cours : {st.session_state['action']}")

# Boutons pour changer émotion (activé seulement si allumé)
if st.session_state['powered']:
    st.write("### Changer l'émotion :")
    cols = st.columns(len(emotions))
    for idx, e in enumerate(emotions):
        if cols[idx].button(e):
            st.session_state['emotion'] = e
            st.session_state['step'] += 1
            st.session_state['time_steps'].append(st.session_state['step'])
            st.session_state['emotion_history'].append(e)

    st.write("### Changer l'action :")
    cols2 = st.columns(len(actions))
    for idx, a in enumerate(actions):
        if cols2[idx].button(a):
            st.session_state['action'] = a

# Voyants LED simulés (émotion)
st.write("### Voyants LED de l'émotion :")
led_cols = st.columns(len(emotions))
for idx, e in enumerate(emotions):
    color = color_map[e] if st.session_state['emotion'] == e else "lightgray"
    led_cols[idx].markdown(
        f"<div style='width:30px; height:30px; background-color:{color}; border-radius:50%; margin:auto; border:1px solid black'></div>",
        unsafe_allow_html=True
    )

# Graphique historique émotions
if st.session_state['emotion_history']:
    fig, ax = plt.subplots(figsize=(6,2))
    ax.plot(st.session_state['time_steps'], st.session_state['emotion_history'], marker='o')
    ax.set_yticks(range(len(emotions)))
    ax.set_yticklabels(emotions)
    ax.set_xlabel("Étapes")
    ax.set_title("Historique des émotions")
    st.pyplot(fig)
