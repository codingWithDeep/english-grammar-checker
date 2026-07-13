import requests
import streamlit as st


# Page settings
st.set_page_config(
    page_title="English Grammar Checker",
    page_icon="✍️",
    layout="centered"
)


# Heavy styling
st.markdown(
    """
    <style>

    /* Main background */
    .stApp {
        background:
            radial-gradient(
                circle at 10% 20%,
                rgba(124, 58, 237, 0.35),
                transparent 35%
            ),
            radial-gradient(
                circle at 90% 80%,
                rgba(37, 99, 235, 0.35),
                transparent 35%
            ),
            linear-gradient(
                135deg,
                #090e1a 0%,
                #111827 50%,
                #090e1a 100%
            );
    }


    /* Main content area */
    .block-container {
        max-width: 850px;
        padding-top: 4rem;
        padding-bottom: 4rem;
    }


    /* Hide Streamlit elements */
    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    header {
        background: transparent;
    }


    /* Main title */
    h1 {
        text-align: center;
        font-size: 3.2rem !important;
        font-weight: 800 !important;

        background: linear-gradient(
            90deg,
            #a78bfa,
            #60a5fa,
            #22d3ee
        );

        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;

        margin-bottom: 10px !important;

        text-shadow:
            0px 0px 35px
            rgba(96, 165, 250, 0.25);
    }


    /* Subtitle */
    .subtitle {
        text-align: center;
        color: #aeb8cc;
        font-size: 17px;
        margin-bottom: 45px;
    }


    /* Textarea label */
    .stTextArea label {
        color: #e5e7eb !important;
        font-size: 17px !important;
        font-weight: 600 !important;
    }


    /* Textarea */
    .stTextArea textarea {

        min-height: 190px;

        color: #f8fafc !important;

        background:
            rgba(
                15,
                23,
                42,
                0.75
            ) !important;

        border:
            1px solid
            rgba(
                139,
                92,
                246,
                0.55
            ) !important;

        border-radius:
            18px !important;

        padding:
            20px !important;

        font-size:
            17px !important;

        line-height:
            1.7 !important;

        box-shadow:
            0px 15px 45px
            rgba(
                0,
                0,
                0,
                0.30
            );

        backdrop-filter:
            blur(20px);

        transition:
            all 0.3s ease;
    }


    /* Textarea focus */
    .stTextArea textarea:focus {

        border:
            1px solid
            #8b5cf6 !important;

        box-shadow:

            0px 0px 0px 3px
            rgba(
                139,
                92,
                246,
                0.18
            ),

            0px 15px 50px
            rgba(
                99,
                102,
                241,
                0.30
            ) !important;
    }


    /* Placeholder */
    .stTextArea textarea::placeholder {
        color:
            #718096 !important;
    }


    /* Button container */
    .stButton {
        margin-top: 20px;
    }


    /* Button */
    .stButton button {

        width: 100%;

        height: 58px;

        border: none;

        border-radius:
            15px;

        color:
            white;

        font-size:
            18px;

        font-weight:
            700;

        letter-spacing:
            0.5px;

        background:

            linear-gradient(
                90deg,
                #7c3aed,
                #2563eb,
                #0891b2
            );

        box-shadow:

            0px 12px 30px
            rgba(
                79,
                70,
                229,
                0.40
            );

        transition:
            all 0.3s ease;
    }


    /* Button hover */
    .stButton button:hover {

        color:
            white;

        border:
            none;

        transform:
            translateY(-3px);

        box-shadow:

            0px 18px 45px
            rgba(
                59,
                130,
                246,
                0.55
            );
    }


    /* Button click */
    .stButton button:active {

        transform:
            scale(0.98);
    }


    /* Result heading */
    h3 {

        color:
            #c4b5fd !important;

        margin-top:
            35px !important;

        padding-bottom:
            10px;

        border-bottom:

            1px solid
            rgba(
                139,
                92,
                246,
                0.35
            );
    }


    /* Result text */
    div[data-testid="stMarkdownContainer"] p {

        color:
            #dce4f3;

        font-size:
            16px;

        line-height:
            1.8;
    }


    /* Success, warning and error boxes */
    div[data-testid="stAlert"] {

        border-radius:
            15px;

        border:

            1px solid
            rgba(
                139,
                92,
                246,
                0.35
            );

        backdrop-filter:
            blur(20px);
    }


    /* Small footer text */
    .custom-footer {

        text-align:
            center;

        color:
            #64748b;

        font-size:
            13px;

        margin-top:
            45px;
    }

    /* Mobile responsive design */
@media screen and (max-width: 600px) {

    /* Mobile page spacing */
    .block-container {
        padding-top: 2rem !important;
        padding-left: 1rem !important;
        padding-right: 1rem !important;
        padding-bottom: 2rem !important;
    }

    /* Smaller title for phones */
    h1 {
        font-size: 2.15rem !important;
        line-height: 1.2 !important;
        margin-bottom: 8px !important;
    }

    /* Mobile subtitle */
    .subtitle {
        font-size: 14px !important;
        line-height: 1.5 !important;
        margin-bottom: 28px !important;
    }

    /* Input label */
    .stTextArea label {
        font-size: 15px !important;
    }

    /* Mobile textarea */
    .stTextArea textarea {
        min-height: 160px !important;
        padding: 15px !important;
        font-size: 16px !important;
        border-radius: 15px !important;
        line-height: 1.5 !important;
    }

    /* Mobile button */
    .stButton {
        margin-top: 14px !important;
    }

    .stButton button {
        height: 52px !important;
        font-size: 16px !important;
        border-radius: 13px !important;
    }

    /* Result heading */
    h3 {
        font-size: 21px !important;
        margin-top: 28px !important;
    }

    /* Result text */
    div[data-testid="stMarkdownContainer"] p {
        font-size: 15px;
        line-height: 1.7;
    }

    /* Made by Pritam */
    .made-by {
        margin-top: 30px !important;
        font-size: 12px !important;
        letter-spacing: 0.5px !important;
    }

    .made-by span {
        font-size: 15px !important;
    }

    }
    </style>
    """,

    unsafe_allow_html=True
)




