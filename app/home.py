from preprocessing import clean_text
from pathlib import Path
import streamlit as st
import pandas as pd
import joblib
import pytesseract
from PIL import Image
import re
from collections import defaultdict

# Tesseract OCR path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Page settings
st.set_page_config(
    page_title="AI Fake Review Detector",
    page_icon="🛒",
    layout="wide"
)

# Load CSS
css_file = Path(__file__).parent / "style.css"

with open(css_file, encoding="utf-8") as f:
    st.markdown(
        f"<style>{f.read()}</style>",
        unsafe_allow_html=True
    )

st.markdown(
"""
    <div class="project-title">
        🛒 AI-Based Fake Review Detection & Product Trust Analyzer
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown("---")

st.markdown(
"""<div class="welcome-card">

<div class="welcome-title">👋 Welcome!</div>

<div class="welcome-text">
AI-powered system to analyze product reviews and
identify suspicious or computer-generated reviews.
</div>

<div class="feature-grid">

<div class="feature-box">
<div class="feature-icon">🤖</div>
<div>
<b>Fake Review Detection</b>
<small>AI-powered review analysis</small>
</div>
</div>

<div class="feature-box">
<div class="feature-icon">⭐</div>
<div>
<b>Product Trust Score</b>
<small>Overall review trust level</small>
</div>
</div>

<div class="feature-box">
<div class="feature-icon">📊</div>
<div>
<b>Review Analytics</b>
<small>Graphs and review statistics</small>
</div>
</div>

<div class="feature-box">
<div class="feature-icon">📷</div>
<div>
<b>Screenshot Analysis</b>
<small>OCR-based review detection</small>
</div>
</div>

</div>

</div>""",
unsafe_allow_html=True
)

# =========================================================
# LOAD TRAINED AI MODEL
# =========================================================

model = joblib.load("model/fake_review_model.pkl")
vectorizer = joblib.load("model/tfidf_vectorizer.pkl")


# =========================================================
# 3. ANALYZE MULTIPLE REVIEWS
# =========================================================

st.subheader("📋 Analyze Multiple Reviews")

multiple_reviews = st.text_area(
    "Enter multiple reviews (one review per line):",
    placeholder="Review 1\nReview 2\nReview 3"
)

if st.button("📊 Analyze All Reviews"):

    reviews = [
        review.strip()
        for review in multiple_reviews.split("\n")
        if review.strip()
    ]

    if reviews:

        cleaned_reviews = [
            clean_text(review)
            for review in reviews
        ]

        review_vectors = vectorizer.transform(
            cleaned_reviews
        )

        predictions = model.predict(
            review_vectors
        )

        total_reviews = len(predictions)

        # CG = Fake
        fake_count = sum(
            prediction == "CG"
            for prediction in predictions
        )

        # OR = Genuine
        genuine_count = sum(
            prediction == "OR"
            for prediction in predictions
        )

        # -------------------------------------------------
        # SINGLE REVIEW
        # -------------------------------------------------

        if total_reviews == 1:

            prediction = predictions[0]

            probabilities = model.predict_proba(
                review_vectors
            )[0]

            confidence = max(probabilities) * 100

            st.subheader("🤖 AI Prediction")

            if prediction == "CG":
                st.error(
                    "❌ Fake / Computer Generated Review"
                )
            else:
                st.success(
                    "✅ Genuine / Original Review"
                )

            st.write(
                f"Confidence: **{confidence:.2f}%**"
            )

            # No graph
            # No Product Trust Score

        # -------------------------------------------------
        # MULTIPLE REVIEWS
        # -------------------------------------------------

        else:

            genuine_percentage = (
                genuine_count / total_reviews
            ) * 100

            fake_percentage = (
                fake_count / total_reviews
            ) * 100

            # Product Trust Score
            trust_score = genuine_percentage

            # Create graph data
            chart_data = pd.DataFrame({
                "Review Type": [
                    "Genuine",
                    "Fake"
                ],
                "Count": [
                    genuine_count,
                    fake_count
                ]
            })

            # =================================================
            # LEFT + RIGHT LAYOUT
            # =================================================

            left_col, right_col = st.columns(
                [1, 1],
                gap="large"
            )

            # -------------------------------------------------
            # LEFT SIDE - ANALYSIS + TRUST SCORE
            # -------------------------------------------------

            with left_col:

                st.subheader(
                    "📊 Overall Review Analysis"
                )

                st.write(
                    f"**Total Reviews:** {total_reviews}"
                )

                st.write(
                    f"**Genuine Reviews:** {genuine_count}"
                )

                st.write(
                    f"**Fake Reviews:** {fake_count}"
                )

                st.write(
                    f"**Genuine Percentage:** "
                    f"{genuine_percentage:.2f}%"
                )

                st.write(
                    f"**Fake Percentage:** "
                    f"{fake_percentage:.2f}%"
                )

                st.subheader(
                    "⭐ Overall Product Trust Score"
                )

                st.progress(
                    int(trust_score)
                )

                st.write(
                    f"**{trust_score:.2f} / 100**"
                )

            # -------------------------------------------------
            # RIGHT SIDE - GRAPH
            # -------------------------------------------------

            with right_col:

                st.subheader(
                    "📊 Review Distribution"
                )

                st.bar_chart(
                    chart_data.set_index(
                        "Review Type"
                    ),
                    height=300
                )

    else:

        st.warning(
            "Please enter at least one review."
        )
# =========================================================
# 4. SCREENSHOT + OCR
# =========================================================

st.subheader("📷 Analyze Review Screenshot")

# ---------------------------------------------------------
# UPLOAD + IMAGE SIDE BY SIDE
# ---------------------------------------------------------

upload_col, image_col = st.columns(
    [1, 1],
    gap="large"
)

with upload_col:

    uploaded_image = st.file_uploader(
        "Upload a screenshot containing product reviews",
        type=["png", "jpg", "jpeg"]
    )

with image_col:

    if uploaded_image is not None:

        image = Image.open(uploaded_image)

        st.image(
            image,
            caption="Uploaded Review Screenshot",
            width=500
        )


# ---------------------------------------------------------
# EXTRACT TEXT
# ---------------------------------------------------------

if uploaded_image is not None:

    if st.button("🔍 Analyze Screenshot Review"):

        image = Image.open(uploaded_image)

        # -------------------------------------------------
        # OCR
        # -------------------------------------------------

        ocr_data = pytesseract.image_to_data(
            image,
            output_type=pytesseract.Output.DICT
        )

        lines = defaultdict(list)

        for i, text in enumerate(
            ocr_data["text"]
        ):

            text = text.strip()

            if not text:
                continue

            try:

                confidence = float(
                    ocr_data["conf"][i]
                )

            except (
                ValueError,
                TypeError
            ):

                continue

            if confidence < 40:
                continue

            key = (
                ocr_data["block_num"][i],
                ocr_data["par_num"][i],
                ocr_data["line_num"][i]
            )

            lines[key].append({
                "text": text,
                "left": ocr_data["left"][i]
            })


        # -------------------------------------------------
        # BUILD OCR LINES
        # -------------------------------------------------

        raw_lines = []

        for words in lines.values():

            words.sort(
                key=lambda item: item["left"]
            )

            line_text = " ".join(
                word["text"]
                for word in words
            )

            if line_text.strip():

                raw_lines.append(
                    line_text.strip()
                )


        # -------------------------------------------------
        # OCR CLEANING
        # -------------------------------------------------

        unwanted_labels = [

            "ai-generated summary",
            "write a review",
            "see original",
            "read more",
            "verified purchase",
            "customer reviews",
            "reviews from",
            "based on"
        ]

        date_patterns = [

            r"\b\d+\s*(minute|minutes|min|hour|hours|day|days|week|weeks|month|months|year|years)\s+ago\b",

            r"\b(today|yesterday)\b"
        ]

        cleaned_lines = []

        for line in raw_lines:

            line = re.sub(
                r"^[^A-Za-z0-9]+",
                "",
                line
            ).strip()

            if not line:
                continue

            lower_line = line.lower()

            if any(
                label in lower_line
                for label in unwanted_labels
            ):

                continue

            if any(
                re.search(
                    pattern,
                    lower_line
                )
                for pattern in date_patterns
            ):

                continue

            letters = sum(
                char.isalpha()
                for char in line
            )

            digits = sum(
                char.isdigit()
                for char in line
            )

            if letters < 5:
                continue

            if digits > letters:
                continue

            alpha_only = "".join(
                char.lower()
                for char in line
                if char.isalpha()
            )

            if (
                len(alpha_only) >= 4
                and len(set(alpha_only)) <= 2
            ):

                continue

            cleaned_lines.append(line)


        cleaned_text = "\n".join(
            cleaned_lines
        )


        # =================================================
        # OUTPUT + GRAPH SIDE BY SIDE
        # =================================================

        if cleaned_text.strip():

            output_col, graph_col = st.columns(
                [1, 1],
                gap="large"
            )


            # -------------------------------------------------
            # LEFT - EXTRACTED TEXT + AI RESULT
            # -------------------------------------------------

            with output_col:

                st.subheader(
                    "📝 Extracted Review Text"
                )

                st.text_area(
                    "Review text detected from screenshot:",
                    cleaned_text,
                    height=300
                )


                # AI Prediction

                cleaned_ocr_text = clean_text(
                    cleaned_text
                )

                ocr_vector = vectorizer.transform(
                    [cleaned_ocr_text]
                )

                ocr_prediction = model.predict(
                    ocr_vector
                )[0]

                ocr_probabilities = model.predict_proba(
                    ocr_vector
                )[0]

                ocr_confidence = (
                    max(ocr_probabilities) * 100
                )


                st.subheader(
                    "🤖 AI Prediction"
                )

                if ocr_prediction == "CG":

                    st.error(
                        "❌ Fake / Computer Generated Review"
                    )

                else:

                    st.success(
                        "✅ Genuine / Original Review"
                    )

                st.write(
                    f"Confidence: "
                    f"**{ocr_confidence:.2f}%**"
                )


            # -------------------------------------------------
            # RIGHT - GRAPH
            # -------------------------------------------------

            with graph_col:

                fake_probability = 0
                genuine_probability = 0

                for class_name, probability in zip(
                    model.classes_,
                    ocr_probabilities
                ):

                    if class_name == "CG":

                        fake_probability = (
                            probability * 100
                        )

                    elif class_name == "OR":

                        genuine_probability = (
                            probability * 100
                        )


                probability_data = pd.DataFrame({
                    "Review Type": [
                        "Genuine",
                        "Fake"
                    ],
                    "Probability (%)": [
                        genuine_probability,
                        fake_probability
                    ]
                })


                st.subheader(
                    "📊 Prediction Probability"
                )

                st.bar_chart(
                    probability_data.set_index(
                        "Review Type"
                    ),
                    height=300
                )


        else:

            st.warning(
                "No readable review text found "
                "in the screenshot."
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