import streamlit as st  # type: ignore[import]
from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever

st.set_page_config(
    page_title="AI Restaurant Review Assistant",
    page_icon="🍕",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
.main {
    padding-top: 1rem;
}
.stButton>button {
    width: 100%;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# Header
st.title("🍕 AI Restaurant Review Assistant")
st.markdown("### Discover the Best Restaurants Using AI-Powered Review Analysis")

# Sidebar
with st.sidebar:
    st.header("📌 Project Details")
    st.write("**Project:** AI Restaurant Review Assistant")
    st.write("**Type:** RAG-Based Recommendation System")
    st.write("**LLM:** Llama 3")
    st.write("**Vector Database:** ChromaDB")
    st.write("**Framework:** LangChain")

# LLM Setup
model = OllamaLLM(model="llama3")

template = """
You are an expert restaurant recommendation assistant.

Here are some restaurant reviews:
{reviews}

Question:
{question}

Provide a clear and helpful answer based only on the reviews.
"""

prompt = ChatPromptTemplate.from_template(template)
chain = prompt | model

# User Input
question = st.text_input(
    "🔍 Ask your question",
    placeholder="Which restaurant serves the best pizza?"
)

if st.button("Get Recommendation 🚀"):

    if question.strip():

        with st.spinner("Analyzing restaurant reviews..."):

            reviews = retriever.invoke(question)

            result = chain.invoke({
                "reviews": reviews,
                "question": question
            })

        st.success("Analysis Complete ✅")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("📄 Retrieved Reviews")
            st.write(reviews)

        with col2:
            st.subheader("🤖 AI Recommendation")
            st.write(result)

    else:
        st.warning("Please enter a question.")