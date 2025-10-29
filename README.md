#  Math Solver Bot 

This is a smart agent built with **Streamlit** and **LangChain** that can solve real math and look up facts for you.

It's powered by a **LangChain Agent**, which means it intelligently decides which tool to use. If it sees a math problem, it uses a calculator. If it sees a general knowledge question, it uses Wikipedia.

## Key Features

* **Real Math Solver:** Uses the `numexpr` library as a tool, so it can solve actual math problems (e.g., `(15 * 4) + 50 / 2`) instead of just guessing.
* **Wikipedia Lookup:** It's equipped with a **Wikipedia** tool to answer factual questions (e.g., "What is a logarithm?" or "Who was Einstein?").
* **Super-Fast Responses:** Powered by the **Groq API** (`llama-3.1-8b-instant`) for near-instant answers.
* **Chat History:** Remembers your conversation.
* **Clear Chat:** A simple button in the sidebar lets you clear the history and start fresh.

---

## How to Run It

1.  **Clone the Repository**
    ```bash
    git clone [https://your-repository-url.git](https://your-repository-url.git)
    cd your-repository-directory
    ```

2.  **Install Requirements**
    You'll need a `requirements.txt` file containing the libraries from the script.
    ```bash
    pip install -r requirements.txt
    ```
    *(This will install `streamlit`, `langchain-groq`, `langchain`, `numexpr`, `wikipedia`, `python-dotenv`, etc.)*

3.  **Set Up API Keys**
    Create a `.env` file in the main folder and add your Groq API key:
    ```
    GROQ_API_KEY="gsk_YOUR_REAL_GROQ_KEY"
    ```

4.  **Run the App**
    ```bash
    streamlit run app.py
    ```
    *(Replace `app.py` with the name of your Python file if it's different.)*

---

## How to Use the App

Once the app is running in your browser:

1.  Look at the sidebar on the left and paste your **Groq API Key** into the box.
2.  The chat is now ready.
3.  **Try asking it a math problem:**
    * `What is 100 / (5 * 2)?`
    * `Calculate (25 + 7) * 3`
4.  **Try asking it a factual question:**
    * `What is the Pythagorean theorem?`
    * `Who is the president of France?`
5.  If you want to start over, just hit the **"Clear Chat History"** button in the sidebar.