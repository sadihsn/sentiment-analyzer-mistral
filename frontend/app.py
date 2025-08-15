import streamlit as st
import requests

st.title("Sentiment Analyzer (Mistral)")

# User input
text_input = st.text_area("Enter your sentence here:")

# Button click event
if st.button("Analyze"):
    try:
        res = requests.post(
            "http://localhost:8000/analyze/",
            data={"text": text_input}
        )
        res.raise_for_status()
        sentiment = res.json().get("sentiment", "Error")
        st.subheader("Predicted Sentiment:")
        st.write(sentiment)
    except requests.RequestException as e:
        st.error(f"Request failed: {str(e)}")
    except ValueError:
        st.error("Invalid JSON response from API")