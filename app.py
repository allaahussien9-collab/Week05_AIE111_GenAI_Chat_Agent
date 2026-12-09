import json
import os

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI, OpenAIError

from calculator import calculate
from lookup import lookup_term
from probability_tools import cavity_given_toothache


load_dotenv()

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "calculate",
            "description": "Add, subtract, multiply, or divide two numbers.",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {"type": "number"},
                    "b": {"type": "number"},
                    "operation": {
                        "type": "string",
                        "enum": ["add", "subtract", "multiply", "divide"],
                    },
                },
                "required": ["a", "b", "operation"],
                "additionalProperties": False,
            },
        },
    }
]
TOOLS.append(
    {
        "type": "function",
        "function": {
            "name": "lookup_term",
            "description": "Look up a term in the AIE111 course glossary.",
            "parameters": {
                "type": "object",
                "properties": {
                    "term": {"type": "string"},
                },
                "required": ["term"],
                "additionalProperties": False,
            },
        },
    }
)
TOOLS.append(
    {
        "type": "function",
        "function": {
            "name": "cavity_given_toothache",
            "description": (
                "Calculate P(Cavity | Toothache) and P(No Cavity | Toothache) "
                "using the AIE111 practice table."
            ),
            "parameters": {
                "type": "object",
                "properties": {},
                "additionalProperties": False,
            },
        },
    }
)

st.title("AIE111 Study Assistant")

if "messages" not in st.session_state:
    st.session_state.messages = []

system_prompt = st.sidebar.text_area(
    "System prompt",
    value="You are an AIE111 study assistant. Explain concepts clearly in English.",
)

temperature = st.sidebar.slider(
    "Temperature", min_value=0.0, max_value=1.0, value=0.3, step=0.1
)

max_tokens = st.sidebar.number_input(
    "Maximum tokens", min_value=50, max_value=2000, value=500, step=50
)

if st.sidebar.button("New conversation"):
    st.session_state.messages = []

question = st.chat_input("Ask an AIE111 question")

if question:
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        st.error("Set OPENAI_API_KEY in your .env file.")
    else:
        messages_for_model = [
            {"role": "system", "content": system_prompt},
            *st.session_state.messages,
        ]

        try:
            client = OpenAI(api_key=api_key)

            for _ in range(5):
                response = client.chat.completions.create(
                    model="gpt-4.1-mini",
                    messages=messages_for_model,
                    temperature=temperature,
                    max_completion_tokens=max_tokens,
                    tools=TOOLS,
                )
                reply = response.choices[0].message

                if not reply.tool_calls:
                    if reply.content:
                        st.session_state.messages.append(
                            {"role": "assistant", "content": reply.content}
                        )
                    break

                messages_for_model.append(
                    {
                        "role": "assistant",
                        "content": reply.content,
                        "tool_calls": [
                            call.model_dump() for call in reply.tool_calls
                        ],
                    }
                )

                for call in reply.tool_calls:
                    try:
                        arguments = json.loads(call.function.arguments)

                        if call.function.name == "calculate":
                            result = {"value": calculate(**arguments)}
                        elif call.function.name == "lookup_term":
                            result = lookup_term(**arguments)
                        elif call.function.name == "cavity_given_toothache":
                            cavity, no_cavity = cavity_given_toothache()
                            result = {
                                "P(Cavity | Toothache)": round(cavity, 2),
                                "P(No Cavity | Toothache)": round(no_cavity, 2),
                            }
                        else:
                            raise ValueError("Unknown tool.")
                            

                        
                        
                    except (ValueError, TypeError) as error:
                        result = {"error": str(error)}

                    print("Tool call:", call.function.name, result)

                    messages_for_model.append(
                        {
                            "role": "tool",
                            "tool_call_id": call.id,
                            "content": json.dumps(result),
                        }
                    )
            else:
                st.error("The assistant did not finish within five model calls.")

        except OpenAIError as error:
            st.error(f"OpenAI request failed ({type(error).__name__}).")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])