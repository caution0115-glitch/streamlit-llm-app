from dotenv import load_dotenv

load_dotenv()
import streamlit as st
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()


def get_llm_response(input_text, expert_type):
    if expert_type == "料理の専門家":
        system_message = """
        あなたは料理の専門家です。
        ユーザーの質問に対して、料理や食材、調理方法について
        分かりやすく実践的に回答してください。
        """
    else:
        system_message = """
        あなたは旅行の専門家です。
        ユーザーの質問に対して、旅行先、観光、移動、宿泊などについて
        分かりやすく実践的に回答してください。
        """

    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

    messages = [
        SystemMessage(content=system_message),
        HumanMessage(content=input_text)
    ]

    result = llm.invoke(messages)

    return result.content


st.title("LLM機能を搭載したWebアプリ")

st.write("""
このWebアプリでは、入力した質問をLLMに送信し、
専門家としての回答を受け取ることができます。

以下から専門家の種類を選択し、
質問を入力して「送信」ボタンを押してください。
""")

expert_type = st.radio(
    "専門家を選択してください",
    ["料理の専門家", "旅行の専門家"]
)

input_text = st.text_input(
    "質問を入力してください"
)

if st.button("送信"):
    if input_text:
        response = get_llm_response(input_text, expert_type)

        st.write("### 回答")
        st.write(response)
    else:
        st.warning("質問を入力してください。")
        