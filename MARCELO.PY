import streamlit as st

st.set_page_config(
    page_title="Para mi héroe 🕷️❤️",
    page_icon="🕷️",
    layout="centered"
)

st.markdown("""
<style>
body {
    background-color: #0e1117;
}
.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #e63946;
}
.subtitle {
    text-align: center;
    font-size: 20px;
    color: #f1faee;
}
.card {
    background-color: #1c1f26;
    padding: 25px;
    border-radius: 15px;
    box-shadow: 0 0 20px rgba(230,57,70,0.3);
    margin-top: 30px;
}
.text {
    font-size: 18px;
    color: #f1faee;
    line-height: 1.7;
    text-align: justify;
}
.footer {
    text-align: center;
    margin-top: 40px;
    font-size: 16px;
    color: #a8dadc;
}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="title">🕷️ Para mi héroe favorito ❤️</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Día del Amor y la Amistad</div>', unsafe_allow_html=True)

st.markdown("""
<div class="card">
<p class="text">
Amor mío,<br><br>
Puede que no uses un traje todos los días, pero salvas vidas con tu vocación,
con tu paciencia y con ese corazón enorme que tienes.
Eres mi doctor favorito y mi héroe personal.<br><br>

Como Spiderman, cargas responsabilidades grandes,
pero nunca pierdes tu humanidad, tu ternura y tu forma tan única de amar.
Gracias por cuidarme, por protegerme y por hacerme sentir segura en tu mundo.<br><br>

No necesito superpoderes mientras tenga tu mano,
ni telarañas mientras tenga tu abrazo.
Feliz Día del Amor y la Amistad,
mi héroe, mi compañero, mi amor.
</p>
</div>
""", unsafe_allow_html=True)

st.markdown("### 📸 Nuestros recuerdos")
st.write("Puedes subir aquí nuestras fotos favoritas 💕")

photos = st.file_uploader(
    "Sube una o varias fotos",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=True
)

if photos:
    for photo in photos:
        st.image(photo, use_container_width=True)

st.markdown('<div class="footer">🕷️ Con amor infinito ❤️</div>', unsafe_allow_html=True)
EOF
