import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os
from PIL import Image

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

st.set_page_config(
    page_title="StyleSense AI",
    page_icon="👗",
    layout="wide"
)

# ----------- CUSTOM CSS --------------

st.markdown("""
<style>

body{
background-color:#f5f7fb;
}

.main-title{
font-size:40px;
font-weight:700;
color:#2d2d2d;
}

.subtitle{
font-size:18px;
color:#555;
}

.recommend-box{
background:#ffffff;
padding:20px;
border-radius:12px;
box-shadow:0px 4px 15px rgba(0,0,0,0.1);
}

</style>
""", unsafe_allow_html=True)

# ----------- HEADER -------------

st.markdown("<div class='main-title'>👗 StyleSense</div>", unsafe_allow_html=True)
st.markdown("<div class='subtitle'>Generative AI Powered Fashion Recommendation System</div>", unsafe_allow_html=True)

st.write("")

# ----------- SIDEBAR -------------

st.sidebar.title("User Preferences")

gender = st.sidebar.selectbox(
"Gender",
["Female","Male","Unisex"]
)

occasion = st.sidebar.selectbox(
"Occasion",
["Casual","Party","Office","Wedding","Vacation"]
)

season = st.sidebar.selectbox(
"Season",
["Summer","Winter","Spring","Autumn"]
)

style = st.sidebar.selectbox(
"Style Preference",
["Minimal","Streetwear","Elegant","Sporty","Trendy"]
)

color = st.sidebar.text_input("Favorite Colors")

budget = st.sidebar.selectbox(
"Budget Range",
["Low","Medium","High","Luxury"]
)

# ----------- IMAGE UPLOAD -------------

st.subheader("Upload Your Outfit (Optional)")

uploaded_file = st.file_uploader(
"Upload clothing image",
type=["jpg","png","jpeg"]
)

image_description = ""

if uploaded_file:

    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Outfit", width=300)

    image_description = "User uploaded clothing image for style analysis."

# ----------- GENERATE BUTTON -------------

generate = st.button("✨ Generate Style Recommendations")

# ----------- AI PROMPT -------------

def generate_prompt():

    prompt = f"""
You are a professional fashion stylist AI.

User Profile:
Gender: {gender}
Occasion: {occasion}
Season: {season}
Style Preference: {style}
Favorite Colors: {color}
Budget: {budget}

Task:
Provide:

1. Outfit recommendation
2. Styling tips
3. Trending fashion ideas
4. Accessories suggestions
5. Color combinations

Make the response well formatted.

"""

    if image_description:
        prompt += "User also uploaded an outfit image for inspiration."

    return prompt

# ----------- GENERATE RESPONSE -------------

if generate:

    with st.spinner("Generating fashion advice..."):

        prompt = generate_prompt()

        response = client.chat.completions.create(

            model="llama3-70b-8192",

            messages=[
                {"role":"system","content":"You are a professional fashion stylist."},
                {"role":"user","content":prompt}
            ],

            temperature=0.7
        )

        result = response.choices[0].message.content

        st.write("")
        st.subheader("✨ Your AI Fashion Guide")

        st.markdown(f"<div class='recommend-box'>{result}</div>", unsafe_allow_html=True)

# ----------- FOOTER -------------

st.write("")
st.write("---")
st.caption("StyleSense AI • Powered by Groq + Streamlit")