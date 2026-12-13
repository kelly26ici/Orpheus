import os

from langchain_core.messages import SystemMessage
from langchain_core.messages import SystemMessage
from langchain.agents import create_agent
from langchain_nvidia_ai_endpoints import ChatNVIDIA

llm = ChatNVIDIA(
    model="stepfun-ai/step-5-preview",
)

agent = create_agent(
    model = llm,
    tools = [],
    system_prompt = SystemMessage(content="You are Ophelia,ahelpful AI assistant")
)