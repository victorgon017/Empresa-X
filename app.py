
import streamlit as st

empresa = [
    "Empresa X",
    "Soluções digitais para pequenas empresas",
    "Barretos - SP"
]

texto_home = [
    "Criamos páginas e protótipos rápidos para apresentar sua empresa com clareza.",
    "Nosso foco é simplicidade, organização e resultado."
]

servicos = [
    "Sites institucionais (Home, Sobre e Contato)",
    "Prototipagem de sistemas (MVP)",
    "Painéis simples para uso interno"
]

sobre = [
    "Somos uma equipe focada em soluções práticas.",
    "Utilizamos prototipagem para validar ideias.",
    "Trabalhamos com organização e clareza da informação."
]

contato = [
    "contato@empresax.com.br",
    "(17) 0000-0000",
    "Segunda a sexta, das 8h às 17h"
]

st.set_page_config(
    page_title=empresa[0],
    page_icon="🏢",
    layout="wide"
)

st.markdown("""
<style>
.hero {
    border-radius: 18px;
    padding: 22px;
    border: 1px solid rgba(255,255,255,0.12);
    background: linear-gradient(135deg, rgba(0,212,255,0.18),
    rgba(0,120,184,0.05));
}
.card {
    border-radius: 16px;
    padding: 16px;
    border: 1px solid rgba(255,255,255,0.12);
    background: rgba(255,255,255,0.04);
}
.muted {
    opacity: 0.85;
}
</style>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="hero">
    <h1 style="margin:0;">{empresa[0]}</h1>
    <p class="muted" style="margin-top:6px;">
        {empresa[1]} • {empresa[2]}
    </p>
</div>
""", unsafe_allow_html=True)

pagina = st.sidebar.radio(
    "Menu",
    ["Home", "Serviços", "Sobre", "Contato"],
    index=0
)

imagem_home = "https://images.unsplash.com/photo-1521737604893-d14cc237f11d?w=1400"

if pagina == "Home":

    st.subheader("Bem-vindo")

    st.image(
        imagem_home,
        caption="Imagem ilustrativa da empresa",
        use_container_width=True
    )

    for linha in texto_home:
        st.write("•", linha)

elif pagina == "Serviços":

    st.subheader("Nossos serviços")

    for item in servicos:
        st.write("•", item)

elif pagina == "Sobre":

    st.subheader("Sobre a empresa")

    for linha in sobre:
        st.write("•", linha)

elif pagina == "Contato":

    st.subheader("Contato")

    st.write("• E-mail:", contato[0])
    st.write("• Telefone:", contato[1])
    st.write("• Horário:", contato[2])
