from dotenv import load_dotenv
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.agents import create_agent
from tools import search_tool

load_dotenv()


class ResearchResponse(BaseModel):
    topic: str
    summary: str
    sources: list[str]
    tools_used: list[str]


# Initialize Gemini
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)

# Define structured output
structured_llm = llm.with_structured_output(ResearchResponse)

# Define tools
tools = [search_tool]

# Create agent
agent = create_agent(
    model=llm,
    tools=tools,
    system_prompt="""
    You are a research assistant.

    Answer the user's query using the available tools
    whenever external information is needed.

    Provide:
    - The research topic
    - A concise summary
    - Sources used
    - Tools used
    """
)

query = input("What can I help you with? ")

try:
    result = agent.invoke({
        "messages": [
            {"role": "user", "content": query}
        ]
    })

    # Get final response
    final_answer = result["messages"][-1].content

    # Convert response into Pydantic structure
    structured_response = structured_llm.invoke(
        f"""
        Convert this research response into the required
        structured format:

        {final_answer}
        """
    )

    print("\nResearch Results")
    print("----------------")
    print(structured_response.model_dump_json(indent=2))

except Exception as e:
    print("Error:", e)
