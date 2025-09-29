# ──────────────── app.py ────────────────
import os
import chainlit as cl

from chainlit import make_async  # מריץ פונקציות חוסמות ב-thread
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.tools import Tool

from agent_tools import disk_usage  # הכלי שיצרת בקובץ נפרד

# ───── 1. LLM ─────
llm = ChatOllama(
    model="mistral:latest",
    base_url=os.environ.get("OLLAMA_BASE_URL", "http://127.0.0.1:11434"),
)

# ───── 2. TOOLS ─────
TOOLS = [
    Tool.from_function(
        func=disk_usage,
        name="disk_usage",
        description="Return human-readable disk usage for a given path (du -sh).",
    )
]

# ───── 3. PROMPT ─────
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful developer assistant. Use tools when helpful."),
        ("user", "{input}"),
    ]
)

# ───── 4. CHAIN (prompt → LLM + tools) ─────
chain = prompt | llm.bind_tools(TOOLS)
async_chain = make_async(chain.invoke)  # הפעלה א-סינכרונית נוחה

# ───── 5. CHAINLIT CALLBACKS ─────
@cl.on_chat_start
async def _():
    """Runs when the chat UI opens."""
    await cl.Message(content="👋 Ready! Ask me anything.").send()

@cl.on_message
async def _(message: cl.Message):
    """Runs on every user message."""
    user_input = message.content
    result = await async_chain({"input": user_input})
    await cl.Message(content=result.content).send()
# ────────────── end app.py ──────────────
