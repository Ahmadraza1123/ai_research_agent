from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage

llm = ChatGroq(temperature=1, model_name="llama-3.3-70b-versatile")

def write_report(Topic, Summary):

    prompt = f"""
    Write a structured research report on the topic:

    {Topic}

    Use the following summary:

    {Summary}

    Format:
    Title
    Introduction
    Applications
    Benefits
    Challenges
    Future
    Conclusion
    """

    response = llm.invoke([HumanMessage(content=prompt)])
    return response.content