# AI Restaurant Review System (RAG Based)

## Overview

AI Restaurant Review System is a Retrieval-Augmented Generation (RAG) based application that analyzes restaurant reviews and provides intelligent recommendations based on user queries. The system retrieves relevant reviews from a vector database and uses a Large Language Model (LLM) to generate accurate responses.

## Features

* Restaurant review analysis
* AI-powered recommendations
* Retrieval-Augmented Generation (RAG)
* Semantic search using vector embeddings
* Interactive Streamlit user interface
* Natural language question answering

## Technologies Used

* Python
* Streamlit
* LangChain
* ChromaDB
* Ollama
* Llama 3
* Pandas

## Project Structure

```text
app.py          # Streamlit UI
Main.py         # Main application logic
vector.py       # Vector database and retriever setup
realistic_restaurant_reviews(1).csv
requirements.txt
```

## How It Works

1. Restaurant reviews are loaded from a CSV file.
2. Reviews are converted into embeddings using Ollama Embeddings.
3. Embeddings are stored in ChromaDB.
4. User questions are processed through a RAG pipeline.
5. Relevant reviews are retrieved.
6. Llama 3 generates intelligent recommendations based on retrieved reviews.

## Sample Questions

* Which restaurant serves the best pizza?
* Recommend a highly rated restaurant.
* Which restaurant has the best customer reviews?
* Suggest a restaurant for family dining.

## Future Enhancements

* Sentiment Analysis
* Restaurant Rating Dashboard
* Review Summarization
* Location-Based Recommendations
* Multi-Restaurant Comparison

## Author

Rashanpreet Singh
