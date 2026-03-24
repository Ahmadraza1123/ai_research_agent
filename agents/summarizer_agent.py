from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

llm = ChatGroq(temperature=0, model_name="llama-3.3-70b-versatile")

def summarize(text):

    prompt = f"""
    Summarize the following research data in short paragraphs:

    {text}
    """

    response = llm.invoke([HumanMessage(content=prompt)])
    return response.content