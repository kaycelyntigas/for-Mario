import streamlit as st

# --- Page Config ---
st.set_page_config(page_title="for Mario", layout="wide")

# --- Custom CSS (all fonts Cinzel) ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;700&display=swap');

    html, body, [data-testid="stAppViewContainer"], .css-18e3th9, .css-1d391kg, .css-1v0mbdj {
        font-family: 'Cinzel', serif !important;
    }
    h1, h2, h3, h4, h5, h6, p, div, button, span {
        font-family: 'Cinzel', serif !important;
        font-weight: 700;
        text-align: center;
    }
    .stButton>button {
        font-family: 'Cinzel', serif !important;
        font-weight: 700 !important;
        font-size: 18px !important;
        border-radius: 10px !important;
        padding: 10px 20px !important;
        margin: 10px !important;
    }
    iframe {
        border-radius: 12px;
        box-shadow: 0 6px 18px rgba(0,0,0,0.12);
    }
    </style>
""", unsafe_allow_html=True)

# --- Session State for Navigation ---
if "page" not in st.session_state:
    st.session_state.page = "opening"  # start on opening page

def go(page_name):
    st.session_state.page = page_name

# --- Opening Page ---
if st.session_state.page == "opening":
    st.markdown("<h2>Happy Birthday, Mario</h2>", unsafe_allow_html=True)
    st.button("to the rabbit hole", on_click=lambda: go("home"))

# --- Title Page ---
elif st.session_state.page == "home":
    st.markdown('<h1>Enjoy :D</h1>', unsafe_allow_html=True)

    if st.button("to our painted canvasses"):
        go("gallery")

    # Canva Website Button (replace with your real Canva link)
    canva_link = "https://liwletter.my.canva.site/beige-black-vintage-formal-calligraphy-old-fashioned-letter"
    st.markdown(f"""
    <a href="{canva_link}" target="_blank">
        <button style="font-family:Cinzel,serif;font-weight:700;font-size:18px;border-radius:10px;padding:10px 20px;margin:10px;">
        journal entry #0921
        </button>
    </a>
    """, unsafe_allow_html=True)

# --- Gallery Page ---
elif st.session_state.page == "gallery":
    wix_url = "https://kaycelyntigas.wixsite.com/mario"  # your Wix link
    st.markdown(f"""
    <a href="{wix_url}" target="_blank">
        <button style="font-family:Cinzel,serif;font-weight:700;font-size:18px;
        border-radius:10px;padding:10px 20px;margin:20px;cursor:pointer;">
        Show More
        </button>
</a>
""", unsafe_allow_html=True
    )

    st.button("Home", on_click=lambda: go("home"))