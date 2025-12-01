import streamlit as st
from main import search_reviews

# -----------------------------
# 🎨 Page Config
# -----------------------------
st.set_page_config(
    page_title="Restaurant Review Finder",
    page_icon="🍽️",
    layout="centered",
)

# -----------------------------
# 🍽️ Header
# -----------------------------
st.markdown("""
    <div style="text-align:center;">
        <h1 style="color:#C0392B;">🍽️ Restaurant Review Finder</h1>
        <p style="font-size:18px; color:#555;">
            Search real customer reviews instantly using AI 🔍
        </p>
    </div>
""", unsafe_allow_html=True)

# -----------------------------
# 🔎 Search Box
# -----------------------------
st.markdown("### What would you like to know?")
query = st.text_input(
    "", 
    placeholder="Example: 'Show me positive reviews about pasta'",
)

search_button = st.button("Search Reviews", use_container_width=True)

# -----------------------------
# 📌 Search Action
# -----------------------------
if search_button and query:
    with st.spinner("Analyzing reviews... 🍲"):
        answer = search_reviews(query)

    st.markdown("---")
    st.markdown("## 🍕 Restaurant Answer")
    
    st.markdown(f"""
        <div style="
            background-color: #FFF8F0;
            padding: 20px;
            border-radius: 15px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.1);
            border-left: 6px solid #C0392B;
        ">
            <p style="font-size:17px; color:#333;">{answer}</p>
        </div>
    """, unsafe_allow_html=True)
