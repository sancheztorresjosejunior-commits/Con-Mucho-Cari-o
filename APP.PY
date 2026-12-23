import streamlit as st
import math
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Mi corazón ❤️",
    page_icon="❤️",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #050505;
}
h1 {
    color: #ff1744;
    text-align: center;
}
</style>
""", unsafe_allow_html=True)

st.title("❤️ Un corazón para ti")

frase = st.text_input("Escribe tu frase", "TE AMO")

svg = """
<svg viewBox="0 0 900 700"
     width="100%" xmlns="http://www.w3.org/2000/svg">
"""

for t in range(0, 360, 4):
    rad = math.radians(t)

    x = 16 * math.sin(rad) ** 3
    y = (13 * math.cos(rad)
         - 5 * math.cos(2 * rad)
         - 2 * math.cos(3 * rad)
         - math.cos(4 * rad))

    px = 450 + x * 20
    py = 340 - y * 20

    svg += f'''
    <text x="{px}" y="{py}"
    fill="#ff1744"
    font-size="12"
    font-weight="bold"
    text-anchor="middle">{frase}</text>
    '''

svg += "</svg>"

components.html(
    f"""
    <div style="background:#050505; width:100%;">
    {svg}
    </div>
    """,
    height=700
)