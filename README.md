# 🍽️ Restaurant Review Retriever

A **smart AI-powered tool** that retrieves and summarizes restaurant reviews from a dataset.  
Built with **Python, LangChain, Ollama, Chroma, and Streamlit**, this project allows users to quickly query restaurant reviews and get instant, AI-generated responses.

---

## 📖 Features

- Search and summarize restaurant reviews using **natural language queries**.
- Leverages **LangChain** for chain-of-thought AI reasoning.
- Uses **Ollama LLM** for natural language generation.
- Stores embeddings in **Chroma vector database** for fast similarity search.
- Beautiful **Streamlit UI** for easy interaction.
- Handles custom queries about dishes, ratings, or restaurant experiences.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| LangChain | AI framework for building retriever & prompt chains |
| Ollama | LLM model for question answering |
| Chroma | Vector database for embeddings |
| Pandas | Data processing and CSV handling |
| Streamlit | Frontend web app for UI |

---

## ⚡ Project Structure

LocalAIAgentWithRAG-main/
├── vector.py # Loads CSV, builds embeddings, Chroma vector store
├── main.py # Defines the search_reviews function using LLM
├── add.py # Streamlit frontend for user queries
├── realistic_restaurant_reviews.csv # Dataset of restaurant reviews
├── chrome_langchain_db/ # Local Chroma DB (auto-generated)
├── venv/ # Python virtual environment
├── README.md
└── .gitignore


---

## 📂 Dataset

`realistic_restaurant_reviews.csv` should have the following columns:

- `Title` – Name of the dish or review title  
- `Review` – Review text  
- `Rating` – Numeric rating  
- `Date` – Date of the review  

---

## 🚀 Installation

1. **Clone the repo:**

```bash
git clone https://github.com/koussay88/restaurant_retriever.git
cd restaurant_retriever


Create a virtual environment:

python -m venv venv
.\venv\Scripts\activate   # Windows
source venv/bin/activate  # macOS/Linux


Install dependencies:

pip install -r requirements.txt


If you don’t have a requirements.txt, install manually:

pip install langchain langchain-ollama langchain-chroma pandas streamlit


Set up Ollama models
Make sure you have llama3.2:latest and all-minilm:latest pulled locally in Ollama:

ollama pull llama3.2:latest
ollama pull all-minilm:latest

🎨 Usage
Run the backend (optional for testing):
python main.py


Enter a question in the terminal about restaurant reviews (e.g., "Show me positive reviews about pizza").

Run the Streamlit UI:
streamlit run add.py


Open your browser to http://localhost:8501

Enter your query in the text box and click Search Reviews

Get AI-powered answers instantly in a clean interface.

⚡ Example Queries

"Which pizza has the best reviews?"

"Show me reviews about spicy dishes"

"What do customers think about the meat lovers pizza?"

📌 Notes

The first run may take a few seconds to build the embeddings database.

Keep chrome_langchain_db/ for faster queries later.

.gitignore ensures virtual environments and cache files are not uploaded to GitHub.

👨‍💻 Author

Koussay Chaibi – Industrial Engineering & AI enthusiast
