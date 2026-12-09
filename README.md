# AIE111 Study Assistant

A Streamlit chatbot for first-year AIE111 students, developed for the ATHAR Initiative's GenAI Chat and Agent App project.

The app keeps conversation history during the session. The sidebar lets users edit the system prompt, temperature, and maximum output tokens. **New conversation** clears the chat history.

## Tools

- **Calculator** performs basic arithmetic and handles division by zero.
- **Glossary lookup** retrieves definitions from a small AIE111 course glossary.
- **Conditional probability** computes the probabilities of Cavity and No Cavity given Toothache using the AIE111 practice table.

The app uses the OpenAI Python client with `gpt-4.1-mini`. The tool-calling loop is implemented in Python.

## Run locally on Windows

Use Python 3.10 or later. In PowerShell, open the repository folder and run:

```powershell
py -m pip install -r requirements.txt
Copy-Item .env.example .env
```

Open `.env`, set `OPENAI_API_KEY` to your own API key, and keep that file local. Then start the app:

```powershell
py -m streamlit run app.py
```

## Try it

- `My name is Alaa.` followed by `What is my name?`
- `Use the calculator to multiply 17 by 24.`
- `Use the AIE111 glossary to look up prior.`
- `Use the AIE111 practice table to calculate the probabilities of Cavity and No Cavity given Toothache.`

## Report

[Project report with screenshots and test results](AIE111_GenAI_Chat_Agent_Report.pdf)
