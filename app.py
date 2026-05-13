import streamlit as st

st.set_page_config(
    page_title="かたやまもんたろう",
    page_icon="🍑",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# スクロールバーと余白を消す
st.markdown("""
<style>
  #root > div:first-child { padding: 0; }
  .main .block-container { padding: 0; max-width: 100%; }
  header { display: none; }
  .stApp { overflow: hidden; }
</style>
""", unsafe_allow_html=True)

HTML = open("app.html", encoding="utf-8").read()
st.components.v1.html(HTML, height=900, scrolling=False)
