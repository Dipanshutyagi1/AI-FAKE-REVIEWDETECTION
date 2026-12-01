import streamlit as st
from pathlib import Path


# =========================================================
# PAGE SETTINGS
# =========================================================

st.set_page_config(
    page_title="About | AI Fake Review Detector",
    page_icon="ℹ️",
    layout="wide"
)


# =========================================================
# LOAD CSS
# =========================================================

css_file = Path(__file__).parent.parent / "style.css"

with open(css_file, encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )


# =========================================================
# PAGE HEADER
# =========================================================

st.markdown(
    """
    <div class="about-header">
        <div class="about-icon">🛒</div>
        <div class="about-title">
            About the Project
        </div>
        <div class="about-subtitle">
            AI-Based Fake Review Detection & Product Trust Analyzer
        </div>
    </div>
    """,
    unsafe_allow_html=True
)


# =========================================================
# ABOUT PROJECT
# =========================================================

st.markdown("## 📌 About the Project")

st.write(
    """
    The AI-Based Fake Review Detection & Product Trust Analyzer
    is a Machine Learning based system designed to analyze product
    reviews and identify whether they are Genuine or
    Computer Generated.
    
    The system can analyze individual reviews, multiple reviews,
    and reviews extracted from screenshots using OCR technology.
    """
)


# =========================================================
# OBJECTIVE
# =========================================================

st.markdown("## 🎯 Project Objective")

objective_col1, objective_col2 = st.columns(2)

with objective_col1:

    st.markdown(
        """
        ### 🤖 Fake Review Detection

        Identify suspicious or computer-generated reviews
        using a trained Machine Learning model.
        """
    )

with objective_col2:

    st.markdown(
        """
        ### ⭐ Product Trust Analysis

        Analyze multiple reviews and calculate an overall
        Product Trust Score based on the genuine reviews.
        """
    )


# =========================================================
# HOW IT WORKS
# =========================================================

st.markdown("## ⚙️ How It Works")

st.markdown(
    """
    **1️⃣ Review Input**

    The user enters one or multiple product reviews.

    **2️⃣ Text Preprocessing**

    The review text is cleaned and prepared for analysis.

    **3️⃣ TF-IDF Feature Extraction**

    Text is converted into numerical features using
    TF-IDF.

    **4️⃣ Machine Learning Prediction**

    The trained model classifies the review as
    **Genuine** or **Computer Generated**.

    **5️⃣ Review Analytics**

    Multiple reviews are analyzed to calculate genuine
    and fake review percentages.

    **6️⃣ Product Trust Score**

    The genuine review percentage is used to calculate
    the overall Product Trust Score.

    **7️⃣ Screenshot Analysis**

    Review screenshots can be processed using OCR,
    after which the extracted text is analyzed by
    the same trained model.
    """
)


# =========================================================
# TECHNOLOGIES
# =========================================================

st.markdown("## 🧰 Technologies Used")

tech_col1, tech_col2, tech_col3 = st.columns(3)

with tech_col1:

    st.markdown(
        """
        ### 🐍 Python

        Main programming language used
        to develop the project.
        """
    )

with tech_col2:

    st.markdown(
        """
        ### 🤖 Machine Learning

        Trained classification model used
        for fake review detection.
        """
    )

with tech_col3:

    st.markdown(
        """
        ### 🌐 Streamlit

        Used to create the interactive
        web application.
        """
    )


tech_col4, tech_col5, tech_col6 = st.columns(3)

with tech_col4:

    st.markdown(
        """
        ### 🔢 TF-IDF

        Converts review text into
        numerical features.
        """
    )

with tech_col5:

    st.markdown(
        """
        ### 📷 Tesseract OCR

        Extracts review text from
        uploaded screenshots.
        """
    )

with tech_col6:

    st.markdown(
        """
        ### 📊 Pandas

        Used for dataset handling
        and review analysis.
        """
    )


# =========================================================
# TRUST SCORE
# =========================================================

st.markdown("## ⭐ Product Trust Score")

st.write(
    """
    The Product Trust Score represents the percentage of
    reviews classified as Genuine among the analyzed
    multiple reviews.

    A higher score indicates a higher proportion of
    Genuine reviews in the analyzed review set.
    """
)

st.info(
    "Example: If 8 out of 10 reviews are classified as "
    "Genuine, the Product Trust Score is 80 / 100."
)


# =========================================================
# SCREENSHOT + OCR
# =========================================================

st.markdown("## 📷 Screenshot & OCR Analysis")

st.write(
    """
    The application also supports review screenshots.
    Tesseract OCR extracts readable text from the uploaded
    screenshot, removes common interface text and OCR
    noise, and sends the cleaned review text to the
    trained Machine Learning model.
    """
)


# =========================================================
# FUTURE SCOPE
# =========================================================

st.markdown("## 🚀 Future Scope")

future_col1, future_col2 = st.columns(2)

with future_col1:

    st.markdown(
        """
        - 🌐 Real-time product review collection
        - 🛍️ E-commerce platform integration
        - 📱 Mobile-friendly application
        """
    )

with future_col2:

    st.markdown(
        """
        - 🧠 Advanced NLP models
        - 📈 More detailed review analytics
        - 🔍 Improved OCR and review extraction
        """
    )


# =========================================================
# INTERNSHIP
# =========================================================

st.markdown("## 🎓 Internship Project")

st.info(
    "AI-Based Fake Review Detection & Product Trust Analyzer"
    " — developed as an internship project."
)


# =========================================================
# FOOTER
# =========================================================

st.markdown(
    """
    <div class="project-footer">
        <b>🛒 AI-Based Fake Review Detection & Product Trust Analyzer</b>
        <br>
        <span>Machine Learning • NLP • OCR • Streamlit</span>
        <br><br>
        © 2026 Internship Project
    </div>
    """,
    unsafe_allow_html=True
)