st.title("English Grammar Checker")




st.markdown(
    """
    <p class="subtitle">

    ✨ Write confidently with
    AI-powered grammar correction

    </p>
    """,

    unsafe_allow_html=True
)


# OpenRouter API key
API_KEY = st.secrets["OPENROUTER_API_KEY"]


# User input
user_text = st.text_area(

    "📝 Enter your sentence:",

    placeholder=(
        "Type or paste your "
        "English sentence here..."
    )
)


# Button
if st.button(
    "✨ Check Grammar"
):

    if user_text.strip():

        prompt = (
            "Is this grammatically correct? "
            "If not, correct it and explain "
            "the mistake: "
            f"{user_text}"
        )


        response = requests.post(

            "https://openrouter.ai/api/v1/chat/completions",

            headers={
                "Authorization":
                f"Bearer {API_KEY}"
            },

            json={

                "model":
                "openrouter/free",

                "messages": [

                    {

                        "role":
                        "user",

                        "content":
                        prompt
                    }
                ]
            }
        )


        if response.status_code == 200:

            result = response.json()

            answer = (

                result["choices"][0]
                ["message"]["content"]

            )

            st.subheader(
                "✨ Result"
            )

            st.write(
                answer
            )


        else:

            st.error(

                "The free model is busy. "
                "Please try again."

            )


    else:

        st.warning(

            "Please enter a sentence."

        )


st.markdown(
    """
    <style>

    /* Made by Pritam */
    .made-by {
        text-align: center;
        margin-top: 45px;
        font-size: 15px;
        color: #94a3b8;
        letter-spacing: 1px;
    }

    .made-by span {
        font-size: 18px;
        font-weight: 800;

        background: linear-gradient(
            90deg,
            #a78bfa,
            #60a5fa,
            #22d3ee
        );

        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;

        text-shadow:
            0 0 25px
            rgba(96, 165, 250, 0.4);
    }

    </style>


    <div class="made-by">
        Built with 💜 by
        <span>CodingWithDee</span>
    </div>
    """,

    unsafe_allow_html=True
)