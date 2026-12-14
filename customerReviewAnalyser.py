import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import APIError
from pydantic import BaseModel, Field

st.set_page_config(page_title="Customer Review Analyzer")


class ReviewAnalysis(BaseModel):
    sentiment: str = Field(pattern=r"^(positive|negative|neutral)$")
    rating: int = Field(ge=1, le=5)
    pros: list[str]
    cons: list[str]
    recommended_action: str


EXAMPLE_REVIEW = (
    "I ordered the wireless earbuds last week. Sound quality is amazing and "
    "battery lasts all day, but the case feels cheap and it arrived two days "
    "late. Probably won't buy from this brand again."
)

SAMPLE_REVIEWS = [
    EXAMPLE_REVIEW,
    "The reusable water bottle keeps drinks cold for hours and feels sturdy. "
    "The lid is difficult to clean, though.",
    "The desk lamp stopped working after three days, and customer support "
    "hasn't replied to my messages.",
]

load_dotenv()


@st.cache_resource
def get_client() -> genai.Client:
    return genai.Client()


def analyze_review(review: str) -> ReviewAnalysis:
    response = get_client().models.generate_content(
        model="gemini-3.7-flash",
        contents=review,
        config=types.GenerateContentConfig(
            response_mime_type="application/json",
            response_schema=ReviewAnalysis,
        ),
    )

    if not response.text:
        raise ValueError("The model returned an empty response.")

    return ReviewAnalysis.model_validate_json(response.text)


def show_analysis(analysis: ReviewAnalysis) -> None:
    sentiment_column, rating_column = st.columns(2)
    sentiment_column.metric("Sentiment", analysis.sentiment.title())
    rating_column.metric("Rating", f"{analysis.rating} / 5")

    pros_column, cons_column = st.columns(2)
    with pros_column:
        st.subheader("Pros")
        if analysis.pros:
            for pro in analysis.pros:
                st.markdown(f"- {pro}")
        else:
            st.write("None identified.")

    with cons_column:
        st.subheader("Cons")
        if analysis.cons:
            for con in analysis.cons:
                st.markdown(f"- {con}")
        else:
            st.write("None identified.")

    st.subheader("Recommended action")
    st.write(analysis.recommended_action)


st.title("Customer Review Analyzer")
st.caption("Turn customer feedback into structured, actionable insights.")

single_review_tab, dashboard_tab = st.tabs(
    ["Analyze a review", "Sample dashboard"]
)

with single_review_tab:
    review = st.text_area(
        "Customer review",
        value=EXAMPLE_REVIEW,
        height=160,
    )

    if st.button("Analyze review", type="primary"):
        if not review.strip():
            st.warning("Enter a customer review before analyzing.")
        else:
            try:
                with st.spinner("Analyzing review..."):
                    analysis = analyze_review(review.strip())
                show_analysis(analysis)
            except (APIError, ValueError) as exc:
                st.error(f"Review analysis failed: {exc}")

with dashboard_tab:
    st.write("Analyze three sample reviews and compare their sentiment and ratings.")

    if st.button("Analyze sample reviews", type="primary"):
        results: list[tuple[int, ReviewAnalysis]] = []
        errors: list[str] = []

        for index, sample_review in enumerate(SAMPLE_REVIEWS, start=1):
            try:
                with st.spinner(
                    f"Analyzing review {index} of {len(SAMPLE_REVIEWS)}..."
                ):
                    analysis = analyze_review(sample_review)
                results.append((index, analysis))
            except (APIError, ValueError) as exc:
                errors.append(f"Review {index}: {exc}")

        if results:
            st.subheader("Review summaries")
            for index, analysis in results:
                st.write(
                    f"Review {index}: **{analysis.sentiment.title()}** · "
                    f"Rating: **{analysis.rating}/5**"
                )
                with st.expander(f"Review {index} details"):
                    st.caption(SAMPLE_REVIEWS[index - 1])
                    show_analysis(analysis)

        for error in errors:
            st.error(f"Could not analyze {error}")
